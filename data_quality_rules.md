# Data Quality Rules

Reference ("as of") date: **2026-12-14**. These rules are design assumptions for a synthetic case study. They are not an industry standard.

## 1. What counts as a gap
Each row below is one gap. A field can only raise one gap per record.

| Gap key | Trigger | Listed in | Severity | Penalty |
|---|---|---|---|---|
| decision_maker | contact_name blank | missing_fields | Critical | 40 |
| email | Missing / Invalid / Domain Mismatch | missing / invalid / inconsistent | Critical | 25 |
| company_website | Missing / Invalid URL / Inactive | missing / invalid | Critical | 25 |
| company_phone | Missing / Invalid | missing / invalid | Medium | 10 |
| company_address | Missing or Incomplete / Outdated | missing / outdated | Medium | 10 |
| job_title | Title known to be out of date | outdated_fields | Medium | 10 |
| company_profile | last_verified_date more than 365 days old | outdated_fields | Medium | 10 |
| linkedin_employer | LinkedIn shows a different employer | inconsistent_fields | Medium | 10 |
| duplicate | duplicate_status = Duplicate Record | duplicate_status | Medium | 10 |
| linkedin | Missing | missing_fields | Minor | 5 |
| contact_phone | Missing / Invalid | missing / invalid | Minor | 5 |

With no decision-maker, contact channels are `Not Applicable`. The absence is counted once, so one root cause is not penalised four times. Its penalty is higher (40) to reflect the loss of all contact routes.

## 2. Score
`data_quality_score = max(0, 100 - sum of penalties)`

`total_gap_count` is the number of gaps, including a duplicate.

Example: invalid email (25) + missing company phone (10) + missing LinkedIn (5) gives a score of 60 and a gap count of 3.

## 3. Gap category (first match wins)
1. **No Gap**: count is 0
2. **Critical Gap**: any critical gap, whatever the count
3. **Multiple Gaps**: 2 or more, none critical
4. **Single Moderate Gap**: one medium gap
5. **Single Minor Gap**: one minor gap

To count all multi-gap records, filter `total_gap_count >= 2`, not the category.

## 4. Enrichment priority
High = any critical gap. Medium = any medium gap and no critical. Low = minor gaps only. No Action = no gaps.

## 5. Business impact (first match wins)
| Value | Condition |
|---|---|
| Decision-Maker Access Blocked | decision_maker gap |
| Direct Outreach Blocked | email gap |
| Company Validation Risk | company_website gap |
| Reporting Integrity Risk | duplicate |
| Targeting Accuracy Reduced | any other medium gap |
| Limited Channel Coverage | minor gaps only |
| No Impact | no gaps |

## 6. Readiness (first match wins)
1. **Under Verification**: verification_status = In Verification
2. **Requires Enrichment**: any critical gap, or score below 70
3. **Ready**: no critical or medium gap, score 90 or higher, and Verified
4. **Needs Attention**: everything else

A record with a critical gap can therefore never be Ready. It can be Under Verification, so filter on priority, not only readiness, when sizing critical work. Gaps stay listed until verification completes.

## 7. Status dimensions
| Field | Rule |
|---|---|
| completeness_status | Critically Incomplete if a critical item is missing; else Partially Complete if anything is missing; else Complete |
| validity_status | Invalid if invalid_fields is not empty |
| consistency_status | Inconsistent if inconsistent_fields is not empty |
| freshness_status | Outdated if last verified over 365 days ago; else Partially Outdated if outdated_fields is not empty; else Current |
| accuracy_status | Issues Found if any invalid, outdated or inconsistent item; else Accurate if Verified; else Unconfirmed |

A duplicate does not change these five dimensions. It is tracked in duplicate_status.
