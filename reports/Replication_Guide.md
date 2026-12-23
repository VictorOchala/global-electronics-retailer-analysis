# Phase 10 | Reporting replication guide

## 1. Assemble the evidence
Extract Phases 4, 5, 6 and 9 into separate folders. Open each metrics.json (Phase 9 uses Validation.json) alongside the associated Findings.md and QA_Report.md. Check the source data preparation and KPI definitions in Phases 2 and 3. Do not copy customer names or birth dates into the report.

## 2. Reconcile the executive figures
In Excel, load FactSales.csv from Phase 2 as a table. Sum EstimatedRevenueUSD and EstimatedCOGSUSD, subtract cost from revenue, then divide profit by revenue. Use distinct counts of OrderNumber and CustomerKey in Power Pivot, or UNIQUE and ROWS on the respective table columns in current Excel. Sum Quantity. Compare with Phase 9: revenue $55,755,479.59; cost $23,092,791.21; profit $32,662,688.38; orders 26,326; buyers 11,887; units 197,757. Format USD amounts to two decimal places and margin to two percentage decimals. Round only display values.

## 3. Build the evidence charts
In Excel insert a PivotTable with calendar year on rows and estimated revenue on values. Filter to 2016 through 2020; insert a column chart and set axis units to millions. For the category chart, use category on rows and estimated revenue and COGS on values; calculate gross profit as their difference, sort by revenue and retain the five highest-revenue categories. Insert a horizontal bar chart of gross profit. In Power BI use equivalent measures and DimDate/DimProduct fields. The supplied charts were generated with Matplotlib from the Phase 4 metrics, not screenshots from Excel or Power BI.

## 4. Interpret the financial change
Compare complete 2019 and 2020 years: percentage change = (current revenue / prior revenue)-1. Build a two-component revenue bridge: volume effect = (current units - baseline units) * baseline average revenue per unit; price/mix effect = current units * (current average revenue per unit - baseline average revenue per unit). Sum both effects with baseline revenue to obtain current revenue. Compare January 1 to February 20 for both 2020 and 2021 using the same date boundaries. Explain that the bridge does not identify causal drivers or isolate pricing.

## 5. Integrate customer and operational evidence
Use Phase 5 RFM segment counts and revenues, checking that counts sum to 11,887. Divide 7,272 repeat buyers by that total. Read the RFM scoring rules and cohort blank/zero policy in Phase 5. Use the first ranked product row reaching 80% cumulative gross profit (670 products). Compare online delivery durations from Phase 4 at order grain. Explain why floor-area productivity is not operating profit. Link each finding to a proposed action, not a proven intervention.

## 6. Explain the forecast and scenario
Open Phase 6 Backtest and Scenario worksheets. WAPE = sum absolute forecast errors / sum actual revenue. Compare the three models on the same rolling one-month evaluation window. For the six-month baseline use January 2021 revenue each month. Recalculate the scenario: revenue = baseline revenue * 1.03 * 0.98; COGS = baseline cost * 1.04 * 0.98; subtract and compare with baseline gross profit. Gross profit increases $26,405.64, while margin declines. Document the fixed assumptions and lack of independent holdout. Do not treat forecasts as reliable budgets.

## 7. Write and check the report
Start with an executive decision, then give quantified evidence, method, interpretation, action and limitations. Use the supplied action plan as a proposed management response. Include the original data source and Phase 9 QA status. Keep the report historical and label all revenue and profitability as estimates. Review the Markdown in a GitHub preview; retain both chart PNG files beside it. Review each PDF page for legibility. Do not claim native Excel or Power BI testing was completed.

## 8. Reproduce the generated files
Install Python packages reportlab and matplotlib (`python -m pip install reportlab matplotlib`). Put the original Phase 4, 5, 6 and 9 ZIP files in a single directory. Run `python build_report.py /path/to/that/directory` from this package. The script reads the archived metrics, verifies financial and customer totals, regenerates both charts, both PDFs and the Markdown report. Narrative text is a fixed interpretation of the current dataset, so manually update claims if source metrics change. It is not a dynamic reporting pipeline. The code is supplied for reproducibility; no desktop application is needed for this phase.
