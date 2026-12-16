"""Synthetic data generator (seeded, reproducible). All names are invented; no contact values are created."""
import csv, random, datetime as dt
from pathlib import Path

R = random.Random(20261214)
AS_OF = dt.date(2026, 12, 14)
OUT = Path(__file__).with_name("synthetic_client_data.csv")

INDUSTRY = {  # record count, company-name suffixes
 "IT & Software Services": (54, ["Software", "Digital", "Cloudworks"]),
 "Healthcare & Pharmaceuticals": (44, ["Health", "Pharma", "Biolabs"]),
 "Finance & FinTech": (48, ["Capital", "Pay", "Financial"]),
 "Manufacturing": (50, ["Industries", "Precision", "Fabrication"]),
 "Professional Services": (42, ["Advisory", "Consulting", "Partners"]),
 "Telecommunications": (30, ["Telecom", "Networks", "Connect"]),
 "Retail & E-commerce": (40, ["Retail", "Commerce", "Market"]),
 "Energy & Utilities": (32, ["Energy", "Utilities", "Power"]),
 "Logistics & Transportation": (32, ["Logistics", "Freight", "Transit"]),
 "Construction & Engineering": (28, ["Engineering", "Construction", "Build"]),
}
COUNTRY = {"United States":70,"United Kingdom":46,"Germany":44,"Canada":34,"France":32,"Netherlands":26,
 "Spain":24,"Italy":24,"Sweden":18,"Poland":20,"Switzerland":16,"Ireland":16,"Denmark":12,"Belgium":10,"Mexico":8}
LEGAL = {"United States":"Inc.","Canada":"Inc.","United Kingdom":"Ltd","Ireland":"Ltd","Germany":"GmbH",
 "Switzerland":"AG","France":"SAS","Netherlands":"B.V.","Belgium":"BV","Spain":"S.L.","Italy":"S.r.l.",
 "Sweden":"AB","Denmark":"ApS","Poland":"Sp. z o.o.","Mexico":"S.A. de C.V."}
ROOT_A = ["Veltra","Quorin","Nexbra","Orvali","Zentrik","Brimora","Caldrix","Ilvane","Marrowin","Tesvik","Aurelo",
 "Drovane","Kyntara","Pellucor","Sarvex","Umbrix","Fenloro","Glaveon","Hestrin","Jorvane","Lumetra","Ostravel",
 "Ravelon","Syndral","Wexlora","Yarrowen","Corvessa","Elvantis","Novreth","Praxell"]
ROOT_B = ["", "a", "ix", "on", "um", "is"]
FIRST = ["Alex","Maria","Jonas","Elena","Marco","Sofia","Daniel","Nina","Lucas","Clara","Omar","Priya","Erik","Laura",
 "David","Ana","Thomas","Ingrid","Mateo","Hannah","Peter","Julia","Samuel","Leila","Victor","Emma","Adrian","Mei"]
LAST = ["Varnholt","Quillby","Ostrane","Fenwright","Marlowick","Delvaro","Korvane","Hallivet","Brennick","Sorvelle",
 "Tamsworthy","Ilverson","Pendrake","Ruvello","Castrelle","Norquist","Wyvern","Ashcombe","Lorimont","Verhaven",
 "Draskel","Molvari","Stellwag","Corbinet","Ferrowe","Galvenor"]
TITLES = ["Chief Executive Officer","Managing Director","Chief Operating Officer","Chief Financial Officer",
 "Chief Information Officer","Head of Operations","IT Director","Procurement Director","Chief Data Officer"]

# severity of each gap key
CRITICAL = ["decision_maker","email","company_website"]
MEDIUM = ["company_phone","company_address","job_title","company_profile","linkedin_mismatch"]
MINOR = ["linkedin","contact_phone"]
PENALTY = {"decision_maker":40,"email":25,"company_website":25,"company_phone":10,"company_address":10,
 "job_title":10,"company_profile":10,"linkedin_mismatch":10,"duplicate":10,"linkedin":5,"contact_phone":5}

def pick(d): return R.choices(list(d), weights=d.values())[0]

def blank_statuses():
    return dict(website_status="Active", company_phone_status="Valid", company_address_status="Complete",
                linkedin_status="Available", email_status="Valid", contact_phone_status="Valid")

