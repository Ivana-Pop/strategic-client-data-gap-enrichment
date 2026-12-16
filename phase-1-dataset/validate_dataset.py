"""Independent validator: re-derives every classification from the CSV's status columns and writes the report."""
import pandas as pd
from pathlib import Path
HERE = Path(__file__).parent
df = pd.read_csv(HERE/"synthetic_client_data.csv", dtype=str, keep_default_na=False)
df["total_gap_count"] = df.total_gap_count.astype(int); df["data_quality_score"] = df.data_quality_score.astype(int)
AS_OF = pd.Timestamp("2026-12-14")

def derive(r):
    m,i,o,c = [],[],[],[]
    def st(col, field, miss=(), inval=(), old=(), incon=()):
        v = r[col]
        for vals, lst in ((miss,m),(inval,i),(old,o),(incon,c)):
            if v in vals: lst.append(field)
    age = (AS_OF - pd.Timestamp(r.last_verified_date)).days
    st("website_status","company_website",["Missing"],["Invalid URL","Inactive"])
    st("company_phone_status","company_phone",["Missing"],["Invalid"])
    st("company_address_status","company_address",["Missing","Incomplete"],old=["Outdated"])
    st("linkedin_status","linkedin",["Missing"])
    if r.linkedin_status=="Employer Mismatch": c.append("linkedin_employer")
    st("email_status","email",["Missing"],["Invalid"],incon=["Domain Mismatch"])
    st("contact_phone_status","contact_phone",["Missing"],["Invalid"])
    if r.contact_name=="": m.append("decision_maker")
    if "job_title" in r.outdated_fields: o.append("job_title")   # source flag: no status column exists
    if age>365: o.append("company_profile")
    gaps = m+i+o+c + (["duplicate"] if r.duplicate_status=="Duplicate Record" else [])
    crit = bool({"decision_maker","email","company_website"} & set(gaps))
    minor = {"linkedin","contact_phone"}
    med = any(g not in minor and g not in {"decision_maker","email","company_website"} for g in gaps)
    pen = {"decision_maker":40,"email":25,"company_website":25,"linkedin":5,"contact_phone":5}
    score = max(0, 100-sum(pen.get(g,10) for g in gaps)); n=len(gaps)
    cat = "No Gap" if not n else "Critical Gap" if crit else "Multiple Gaps" if n>1 else "Single Moderate Gap" if med else "Single Minor Gap"
    pri = "High" if crit else "Medium" if med else "Low" if n else "No Action"
    imp = ("Decision-Maker Access Blocked" if "decision_maker" in gaps else "Direct Outreach Blocked" if "email" in gaps
           else "Company Validation Risk" if "company_website" in gaps else "Reporting Integrity Risk" if "duplicate" in gaps
           else "Targeting Accuracy Reduced" if med else "Limited Channel Coverage" if n else "No Impact")
    ready = ("Under Verification" if r.verification_status=="In Verification" else "Requires Enrichment" if crit or score<70
             else "Ready" if (not med and score>=90 and r.verification_status=="Verified") else "Needs Attention")
    comp = "Critically Incomplete" if {"decision_maker","email","company_website"} & set(m) else "Partially Complete" if m else "Complete"
    return pd.Series(dict(missing_fields=set(m),invalid_fields=set(i),outdated_fields=set(o),inconsistent_fields=set(c),
        total_gap_count=n,data_quality_score=score,gap_category=cat,enrichment_priority=pri,business_impact=imp,
        readiness_status=ready,completeness_status=comp,validity_status="Invalid" if i else "Valid",
        consistency_status="Inconsistent" if c else "Consistent",
        freshness_status="Outdated" if age>365 else "Partially Outdated" if o else "Current",
        accuracy_status="Issues Found" if i or o or c else "Accurate" if r.verification_status=="Verified" else "Unconfirmed",
        has_critical=crit))

def run_checks(df):
    d = df.apply(derive, axis=1); res = []
    def chk(name, bad): res.append((name, int(bad)))
    chk("Record count is exactly 400", abs(len(df)-400))
    for col in ("company_id","contact_id"): chk(f"{col} unique and non-blank", df[col].duplicated().sum()+(df[col]=="").sum())
    for col in ("missing_fields","invalid_fields","outdated_fields","inconsistent_fields"):
        chk(f"{col} matches status columns", sum(set(filter(None,a.split("; ")))!=b for a,b in zip(df[col],d[col])))
    for col in ("total_gap_count","data_quality_score","gap_category","enrichment_priority","business_impact","readiness_status",
                "completeness_status","accuracy_status","freshness_status","validity_status","consistency_status"):
        chk(f"{col} matches documented rule", (df[col]!=d[col]).sum())
    chk("No Ready record has a critical gap", ((df.readiness_status=="Ready")&d.has_critical).sum())
    allowed = {("Not Required","Verified"),("Completed","Verified"),("Completed","In Verification"),("Not Started","Verified"),
               ("Not Started","Not Verified"),("In Progress","Not Verified"),("Awaiting Verification","In Verification")}
    chk("Enrichment/verification pair is allowed", sum(p not in allowed for p in zip(df.enrichment_status,df.verification_status)))
    chk("Not Required / Completed only on zero-gap records", (df.enrichment_status.isin(["Not Required","Completed"])&(df.total_gap_count>0)).sum())
    nodm = df.contact_name==""
    chk("No decision-maker: title blank and contact channels Not Applicable",
        (nodm & ~((df.job_title=="")&(df.email_status=="Not Applicable")&(df.linkedin_status=="Not Applicable")&(df.contact_phone_status=="Not Applicable"))).sum())
    chk("Decision-maker present: title filled, no Not Applicable",
        (~nodm & ((df.job_title=="")|(df[["email_status","linkedin_status","contact_phone_status"]]=="Not Applicable").any(axis=1))).sum())
    chk("Domain Mismatch only where website is Active", ((df.email_status=="Domain Mismatch")&(df.website_status!="Active")).sum())
    by_id = df.set_index("company_id"); dups = df[df.duplicate_status=="Duplicate Record"]
    chk("Each duplicate points to a Primary Record with same country and industry",
        sum(not(x.duplicate_of in by_id.index and by_id.loc[x.duplicate_of].duplicate_status=="Primary Record"
            and by_id.loc[x.duplicate_of].country==x.country and by_id.loc[x.duplicate_of].industry==x.industry) for x in dups.itertuples()))
    chk("duplicate_of filled only on Duplicate Records", ((df.duplicate_of!="")!=(df.duplicate_status=="Duplicate Record")).sum())
    chk("Every Primary Record is referenced", len(set(df[df.duplicate_status=="Primary Record"].company_id)-set(dups.duplicate_of)))
    chk("No email addresses, phone numbers or URLs in any cell",
        df.drop(columns="last_verified_date").astype(str).apply(lambda s:s.str.contains(r"@|https?:|www\.|\+?\d[\d ()-]{7,}\d")).sum().sum())
    return res, d

