# Enrichment Action Plan
Synthetic dataset; a proposal, not an implemented process. Roles are suggestions. Time limits are **illustrative and need business approval**. Counts are from the synthetic snapshot and overlap across levels (a record can need work at more than one level).

## 1. Ownership (suggested roles)
| Role | Responsibility |
|---|---|
| Data Steward | Owns the queue, priorities, escalations and Ready certification |
| Research Analyst | Researches and records evidence for gaps |
| Independent Verifier | Checks the analyst's evidence; never verifies own work |
| Data Owner / Account Owner | Decides on contested merges and unresolved records |

## 2. Priority levels
### Priority 1: Critical gaps (119 records)
**Scope:** email gap (50: missing 20, invalid 24, domain mismatch 6), no decision-maker (47), website gap (40); includes 16 records currently Under Verification. Records can have several (10 email+website, 8 decision-maker+website).

| Gap | Activity | Required evidence / checks |
|---|---|---|
| No decision-maker | Identify a named role-holder (CEO, MD, COO, CFO, CIO, CDO, Head of Operations, IT or Procurement Director) | Two independent sources showing person, title and employer; source and date logged. Personal details stay in the source system only |
| Email gap | Find or correct the address | Syntax valid; domain matches the company's active website; deliverability check result recorded; mismatch records reconciled |
| Website gap | Find or correct the site | Site resolves; content matches company name and address; not parked or inactive |
| Under Verification with critical gap | Keep in Priority 1 queue | Same evidence; verification continues, but record stays flagged "critical open" until the gap itself is closed |

**Escalation:** unresolved after the agreed time limit (illustrative: set by the business) → Data Steward; still unresolved → Data Owner decides: contact the client, mark unreachable or retire.
**Ready conditions** (dataset rule): Verified, score 90 or more, no critical or medium gap, and not under verification. Additionally propose: evidence logged and a second person has checked it.

### Priority 2: Data quality improvement
**Scope:** company address (67: missing 56, outdated 11), company phone (52), outdated profile (50), outdated job title (47), LinkedIn employer mismatch (23). Of these, 127 of the 130 Medium-priority records carry at least one (the other 3 are Medium only because they are duplicates).
| Gap | Activity | Completion criteria |
|---|---|---|
| Address | Confirm against official or company source | Full, current address; source logged |
| Company phone | Confirm number reaches the company | Valid format and a confirmed answer or source |
| Stale profile | Re-verify profile | `last_verified_date` within 365 days with evidence |
| Job title | Check against current source | Title matches current source; outdated flag cleared |
| LinkedIn employer | Compare profile employer to the company | Employer matches, or profile marked not usable |
**Update frequency (proposed):** annual full re-verification, since the dataset's freshness rule is 365 days; shorter cycles for critical-contact data if the business agrees.
**Quality control:** sample-based second check of completed items by the Independent Verifier (sample size to be set by the business).

### Priority 3: Maintenance and optimisation
**Scope:** contact phone (64), LinkedIn (61), duplicates (16), freshness monitoring.
- *Contact phone and LinkedIn:* fill when a record is otherwise touched, or in scheduled batches. Done when valid phone or verified profile is recorded.
- *Duplicates:* review all 16 duplicate–primary pairs. Decide merge, keep or retire; keep one record with the combined history. Check the 4 Ready primaries first. Add fuzzy name matching at intake.
- *Freshness:* monthly report of records approaching 365 days; re-queue them.
- *Preventive checks:* validation of email domain, website status and phone format when data enters.

## 3. Workflow
| Stage | Purpose | Main activity | Output | Quality control |
|---|---|---|---|---|
| 1. Client dataset intake | Accept data in a known state | Load file, log source and date | Raw dataset with load record | Record count and column checks match source |
| 2. Data segmentation | Group work sensibly | Split by country, industry, source | Segments | Segment totals equal total records |
| 3. Data quality assessment | Measure quality | Score completeness, accuracy, validity, consistency, freshness | Dimension statuses, score | Recalculate from rules; zero mismatches |
| 4. Gap identification | List what is wrong | Record gap type per record (missing, invalid, outdated, inconsistent, duplicate) | Gap lists and counts | Gap lists reconcile with status columns |
| 5. Risk and priority classification | Decide order | Assign priority and impact by rule | Prioritised queue | Priority checked against rule; note first-match limitation |
| 6. Targeted research and enrichment | Close gaps | Research with logged evidence | Updated fields plus evidence | Evidence recorded for every change |
| 7. Independent quality verification | Confirm correctness | Second person re-checks evidence | Verified, rejected or returned | Verifier ≠ enricher; rejections logged with reason |
| 8. Readiness certification | Release usable records | Re-run scoring; apply Ready rule | Ready records | Ready only if Verified, no critical or medium gap, score 90+ |
| 9. Ongoing monitoring | Prevent decay | Monthly KPIs, freshness and duplicate checks | KPI report; re-queued records | Trend review by Data Steward |

**Path from gap to Ready:** gap identified (4) → classified (5) → researched with evidence (6) → status Awaiting Verification → independently verified (7) → score recalculated and Ready rule applied (8). A rejected record returns to stage 6, and the rejection counts towards the failed-verification rate. A record keeps its gaps listed until verification completes.

## 4. Completion criteria summary
- **Gap closed:** evidence logged and field passes its check.
- **Record verified:** an independent verifier confirms.
- **Record Ready:** Verified, no critical or medium gap, score ≥ 90, no duplicate unresolved against it (proposed addition).
- **Programme complete for a batch:** every critical record is Ready, retired or formally escalated.

## 5. Proposed refinement: documented as unavailable
Some data points are not publicly available, so 100% completeness is not always realistic. Proposal: a critical data point may be closed as *verified*, *updated* or *documented as unavailable* (with the sources searched and the date). A record would be research-ready once all defined critical data points are in one of those states. The dataset's current Ready rule has no "unavailable" outcome, so this refinement is not reflected in any reported figure and would need business approval.
