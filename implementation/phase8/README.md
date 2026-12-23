> Historical development guide. For the final tested deliverables, current setup and limitations, use the root README, REPRODUCE.md and DESKTOP_TEST_RESULTS.md. Private intermediate files are not included. Do not regenerate over the tested PBIP.

# Phase 8 | Power BI reporting and Excel integration

**Status:** Source data and structural checks passed. Power BI Desktop execution pending. This is an editable PBIP draft, not a verified PBIX file.

## Start here
1. Extract the entire ZIP into one folder on Windows. Do not separate the project folders.
2. Read `documentation/Replication_Guide.md`.
3. Run `py configure_path.py` from the extracted folder (Python 3 required), or edit the DataFolder expression in `power-bi/Retail.SemanticModel/model.bim` as described in the guide.
4. Open `power-bi/Retail.pbip` in Power BI Desktop. Enable project/enhanced report format support if required. Refresh, validate and save a local PBIX if desired. If opening fails, follow the manual reconstruction guide.
5. Apply `Retail_Theme.json` via View > Themes > Browse for themes.

The report draft contains five pages, 38 visual definitions, 30 measures and four star-schema relationships. Excel and Power BI share the same processed CSV data and KPI definitions; the Phase 7 Excel workbook is a separately generated snapshot, not a live linked source. Forecasting remains in Excel (Phase 6). Customer RFM and cohort analyses are fixed historical snapshots. Financial figures are estimates in USD. 2021 is partial. Do not publish the source data until redistribution rights are verified.

`build_powerbi.py` regenerates the project using sibling folders named phase3, phase5 and phase6 from the earlier packages. It is optional; the prebuilt files are included.