def table(t):
    t = t.reset_index(); h = "| "+" | ".join(map(str,t.columns))+" |\n|"+"---|"*len(t.columns)+"\n"
    return h+"".join("| "+" | ".join(map(str,row))+" |\n" for row in t.astype(object).values.tolist())
def dist(col):
    v = df[col].value_counts(); return table(pd.DataFrame({"records":v,"%":(v/len(df)*100).round(1)}).rename_axis(col))

res, d = run_checks(df)
# negative test: the validator must catch deliberately corrupted data
bad = df.copy(); k = bad.index[bad.total_gap_count.gt(0) & bad.email_status.isin(["Missing","Invalid"])][0]
bad.loc[k,"readiness_status"]="Ready"; bad.loc[k,"data_quality_score"]=100; bad.loc[1,"company_id"]=bad.loc[0,"company_id"]
caught = [n for n,x in run_checks(bad)[0] if x]

out = ["# Dataset Validation Report","",f"Reference date: 2026-12-14. Produced by `validate_dataset.py` from the delivered CSV.","",
 f"**Result: {sum(x==0 for _,x in res)} of {len(res)} checks passed.** Records: {len(df)}. Columns: {df.shape[1]}.","",
 "## 1. Checks",table(pd.DataFrame([(n,x,"PASS" if x==0 else "FAIL") for n,x in res],columns=["check","violations","result"]).set_index("check")),
 f"**Negative test:** three values were deliberately corrupted in a copy of the data. The validator flagged {len(caught)} checks: {'; '.join(caught)}.","",
 "Limit: `job_title` being outdated has no status column, so the validator accepts that flag as source data. Passing checks show the data follows the documented rules, not that the rules suit a real business.","",
 "## 2. Blank cells","Blank list fields mean no gap of that type.",""]
blank = (df=="").sum(); out.append(table(pd.DataFrame({"blank":blank[blank>0],"%":(blank[blank>0]/4).round(1)}).rename_axis("column")))
out += ["## 3. Gap occurrences by field"]
occ = pd.DataFrame({t:df[f"{t}_fields"].str.split("; ").explode().replace("",pd.NA).dropna().value_counts() for t in ("missing","invalid","outdated","inconsistent")}).fillna(0).astype(int)
occ["total"]=occ.sum(axis=1)
out += [table(occ.sort_values("total",ascending=False).rename_axis("field")),
 f"Duplicate records: {(df.duplicate_status=='Duplicate Record').sum()} (not included in the table above).","","## 4. Distributions"]
for col in ["total_gap_count","gap_category","enrichment_priority","business_impact","readiness_status","enrichment_status","verification_status",
            "completeness_status","accuracy_status","freshness_status","validity_status","consistency_status","duplicate_status",
            "website_status","company_phone_status","company_address_status","linkedin_status","email_status","contact_phone_status"]:
    out += [dist(col)]
for col in ("industry","country"):
    g = df.assign(high=df.enrichment_priority.eq("High"),ready=df.readiness_status.eq("Ready")).groupby(col).agg(
        records=("company_id","size"),avg_score=("data_quality_score","mean"),high_priority_pct=("high","mean"),ready_pct=("ready","mean"))
    g["avg_score"]=g.avg_score.round(1); g[["high_priority_pct","ready_pct"]]=(g[["high_priority_pct","ready_pct"]]*100).round(1)
    out += [f"## {'5' if col=='industry' else '6'}. By {col}",table(g.sort_values("records",ascending=False))]
out += ["Industry differences come from weights set in the generator. Country differences are random noise, often on small samples. Neither is a real-world finding."]
(HERE/"dataset_validation_report.md").write_text("\n".join(out),encoding="utf-8")
print(res); print("negative test caught:",caught)
print(df.readiness_status.value_counts(), df.gap_category.value_counts(), df.enrichment_priority.value_counts(), df.data_quality_score.describe(), sep="\n")
print(occ)
