# Data Dictionary

`synthetic_client_data.csv`: UTF-8, 400 rows, one company record with one contact slot per row. All data is synthetic. Rules are in `data_quality_rules.md`.

Lists are separated by `; `. A blank cell means "none" or "not available".

## Company information
| Field | Type | Description and allowed values |
|---|---|---|
| company_id | text, unique | CMP-0001 to CMP-0400 |
| company_name | text | Invented name. Duplicate records carry a variant (capitals, spacing, legal suffix dropped, "(Group)") |
| industry | category | IT & Software Services; Healthcare & Pharmaceuticals; Finance & FinTech; Manufacturing; Professional Services; Telecommunications; Retail & E-commerce; Energy & Utilities; Logistics & Transportation; Construction & Engineering |
| country | category | United States, Canada, Mexico, United Kingdom, Ireland, Germany, France, Netherlands, Belgium, Spain, Italy, Switzerland, Sweden, Denmark, Poland |
| website_status | category | Active; Inactive; Invalid URL; Missing |
| company_phone_status | category | Valid; Invalid; Missing |
| company_address_status | category | Complete; Incomplete; Outdated; Missing |

## Contact information
| Field | Type | Description and allowed values |
|---|---|---|
| contact_id | text, unique | CON-0001 to CON-0400. Exists even when no decision-maker is identified |
| contact_name | text | Invented name; blank = no decision-maker |
| job_title | category | Chief Executive Officer; Managing Director; Chief Operating Officer; Chief Financial Officer; Chief Information Officer; Chief Data Officer; Head of Operations; IT Director; Procurement Director; blank |
| linkedin_status | category | Available; Missing; Employer Mismatch; Not Applicable |
| email_status | category | Valid; Invalid; Missing; Domain Mismatch; Not Applicable |
| contact_phone_status | category | Valid; Invalid; Missing; Not Applicable |

No email addresses, phone numbers or profile links are stored.

## Data quality assessment
| Field | Allowed values |
|---|---|
| completeness_status | Complete; Partially Complete; Critically Incomplete |
| accuracy_status | Accurate; Unconfirmed; Issues Found |
| freshness_status | Current; Partially Outdated; Outdated |
| validity_status | Valid; Invalid |
| consistency_status | Consistent; Inconsistent |
| duplicate_status | Unique; Primary Record (original that has a duplicate); Duplicate Record |

## Gap identification
| Field | Type | Description |
|---|---|---|
| missing_fields | list | decision_maker, email, company_website, company_phone, company_address, linkedin, contact_phone |
| invalid_fields | list | email, company_website, company_phone, contact_phone |
| gap_category | category | No Gap; Single Minor Gap; Single Moderate Gap; Multiple Gaps; Critical Gap |
| total_gap_count | integer | Missing + invalid + outdated + inconsistent items, plus 1 for a duplicate |

## Prioritisation and assessment
| Field | Allowed values |
|---|---|
| enrichment_priority | High; Medium; Low; No Action |
| business_impact | Decision-Maker Access Blocked; Direct Outreach Blocked; Company Validation Risk; Reporting Integrity Risk; Targeting Accuracy Reduced; Limited Channel Coverage; No Impact |
| enrichment_status | Not Required (no gaps); Completed (gaps previously closed); Not Started; In Progress; Awaiting Verification |
| verification_status | Verified; Not Verified; In Verification |
| readiness_status | Ready; Needs Attention; Requires Enrichment; Under Verification |
| data_quality_score | Integer 0 to 100 |

## Supplementary fields (added so every score can be traced)
| Field | Type | Description |
|---|---|---|
| outdated_fields | list | company_address, job_title, company_profile |
| inconsistent_fields | list | email, linkedin_employer |
| duplicate_of | text | company_id of the Primary Record; filled only for duplicates |
| last_verified_date | date (YYYY-MM-DD) | Last profile check; drives company_profile freshness |
