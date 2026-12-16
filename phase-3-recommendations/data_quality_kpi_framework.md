# Data Quality KPI Framework
Synthetic dataset. "Snapshot" values are computed from the current synthetic data to show the calculation works; they are **not baselines for a real operation**. No achieved improvements, cost savings or ROI are claimed. Any target is an **illustrative target requiring business approval**.

| # | KPI | Definition | Formula | Required fields | Frequency | Snapshot (synthetic) |
|---|---|---|---|---|---|---|
| 1 | Critical gap resolution rate | Share of critical gaps opened that were closed and verified | critical gaps closed and verified ÷ critical gaps opened in period | gap-level log: record ID, gap type, opened date, closed date, verified flag | Weekly | Not computable: no gap-level history (119 critical records open) |
| 2 | Ready record rate | Records meeting the Ready rule | Ready ÷ total records | `readiness_status` | Weekly | 107 ÷ 400 = 26.8% |
| 3 | Data completeness rate | Records with nothing missing | Complete ÷ total | `completeness_status` | Monthly | 173 ÷ 400 = 43.3% |
| 4 | Accuracy verification coverage | Records whose accuracy has been determined | records not Unconfirmed ÷ total | `accuracy_status` | Weekly | 276 ÷ 400 = 69.0% |
| 5 | Invalid data rate | Records with an invalid field | validity = Invalid ÷ total | `validity_status` | Monthly | 79 ÷ 400 = 19.8% |
| 6 | Duplicate rate | Records flagged as duplicates | Duplicate Records ÷ total | `duplicate_status` | Monthly | 16 ÷ 400 = 4.0% |
| 7 | Data freshness rate | Records whose profile is current | Current ÷ total | `freshness_status`, `last_verified_date` | Monthly | 301 ÷ 400 = 75.3% |
| 8 | Average time to resolve a critical gap | Mean days from gap opened to verified closure | Σ(closed date − opened date) ÷ gaps closed | gap-level opened and verified-closed dates | Weekly or monthly | Not computable: no timestamps |
| 9 | Rework / failed verification rate | Verifications rejected or returned | failed verifications ÷ verifications completed | verification log: record ID, outcome, reason, date | Weekly | Not computable: no verification outcomes logged |

## Notes
- **Accuracy coverage is not accuracy.** KPI 4 measures how many records have been checked. The accuracy of the 124 Unconfirmed records is unknown until verified, and verification may reveal issues.
- **Denominators:** KPIs 2–7 use all records in scope. Report scope with every figure (batch, segment, period).
- **Overlap:** gap and issue counts overlap; report unique records for rates. Use priority (not readiness) to count critical work, so the 16 critical records under verification stay visible.
- **Supporting indicator (recommended):** *critical gaps under verification* (snapshot 16), to prevent critical work disappearing into Under Verification.
- **Data to add:** a gap event log and verification log (see KPIs 1, 8, 9). The current dataset is a single snapshot.
- **Segments:** reporting by segment (industry, country) needs adequate sample sizes; the synthetic industry differences must not be used to set real priorities.

## Illustrative targets (require business approval)
Targets are best set after a real baseline exists. Examples of form only, not proposed values: "Ready record rate at or above X% by date Y"; "critical gap resolution within N working days". Values X, Y, N are intentionally not supplied.

## Supplementary KPIs (proposed; not computable from the current dataset)
| KPI | Definition | Formula | Required data | Frequency |
|---|---|---|---|---|
| Client-requested data completion rate | Share of fields a client asked for that are verified, updated or documented as unavailable | requested fields resolved ÷ requested fields | client field requirements per company; resolution outcome | Per delivery |
| Invalid contact correction rate | Invalid contact items corrected and verified | corrected and verified ÷ invalid items identified | invalid-item log with outcome | Weekly |
| Research effort per enriched company | Mean research time per company moved to Ready | total research time ÷ companies certified Ready | time log per record | Monthly |

Effort measures can be misread as speed targets; read them together with the failed verification rate.
