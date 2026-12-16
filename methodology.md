# Methodology

**Source:** `synthetic_client_data.csv` (400 records, 33 columns), used unmodified. Rules follow `data_quality_rules.md`; reference date 14 Dec 2026. All data is synthetic.

## Definitions
| Metric | Calculation |
|---|---|
| Total records | Rows matching the filters |
| Quality score | Mean of `data_quality_score` (max(0, 100 − penalties)); weights are the dataset's documented rules |
| No identified gaps | `total_gap_count = 0` |
| Requiring attention | `total_gap_count > 0` (any gap; not the "Needs Attention" readiness status) |
| Critical gaps | `enrichment_priority = High`: a missing decision-maker, or an email or website gap |
| Duplicates | `duplicate_status = Duplicate Record`; each links to a Primary Record via `duplicate_of` |
| Gap frequency | Records with that gap ÷ filtered records. Gaps overlap, so shares exceed 100% when summed |
| Industry figures | Computed on the filtered records of each industry; `n` shown |

Missing, invalid, outdated, inconsistent and duplicate are kept separate, as in the source lists. Penalty weights: decision-maker 40; email and website 25; company phone, address, job title, profile, LinkedIn employer, duplicate 10; LinkedIn and contact phone 5.

## Validation performed
- Rebuilt every record's score and gap count from the gap lists: 0 mismatches across 400 rows.
- All category counts reconcile to 400 (priority, impact, readiness, duplicate status, five dimensions).
- Browser test: KPIs match the independent calculation; with Industry = Manufacturing every chart totals 50 and KPIs use 50 as denominator; reset restores 400.
- Contact names, contact IDs and notes are excluded from the embedded data.

## Limitations
- Weights, thresholds and the 365-day rule are design assumptions, so the score shows rule compliance, not real-world quality.
- Industry differences are built into the synthetic data and are not market benchmarks. Samples are small (28–54 per industry), so country and industry combinations are very thin.
- "Critically Incomplete" (71) is narrower than "critical gap" (119): invalid or inconsistent email and website are critical gaps but not missing data.
- Accuracy "Unconfirmed" (124) means unverified, not wrong.
- An outdated job title has no status column, so it is accepted as source data.
- Duplicates do not affect the five dimensions; they appear only in the gap count, score and impact.
- One contact per company; freshness is measured against a fixed date, not today.
