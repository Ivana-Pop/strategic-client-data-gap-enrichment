# Dataset Validation Report

Reference date: 2026-12-14. Produced by `validate_dataset.py` from the delivered CSV.

**Result: 28 of 28 checks passed.** Records: 400. Columns: 33.

## 1. Checks
| check | violations | result |
|---|---|---|
| Record count is exactly 400 | 0 | PASS |
| company_id unique and non-blank | 0 | PASS |
| contact_id unique and non-blank | 0 | PASS |
| missing_fields matches status columns | 0 | PASS |
| invalid_fields matches status columns | 0 | PASS |
| outdated_fields matches status columns | 0 | PASS |
| inconsistent_fields matches status columns | 0 | PASS |
| total_gap_count matches documented rule | 0 | PASS |
| data_quality_score matches documented rule | 0 | PASS |
| gap_category matches documented rule | 0 | PASS |
| enrichment_priority matches documented rule | 0 | PASS |
| business_impact matches documented rule | 0 | PASS |
| readiness_status matches documented rule | 0 | PASS |
| completeness_status matches documented rule | 0 | PASS |
| accuracy_status matches documented rule | 0 | PASS |
| freshness_status matches documented rule | 0 | PASS |
| validity_status matches documented rule | 0 | PASS |
| consistency_status matches documented rule | 0 | PASS |
| No Ready record has a critical gap | 0 | PASS |
| Enrichment/verification pair is allowed | 0 | PASS |
| Not Required / Completed only on zero-gap records | 0 | PASS |
| No decision-maker: title blank and contact channels Not Applicable | 0 | PASS |
| Decision-maker present: title filled, no Not Applicable | 0 | PASS |
| Domain Mismatch only where website is Active | 0 | PASS |
| Each duplicate points to a Primary Record with same country and industry | 0 | PASS |
| duplicate_of filled only on Duplicate Records | 0 | PASS |
| Every Primary Record is referenced | 0 | PASS |
| No email addresses, phone numbers or URLs in any cell | 0 | PASS |

**Negative test:** three values were deliberately corrupted in a copy of the data. The validator flagged 4 checks: company_id unique and non-blank; data_quality_score matches documented rule; readiness_status matches documented rule; No Ready record has a critical gap.

Limit: `job_title` being outdated has no status column, so the validator accepts that flag as source data. Passing checks show the data follows the documented rules, not that the rules suit a real business.

## 2. Blank cells
Blank list fields mean no gap of that type.

| column | blank | % |
|---|---|---|
| contact_name | 47 | 11.8 |
| job_title | 47 | 11.8 |
| missing_fields | 173 | 43.2 |
| invalid_fields | 321 | 80.2 |
| outdated_fields | 301 | 75.2 |
| inconsistent_fields | 372 | 93.0 |
| duplicate_of | 384 | 96.0 |

## 3. Gap occurrences by field
| field | missing | invalid | outdated | inconsistent | total |
|---|---|---|---|---|---|
| company_address | 56 | 0 | 11 | 0 | 67 |
| contact_phone | 48 | 16 | 0 | 0 | 64 |
| linkedin | 61 | 0 | 0 | 0 | 61 |
| company_phone | 39 | 13 | 0 | 0 | 52 |
| email | 20 | 24 | 0 | 6 | 50 |
| company_profile | 0 | 0 | 50 | 0 | 50 |
| job_title | 0 | 0 | 47 | 0 | 47 |
| decision_maker | 47 | 0 | 0 | 0 | 47 |
| company_website | 6 | 34 | 0 | 0 | 40 |
| linkedin_employer | 0 | 0 | 0 | 23 | 23 |

Duplicate records: 16 (not included in the table above).

## 4. Distributions
| total_gap_count | records | % |
|---|---|---|
| 1 | 147 | 36.8 |
| 2 | 108 | 27.0 |
| 0 | 95 | 23.8 |
| 3 | 46 | 11.5 |
| 4 | 4 | 1.0 |

| gap_category | records | % |
|---|---|---|
| Critical Gap | 119 | 29.8 |
| No Gap | 95 | 23.8 |
| Multiple Gaps | 86 | 21.5 |
| Single Minor Gap | 56 | 14.0 |
| Single Moderate Gap | 44 | 11.0 |

| enrichment_priority | records | % |
|---|---|---|
| Medium | 130 | 32.5 |
| High | 119 | 29.8 |
| No Action | 95 | 23.8 |
| Low | 56 | 14.0 |

| business_impact | records | % |
|---|---|---|
| Targeting Accuracy Reduced | 118 | 29.5 |
| No Impact | 95 | 23.8 |
| Limited Channel Coverage | 56 | 14.0 |
| Direct Outreach Blocked | 50 | 12.5 |
| Decision-Maker Access Blocked | 47 | 11.8 |
| Company Validation Risk | 22 | 5.5 |
| Reporting Integrity Risk | 12 | 3.0 |

| readiness_status | records | % |
|---|---|---|
| Needs Attention | 131 | 32.8 |
| Ready | 107 | 26.8 |
| Requires Enrichment | 104 | 26.0 |
| Under Verification | 58 | 14.5 |

