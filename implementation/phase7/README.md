> Historical development guide. For the final tested deliverables, current setup and limitations, use the root README, REPRODUCE.md and DESKTOP_TEST_RESULTS.md. Private intermediate files are not included. Do not regenerate over the tested PBIP.

# Phase 7 | Excel executive dashboard

Open `Retail_Executive_Dashboard.xlsx` in desktop Excel. Start on Executive and change the yellow Year (B4) and Channel (F4) controls. Open Scenario to change the three yellow percentage assumptions. Customer and Forecast show independent historical analyses. Checks contains six reconciliation tests. Sources explains scope and provenance.

Read `documentation/Replication_Guide.md` for the full methodology and reconstruction instructions. The workbook is self-contained for its existing data. The `data/` folder contains the input snapshots and generated dashboard cube; the build script regenerates the workbook using Python and artifact_tool. Retain previous phases.

The dashboard is formula-driven, not a native Power Pivot / Power Query dashboard. Native Excel and Power BI functionality has not been exercised in this environment. Estimated financials use USD list prices and product costs. 2021 is incomplete. The historical forecast has 45% WAPE; it is not a current forecast. Review source redistribution terms before publishing the supplied data publicly.
