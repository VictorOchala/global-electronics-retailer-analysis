> Historical development guide. For the final tested deliverables, current setup and limitations, use the root README, REPRODUCE.md and DESKTOP_TEST_RESULTS.md. Private intermediate files are not included. Do not regenerate over the tested PBIP.

# Quality assurance report

## Scope and outcome
All seven phase archives (2–8) were inspected. Raw sales were independently joined to products and exchange rates using the original CSV files; processed sales were compared field by field. Customer and store references, quantities and delivery durations were checked. Customer RFM inputs, cohort retention, forecasting history and scores, and all 522 dashboard cube rows were independently reconciled. Six Excel workbooks were inspected for stored error cells. Power BI relationship endpoints, measure counts, page counts and visual field references were inspected structurally, not executed.

## Control totals
| Metric | Expected |
|---|---:|
| Sales lines | 62,884 |
| Orders | 26,326 |
| Units | 197,757 |
| Active customers | 11,887 |
| Estimated revenue USD | 55,755,479.59 |
| Estimated COGS USD | 23,092,791.21 |
| Estimated gross profit USD | 32,662,688.38 |
| Estimated gross margin | 58.58% |

## Results and risks
- 48 checks passed; no automated failures. See `QA_Results.csv` for observed and expected values.
- The initial cohort test treated February 2021 as complete, causing 13 false discrepancies. Inspection of Phase 5 established that incomplete months were deliberately blanked; the independent test was corrected to match this documented policy. No source files were changed.
- Phase 3 has one formula without a stored value. No stored error cells were found in any of the six workbooks. Neither result establishes that all formulas recalculate correctly in Excel.
- Forecast WAPE is 45.00% for naive, 113.85% for seasonal naive and 51.03% for trailing three-month mean. One-step model selection does not validate six-step accuracy. Treat the forecast as a demonstration, not a dependable planning estimate.
- Revenue and gross profit use product list prices and costs, not realised transaction prices. Currency rate direction is assumed from the data; never aggregate different local currencies together.
- February 2021 is incomplete. Full-year or full-month growth comparisons and Power BI time-intelligence visuals require explicit comparable-period filters. Cohort retention excludes incomplete February.
- Power BI references are valid structurally; native project opening, DAX execution, refresh, visual behaviour and relationship propagation remain untested. Excel uses shared processed data rather than an established live Power BI connection.
- Public redistribution permission is unresolved. Keep raw customer names and birthdays out of published files. Do not publish source CSVs until permitted.

## Release decision
Offline checks passed. Do not claim fully tested native Excel or Power BI functionality until the desktop acceptance checklist is complete. Business report preparation may proceed using the verified control totals and clearly documented limitations.