| enrichment_status | records | % |
|---|---|---|
| Not Started | 173 | 43.2 |
| In Progress | 89 | 22.2 |
| Not Required | 60 | 15.0 |
| Awaiting Verification | 43 | 10.8 |
| Completed | 35 | 8.8 |

| verification_status | records | % |
|---|---|---|
| Not Verified | 235 | 58.8 |
| Verified | 107 | 26.8 |
| In Verification | 58 | 14.5 |

| completeness_status | records | % |
|---|---|---|
| Complete | 173 | 43.2 |
| Partially Complete | 156 | 39.0 |
| Critically Incomplete | 71 | 17.8 |

| accuracy_status | records | % |
|---|---|---|
| Issues Found | 171 | 42.8 |
| Unconfirmed | 124 | 31.0 |
| Accurate | 105 | 26.2 |

| freshness_status | records | % |
|---|---|---|
| Current | 301 | 75.2 |
| Outdated | 50 | 12.5 |
| Partially Outdated | 49 | 12.2 |

| validity_status | records | % |
|---|---|---|
| Valid | 321 | 80.2 |
| Invalid | 79 | 19.8 |

| consistency_status | records | % |
|---|---|---|
| Consistent | 372 | 93.0 |
| Inconsistent | 28 | 7.0 |

| duplicate_status | records | % |
|---|---|---|
| Unique | 368 | 92.0 |
| Primary Record | 16 | 4.0 |
| Duplicate Record | 16 | 4.0 |

| website_status | records | % |
|---|---|---|
| Active | 360 | 90.0 |
| Invalid URL | 25 | 6.2 |
| Inactive | 9 | 2.2 |
| Missing | 6 | 1.5 |

| company_phone_status | records | % |
|---|---|---|
| Valid | 348 | 87.0 |
| Missing | 39 | 9.8 |
| Invalid | 13 | 3.2 |

| company_address_status | records | % |
|---|---|---|
| Complete | 333 | 83.2 |
| Incomplete | 46 | 11.5 |
| Outdated | 11 | 2.8 |
| Missing | 10 | 2.5 |

| linkedin_status | records | % |
|---|---|---|
| Available | 269 | 67.2 |
| Missing | 61 | 15.2 |
| Not Applicable | 47 | 11.8 |
| Employer Mismatch | 23 | 5.8 |

| email_status | records | % |
|---|---|---|
| Valid | 303 | 75.8 |
| Not Applicable | 47 | 11.8 |
| Invalid | 24 | 6.0 |
| Missing | 20 | 5.0 |
| Domain Mismatch | 6 | 1.5 |

| contact_phone_status | records | % |
|---|---|---|
| Valid | 289 | 72.2 |
| Missing | 48 | 12.0 |
| Not Applicable | 47 | 11.8 |
| Invalid | 16 | 4.0 |

## 5. By industry
| industry | records | avg_score | high_priority_pct | ready_pct |
|---|---|---|---|---|
| IT & Software Services | 54 | 84.8 | 24.1 | 35.2 |
| Manufacturing | 50 | 75.4 | 38.0 | 16.0 |
| Finance & FinTech | 48 | 86.2 | 18.8 | 37.5 |
| Healthcare & Pharmaceuticals | 44 | 88.1 | 20.5 | 34.1 |
| Professional Services | 42 | 81.1 | 33.3 | 31.0 |
| Retail & E-commerce | 40 | 81.4 | 30.0 | 17.5 |
| Logistics & Transportation | 32 | 74.5 | 53.1 | 18.8 |
| Energy & Utilities | 32 | 83.1 | 28.1 | 25.0 |
| Telecommunications | 30 | 80.2 | 30.0 | 20.0 |
| Construction & Engineering | 28 | 79.3 | 28.6 | 25.0 |

## 6. By country
| country | records | avg_score | high_priority_pct | ready_pct |
|---|---|---|---|---|
| United States | 70 | 82.6 | 30.0 | 27.1 |
| United Kingdom | 45 | 83.9 | 26.7 | 22.2 |
| Germany | 42 | 85.4 | 23.8 | 31.0 |
| Canada | 35 | 75.7 | 42.9 | 11.4 |
| France | 32 | 86.1 | 21.9 | 34.4 |
| Netherlands | 28 | 78.2 | 35.7 | 28.6 |
| Italy | 27 | 76.3 | 29.6 | 22.2 |
| Spain | 24 | 81.5 | 33.3 | 33.3 |
| Sweden | 19 | 83.2 | 21.1 | 26.3 |
| Poland | 19 | 79.2 | 36.8 | 31.6 |
| Ireland | 16 | 78.8 | 31.2 | 25.0 |
| Switzerland | 16 | 84.1 | 37.5 | 37.5 |
| Denmark | 11 | 86.8 | 18.2 | 27.3 |
| Belgium | 9 | 83.3 | 22.2 | 33.3 |
| Mexico | 7 | 78.6 | 28.6 | 14.3 |

Industry differences come from weights set in the generator. Country differences are random noise, often on small samples. Neither is a real-world finding.