def apply_gap(key, s, g):
    """Set the status for one defect and record it in missing/invalid/outdated/inconsistent lists."""
    def add(kind, name): g[kind].append(name)
    if key == "decision_maker":
        for f in ("linkedin_status","email_status","contact_phone_status"): s[f] = "Not Applicable"
        add("missing","decision_maker")
    elif key == "email":
        v = R.choices(["Missing","Invalid","Domain Mismatch"],[45,35,20])[0]
        if v == "Domain Mismatch" and s["website_status"] != "Active": v = "Invalid"
        s["email_status"] = v
        add({"Missing":"missing","Invalid":"invalid","Domain Mismatch":"inconsistent"}[v],"email")
    elif key == "company_website":
        v = R.choices(["Missing","Invalid URL","Inactive"],[25,35,40])[0]; s["website_status"] = v
        add("missing" if v == "Missing" else "invalid","company_website")
    elif key == "company_phone":
        v = R.choices(["Missing","Invalid"],[65,35])[0]; s["company_phone_status"] = v
        add(v.lower(),"company_phone")
    elif key == "company_address":
        v = R.choices(["Incomplete","Missing","Outdated"],[60,15,25])[0]; s["company_address_status"] = v
        add("outdated" if v == "Outdated" else "missing","company_address")
    elif key == "job_title": add("outdated","job_title")
    elif key == "company_profile": add("outdated","company_profile")
    elif key == "linkedin_mismatch":
        s["linkedin_status"] = "Employer Mismatch"; add("inconsistent","linkedin_employer")
    elif key == "linkedin": s["linkedin_status"] = "Missing"; add("missing","linkedin")
    elif key == "contact_phone":
        v = R.choices(["Missing","Invalid"],[70,30])[0]; s["contact_phone_status"] = v
        add(v.lower(),"contact_phone")

def draw(profile):
    w = dict(zip(CRITICAL,[35,40,25]))
    mw = dict(zip(MEDIUM,[24,24,20,20,12]))
    def some(weights, n):
        chosen = []
        while len(chosen) < n:
            k = pick(weights)
            if k not in chosen: chosen.append(k)
        return chosen
    if profile == "clean": return []
    if profile == "minor": return [R.choice(MINOR)]
    if profile == "medium": return some(mw,1)
    if profile == "multi":
        pool = {**mw, "linkedin":18, "contact_phone":18}
        while True:
            c = some(pool, R.choices([2,3],[70,30])[0])
            if any(k in MEDIUM for k in c) and not {"linkedin","linkedin_mismatch"} <= set(c): return c
    crit = some(w, R.choices([1,2],[82,18])[0])
    extra = some({**mw,"linkedin":15,"contact_phone":15}, R.choices([0,1,2],[45,35,20])[0])
    keys = crit + extra
    if {"linkedin","linkedin_mismatch"} <= set(keys): keys.remove("linkedin")
    if "decision_maker" in keys:   # no contact -> contact-level gaps cannot exist
        keys = [k for k in keys if k not in ("email","job_title","linkedin","linkedin_mismatch","contact_phone")]
    # website first, so a domain mismatch is only raised against a working website
    return sorted(keys, key=lambda k: k != "company_website")

# designed (not observed) differences in defect propensity, so later analysis has variation
RISK = {"Construction & Engineering":1.5,"Manufacturing":1.35,"Logistics & Transportation":1.25,"Retail & E-commerce":1.15,
 "IT & Software Services":0.75,"Finance & FinTech":0.8}

N, N_DUP = 400, 16
industries = [i for i,(n,_) in INDUSTRY.items() for _ in range(n)]
assert len(industries) == N
R.shuffle(industries)
industries = industries[:]
countries = [c for c,n in COUNTRY.items() for _ in range(n)]; assert len(countries) == N
R.shuffle(countries)

