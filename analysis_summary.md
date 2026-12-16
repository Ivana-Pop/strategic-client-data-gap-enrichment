# Analysis summary
Synthetic dataset, 400 records. Percentages use 400 unless stated. See `methodology.md`.

## A. Overview
Mean score 81.7 (median 85). 95 records (23.8%) have no gap; 305 (76.3%) need attention; 119 (29.8%) have a critical gap; 16 (4.0%) are duplicates.

## B. Dimensions
| Dimension | Distribution |
|---|---|
| Completeness | Complete 173 (43.3%), Partially 156 (39.0%), Critically incomplete 71 (17.8%) |
| Accuracy | Issues found 171 (42.8%), Unconfirmed 124 (31.0%), Accurate 105 (26.3%) |
| Validity | Valid 321 (80.3%), Invalid 79 (19.8%) |
| Consistency | Consistent 372 (93.0%), Inconsistent 28 (7.0%) |
| Freshness | Current 301 (75.3%), Partially outdated 49 (12.3%), Outdated 50 (12.5%) |

Accuracy is the weakest dimension, but 31% of it is unverified rather than wrong; verification effort alone would lift it. Consistency is the strongest.

## C. Gap ranking (517 gap occurrences)
Company address 67 (16.8%); contact phone 64 (16.0%); LinkedIn 61 (15.3%); company phone 52 (13.0%); email 50 (12.5%); stale profile 50 (12.5%); no decision-maker 47 (11.8%); outdated job title 47 (11.8%); website 40 (10.0%); LinkedIn employer mismatch 23 (5.8%); duplicate 16 (4.0%). The most common gaps are mostly medium or minor; the critical ones (email, decision-maker, website) rank 5th to 9th.

## D. Priority
High 119 (29.8%), Medium 130 (32.5%), Low 56 (14.0%), No action 95 (23.8%). High is driven by email (50), no decision-maker (47) and website (40). Medium is driven by address (44), stale profile (40), company phone (37) and outdated title (36). Low is contact phone (29) and LinkedIn (27) only.

## E. Business impact
Targeting accuracy reduced 118 (29.5%); no impact 95 (23.8%); limited channel coverage 56 (14.0%); direct outreach blocked 50 (12.5%); decision-maker access blocked 47 (11.8%); company validation risk 22 (5.5%); reporting integrity risk 12 (3.0%). 97 records (24.3%) cannot be contacted directly or through a named decision-maker. Impact is first-match, so 4 duplicates with a higher-ranked gap appear under another category.

## F. Readiness
Needs attention 131 (32.8%); Ready 107 (26.8%); Requires enrichment 104 (26.0%); Under verification 58 (14.5%). Only about one in four records is campaign-ready. 16 of the 58 under verification still carry a critical gap, so critical workload is 119, not 104.

## G. Industry (designed patterns, not benchmarks)
| Industry | n | Avg score | With gaps | Critical | Ready |
|---|---|---|---|---|---|
| Logistics & Transportation | 32 | 74.5 | 84.4% | 53.1% | 18.8% |
| Manufacturing | 50 | 75.4 | 88.0% | 38.0% | 16.0% |
| Construction & Engineering | 28 | 79.3 | 75.0% | 28.6% | 25.0% |
| Telecommunications | 30 | 80.2 | 83.3% | 30.0% | 20.0% |
| Professional Services | 42 | 81.1 | 76.2% | 33.3% | 31.0% |
| Retail & E-commerce | 40 | 81.4 | 82.5% | 30.0% | 17.5% |
| Energy & Utilities | 32 | 83.1 | 78.1% | 28.1% | 25.0% |
| IT & Software Services | 54 | 84.8 | 72.2% | 24.1% | 35.2% |
| Finance & FinTech | 48 | 86.3 | 66.7% | 18.8% | 37.5% |
| Healthcare & Pharmaceuticals | 44 | 88.1 | 61.4% | 20.5% | 34.1% |

The dashboard also shows priority and readiness mixes per industry.

## H. Duplicates
368 unique, 16 primary, 16 duplicate (4.0%), so 384 distinct companies. Each duplicate maps to one primary with the same country and industry. Duplicates average 70.9 versus 74.7 for their primaries, and none is Ready. Risks: double outreach, split activity history and overstated pipeline counts.

## Five key findings
1. Only 95 of 400 records (23.8%) are gap-free, and 305 (76.3%) need attention; mean score 81.7.
2. 119 records (29.8%) have a critical gap, led by email (50), no decision-maker (47) and website (40). 97 records cannot be contacted directly or through a named decision-maker.
3. Only 107 records (26.8%) are Ready; enrichment workload is larger than the readiness label suggests because 16 critical-gap records sit under verification.
4. The most frequent gaps (address, phones, LinkedIn) are not the most damaging; prioritising by severity rather than frequency targets the 119 critical records first.
5. In this synthetic data, Logistics (74.5) and Manufacturing (75.4) score lowest and Healthcare (88.1) highest; this is a designed pattern with samples of 28–54, not a market finding.
