# Project Methodology
End-to-end summary. All data is synthetic. See `methodology.md` (Phase 2) and `data_quality_rules.md` (Phase 1) for detailed definitions.

## 0. Concept demonstrated
The pipeline demonstrates a client-focused enrichment approach (target list → segmentation → gap identification → risk-based prioritisation → targeted research → independent verification → readiness certification and monitoring) on synthetic data. Steps 1–6 below are carried out analytically; targeted research and verification are proposed processes, not performed.

## 1. Pipeline
| Step | Activity | Output | Check |
|---|---|---|---|
| 1. Dataset | Seeded generator creates 400 records (reference date 14 Dec 2026); no emails, phones or URLs stored | `synthetic_client_data.csv`, data dictionary, rules | Counts and uniqueness |
| 2. Validation | Independent script re-derives all classifications | Validation report: 28 of 28 passed; negative test flagged corrupted values | Zero violations |
| 3. Assessment | Score and five dimensions from documented rules | Scores, statuses | Score rebuilt from gap lists: 0 mismatches |
| 4. Gap analysis | Count each gap type; keep missing, invalid, outdated, inconsistent, duplicate distinct | Gap ranking (517 occurrences, overlapping) | Occurrences are not treated as unique records |
| 5. Risk classification | Priority, impact, readiness by rule | Queues and distributions | Category totals reconcile to 400 |
| 6. Dashboard | Embedded data, seven filters, KPIs, charts, tables | HTML file | KPIs and chart totals checked unfiltered and filtered |
| 7. Insights | Interpret findings; separate finding, interpretation, proposal | Insights, limitations | Figures re-verified against the CSV |
| 8. Recommendations | Priority levels, workflow, ownership | Action plan | Linked to evidence |
| 9. KPIs | Nine indicators with formulas | KPI framework | No baselines, targets or ROI invented |

## 2. Key definitions
- **Score:** `max(0, 100 − penalties)`; weights are design assumptions (decision-maker 40; email and website 25; company phone, address, job title, profile, LinkedIn employer, duplicate 10; LinkedIn and contact phone 5).
- **Critical gap:** missing decision-maker, email gap (missing, invalid or domain mismatch), or website gap (missing, invalid URL or inactive). Equals High priority.
- **Requiring attention:** at least one gap (not the Needs Attention status).
- **Ready:** Verified, score 90 or higher, no critical or medium gap, and not under verification (Under Verification and Requires Enrichment are applied first).
- **Percentages:** use the filtered population as denominator; gap shares overlap.

## 3. Integrity rules
Dataset used unmodified; no figures adjusted manually; overlapping gap counts never added as unique records; designed industry patterns not generalised; expected benefits stated as hypotheses.

## 4. Limitations
No comparison with generic enrichment; severity rules are generic rather than client-specific; no research was performed on real companies. Design-assumption weights and thresholds; a single snapshot without history; first-match impact; readiness rule order; small subgroup samples; rounding at exact .25 boundaries differs between the Phase 1 report and later files (counts are identical).
