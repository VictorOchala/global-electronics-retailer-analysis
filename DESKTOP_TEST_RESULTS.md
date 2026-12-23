# Desktop test results | December 2026

Evidence: owner-provided Windows Excel and Power BI Desktop screenshots in the project conversation, 22–23 December 2026. Selected acceptance tests only; not exhaustive coverage. Original offline QA recorded 48 passed checks.

| Area | Result | Evidence / scope |
|---|---|---|
| Excel executive | Pass | 2019 All and Online, 2021 All; eight KPIs at displayed precision; all six reconciliation checks PASS |
| Excel customer | Pass | 11,887 customers, segment totals, cohort missing periods blank |
| Excel scenario | Pass | 2021 baseline and +10% price/+5% volume/+3% cost: profit $734,441, margin 61.2% |
| Excel forecast | Pass after correction | Empty chart cells changed to gaps; observed history ends January 2021, projection February–July 2021 |
| Power BI open / refresh | Pass | Corrected report version schema; configured local source; refresh and apply succeeded |
| Executive performance | Pass | 2019 Online: $3.91m, $2.29m, 2,006 orders, 1,841 customers |
| Product and market | Pass (interaction) | 2019 Computers filters update all four charts; exact bar values not independently observed |
| Customer intelligence | Pass | Champions 1,785, $18.79m revenue, $11.06m profit; independent retention chart unchanged |
| Channel and delivery | Pass (selected metrics) | 2019 delivery 4.08 days, online share 21.4%; charts responsive |
| Scenario simulator | Pass | 2019 +10% price/+5% volume/+5% cost: $21.10m revenue, $12.75m profit, 60.5% margin |
| Report presentation | Pass for observed changes | Dropdowns, theme, headings, exact counts, date axes and labels; saved definition confirms 0% defaults and strict single-select; owner confirmed final reset |

## Remaining limitations

- Five planned Excel tests covered the final dashboard only, not every intermediate workbook or all 18 filter combinations. Invalid scenario inputs are not blocked; the two input cells may have inconsistent formatting in the saved copy. Some category labels are truncated.
- No controlled source-change refresh test or exhaustive DAX test has been observed. The owner reports completing final local opening checks before publication. The Excel workbook downloaded from GitHub was observed opening successfully in Protected View; this was an access and opening check, not a repeat of the functionality tests. A fresh installation and refresh of the public Power BI project has not been independently verified. The published Power BI definition requires local configuration and data preparation.
- Screenshots are cropped excerpts from actual sessions, not generated previews. Some show selected test scenarios; not all represent the saved default state.
- Original development documentation records historical draft status and does not supersede this summary.

The public Excel package differs from the tested original only in two metadata XML parts (author and absolute save path). All worksheet, formula, chart and cached data parts are unchanged. The public PBIP differs from the uploaded final project only in the DataFolder parameter, with the local path replaced by a placeholder. The data-only preparation script reproduced all 11 required CSV tables row-for-row against the private inputs.
