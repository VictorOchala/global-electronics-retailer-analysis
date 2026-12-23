> Historical development guide. For the final tested deliverables, current setup and limitations, use the root README, REPRODUCE.md and DESKTOP_TEST_RESULTS.md. Private intermediate files are not included. Do not regenerate over the tested PBIP.

# Global Electronics Retailer | Phase 2

Preparation package for an Excel and Power BI portfolio project. Source: Maven Analytics Global Electronics Retailer. Start with `documentation/Replication_Guide.md`. The Excel workbook contains dimensions, QA, control totals, monthly aggregates and a 100-row fact preview. The full fact table is in `data/processed/FactSales.csv`. Power Query scripts load the CSVs; Python script reproduces preparation from original source. No native Excel query connections or Power BI model have been created or tested. Raw files excluded to minimise disclosure; verify source redistribution terms before public release. All monetary results are list-price estimates.
