# Practical rebuild and self-assessment

Work through each exercise independently before looking at the matching chapter. Record actual values, screenshots and any failures. Do not mark an exercise complete until you can explain the logic.

| Exercise | Expected result | Done |
|---|---|---|
| Import raw CSVs with correct types and locale | 62,884 sales lines; no source rows silently removed | [ ] |
| Validate dimension and composite keys | No duplicate keys or unmatched fact references | [ ] |
| Merge product costs and prices; calculate financial columns | Revenue $55,755,479.59; cost $23,092,791.21 | [ ] |
| Build calendar and four model relationships | Unique dimension keys; single-direction filtering | [ ] |
| Write base measures without copying | Gross profit $32,662,688.38; margin 58.582% | [ ] |
| Count orders and active customers | 26,326 orders; 11,887 buyers | [ ] |
| Filter 2019 in both applications | Revenue $18,264,382.48; cost $7,566,643.58; units 68,440 | [ ] |
| Compare matched periods and construct revenue bridge | Effects sum to observed revenue difference within one cent | [ ] |
| Build RFM table and segments | 11,887 buyers; 7,272 repeat buyers | [ ] |
| Build monthly cohort matrix | Complete month zero = 100%; incomplete and future months blank | [ ] |
| Rank products and calculate cumulative profit | First 670 products reach 80% | [ ] |
| Calculate physical store productivity | Complete 2019; exclude missing/zero floor area | [ ] |
| Reproduce forecast backtest | 61 complete historical months; approximately 45% best WAPE | [ ] |
| Build scenario calculator | Zero change equals baseline; +10% price alone scales revenue by 1.10, cost unchanged | [ ] |
| Build Excel dashboard with filters | Reconcile all 18 year/channel combinations to Phase 7 cube | [ ] |
| Open or reconstruct Power BI report | Four relationships, matching controls, report opens and refreshes | [ ] |
| Complete native acceptance checks | Record evidence in Phase 9 Desktop_Acceptance.csv; document defects | [ ] |
| Write a short executive summary | Quantified finding, caveat and proposed action for each recommendation | [ ] |
| Prepare public repository | Confirm redistribution terms; exclude private data and local paths | [ ] |

## Reflection prompts
- Which calculation changes when a filter is applied, and which is a fixed snapshot?
- What happens if a dimension contains duplicate keys?
- Why does no observed purchase not necessarily imply churn?
- What assumptions would need to change before a scenario could become a forecast?
- Which checks are automated, and which require native application testing?

Use the original phase packages for scripts and supporting data. This checklist does not replace the detailed desktop acceptance tests in Phase 9.