names, rows = set(), []
dup_slots = set(R.sample(range(100, N), N_DUP))
used_primary = set()
for i in range(N):
    ind, ctry, primary = industries[i], countries[i], None
    if i in dup_slots:   # duplicate inherits the identity of an earlier record with the same industry if possible
        pool = [r for r in rows if r["duplicate_status"]=="Unique" and r["company_id"] not in used_primary]
        same = [r for r in pool if r["industry"]==ind] or pool
        primary = R.choice(same); used_primary.add(primary["company_id"])
        primary["duplicate_status"] = "Primary Record"
        ind, ctry = primary["industry"], primary["country"]
        base = primary["company_name"]
        legal = LEGAL[ctry]
        name = R.choice([base.upper(), base[:-len(legal)].strip(), base.replace(" ","  ",1), base+" "+"(Group)"])
    else:
        while True:
            stem = R.choice(ROOT_A)+R.choice(ROOT_B)
            name = f"{stem} {R.choice(INDUSTRY[ind][1])} {LEGAL[ctry]}"
            if stem+ind not in names: break
        names.add(stem+ind)
    r = RISK.get(ind,1.0)
    profile = pick({"clean":24/r,"minor":17,"medium":14,"multi":17*r,"critical":28*r})
    keys = draw(profile)
    s = blank_statuses(); g = {k:[] for k in ("missing","invalid","outdated","inconsistent")}
    for k in keys: apply_gap(k, s, g)
    if primary is not None: keys = keys + ["duplicate"]
    age = R.randint(366, 900) if "company_profile" in keys else R.randint(5, 365)

    crit = any(k in CRITICAL for k in keys)
    med = any(k in MEDIUM or k=="duplicate" for k in keys)
    n = len(keys)
    score = max(0, 100 - sum(PENALTY[k] for k in keys))
    category = ("No Gap" if n==0 else "Critical Gap" if crit else "Multiple Gaps" if n>1
                else "Single Moderate Gap" if med else "Single Minor Gap")
    priority = "High" if crit else "Medium" if med else "Low" if n else "No Action"
    if "decision_maker" in keys: impact = "Decision-Maker Access Blocked"
    elif "email" in keys: impact = "Direct Outreach Blocked"
    elif "company_website" in keys: impact = "Company Validation Risk"
    elif "duplicate" in keys: impact = "Reporting Integrity Risk"
    elif med: impact = "Targeting Accuracy Reduced"
    elif n: impact = "Limited Channel Coverage"
    else: impact = "No Impact"

    if n == 0:
        enrich, verif = R.choices([("Not Required","Verified"),("Completed","Verified"),("Completed","In Verification")],[65,23,12])[0]
    elif not crit and not med:
        enrich, verif = R.choices([("Not Started","Verified"),("Not Started","Not Verified"),("In Progress","Not Verified"),
                                   ("Awaiting Verification","In Verification")],[55,20,15,10])[0]
    else:
        enrich, verif = R.choices([("Not Started","Not Verified"),("In Progress","Not Verified"),
                                   ("Awaiting Verification","In Verification")],[55,30,15])[0]
    if verif == "In Verification": ready = "Under Verification"
    elif crit or score < 70: ready = "Requires Enrichment"
    elif not med and score >= 90 and verif == "Verified": ready = "Ready"
    else: ready = "Needs Attention"

    has_dm = "decision_maker" not in keys
    crit_missing = any(f in CRITICAL or f=="decision_maker" for f in g["missing"])
    rows.append({
     "company_id":f"CMP-{i+1:04d}","company_name":name,"industry":ind,"country":ctry, **{k:s[k] for k in
       ("website_status","company_phone_status","company_address_status")},
     "contact_id":f"CON-{i+1:04d}",
     "contact_name":f"{R.choice(FIRST)} {R.choice(LAST)}" if has_dm else "",
     "job_title":R.choice(TITLES) if has_dm else "",
     **{k:s[k] for k in ("linkedin_status","email_status","contact_phone_status")},
     "completeness_status":"Critically Incomplete" if crit_missing else "Partially Complete" if g["missing"] else "Complete",
     "accuracy_status":"Issues Found" if (g["invalid"] or g["outdated"] or g["inconsistent"]) else
                       "Accurate" if verif=="Verified" else "Unconfirmed",
     "freshness_status":"Outdated" if age>365 else "Partially Outdated" if g["outdated"] else "Current",
     "validity_status":"Invalid" if g["invalid"] else "Valid",
     "consistency_status":"Inconsistent" if g["inconsistent"] else "Consistent",
     "duplicate_status":"Duplicate Record" if primary is not None else "Unique",
     "missing_fields":"; ".join(g["missing"]),"invalid_fields":"; ".join(g["invalid"]),
     "gap_category":category,"total_gap_count":n,"enrichment_priority":priority,"business_impact":impact,
     "enrichment_status":enrich,"verification_status":verif,"readiness_status":ready,"data_quality_score":score,
     "outdated_fields":"; ".join(g["outdated"]),"inconsistent_fields":"; ".join(g["inconsistent"]),
     "duplicate_of":primary["company_id"] if primary else "",
     "last_verified_date":(AS_OF-dt.timedelta(days=age)).isoformat()})

with OUT.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), "rows written")
