> Historical development guide. For the final tested deliverables, current setup and limitations, use the root README, REPRODUCE.md and DESKTOP_TEST_RESULTS.md. Private intermediate files are not included. Do not regenerate over the tested PBIP.

# Phase 7: Build and reproduce the Excel dashboard

## 1. Objective and inputs
Create an executive reporting workbook that connects the earlier financial, customer and forecast analyses. The source is the Phase 3 FactSales and customer, product and store dimensions, Phase 5 CustomerRFM and CohortRetention, and Phase 6 MonthlyHistory. All inputs used are included in `data/`. The generated DashboardCube is not a new transaction table.

## 2. What was done
The Python build script reads all 62,884 sales lines and joins each line to the dimensions through ProductKey, StoreKey and CustomerKey. It aggregates financial amounts in integer cents to avoid floating-point accumulation error. For each observed year, it builds selections for All, Online and Physical. Within each selection it builds KPI totals, month totals, product category totals and customer country totals. Distinct orders and customers are calculated from sets at each grain, rather than summing distinct counts across groups. Missing combinations are explicitly zero in the cube. The source is not modified. All controls reconcile to Phase 3.

## 3. Recreate the cube in Excel using Power Query
1. Data > Get Data > From File > From Text/CSV. Import FactSales and the three dimension CSVs. Set keys to consistent whole number types, OrderDate to Date and USD amounts to Fixed Decimal Number. Set category, country and channel to text.
2. In FactSales use Home > Merge Queries (Left Outer) on ProductKey, StoreKey and CustomerKey respectively. Expand Category, Channel and customer Country only. Confirm row count remains 62,884. Name the joined query JoinedSales.
3. Add Date.Year([OrderDate]) and Date.Month([OrderDate]) as Year and Month using Add Column > Custom Column. Set both to whole number.
4. Create a reference to JoinedSales, replace Channel with All, then append it to JoinedSales. This produces two representations of each sales line, one for its channel and one for All. Do not sum these representations together.
5. For each breakdown, reference the appended table. Add Breakdown and Member columns: KPI/Total, Month/month number converted to text, Category/category name, Market/customer country. Group each query by Year, Channel, Breakdown and Member. Use Advanced Group By and All Rows, then calculate the following from each grouped table `Rows`:
   * Revenue USD: `List.Sum([Rows][EstimatedRevenueUSD])`
   * COGS USD: `List.Sum([Rows][EstimatedCOGSUSD])`
   * Profit USD: revenue less COGS
   * Units: `List.Sum([Rows][Quantity])`
   * Orders: `List.Count(List.Distinct([Rows][OrderNumber]))`
   * Customers: `List.Count(List.Distinct([Rows][CustomerKey]))`
   * Lines: `Table.RowCount([Rows])`
6. Remove Rows and append all four grouped queries. Compare to DashboardCube.csv. The supplied build also creates all possible year/channel/member combinations, including zero-sale cells. Missing matches in SUMIFS likewise yield zero. Load the result to a sheet named DashboardCube in column order Year, Channel, Breakdown, Member, Revenue USD, COGS USD, Profit USD, Units, Orders, Customers, Lines. For a refreshable alternative, convert the output into an Excel table called Cube and replace the fixed ranges in the next step with structured references.

## 4. Build the executive page
1. Create Executive. Put Year in A4, 2019 in B4, Channel in E4 and All in F4. Data > Data Validation > List, set B4 source to `2016,2017,2018,2019,2020,2021`; F4 source to `All,Online,Physical`.
2. Place the eight cards as in the supplied workbook. In A7 enter:
   `=SUMIFS(DashboardCube!$E$2:$E$523,DashboardCube!$A$2:$A$523,$B$4,DashboardCube!$B$2:$B$523,$F$4,DashboardCube!$C$2:$C$523,"KPI",DashboardCube!$D$2:$D$523,"Total")`
   For profit E7 use column G; orders M7 column I; units A11 column H; customers E11 column J; COGS M11 column F. Margin I7 is `=IFERROR(E7/A7,0)` and average order value I11 is `=IFERROR(A7/M7,0)`. Use USD, percentage and whole number formats appropriately. A zero denominator is displayed as zero for dashboard convenience, not a meaningful measured ratio.
3. Below the dashboard (rows 48 onward), create month, category and market helper tables. Copy the SUMIFS pattern, replacing KPI with Month, Category or Market, and Total with the corresponding member cell. For month 3 onward when 2021 is selected return NA() so that a chart does not present unobserved months as zero. February 2021 is a partial observation.
4. Insert a line chart for monthly revenue/profit and bar charts for category revenue, category profit and market revenue. Set chart titles, USD axes and legible labels. Use the helper ranges as the chart data, so dropdown selections recalculate the visuals. Set automatic calculation in Formulas > Calculation Options.
5. Apply navy headings, teal card labels and pale teal KPI fills. Use yellow fill for editable cells. Do not mistake this layout for native slicers.

## 5. Customer page
Import CustomerRFM.csv, then group Segment by customer count, sum RevenueUSD and sum ProfitUSD. Each customer appears once. Display a bar chart for customer counts. Import CohortRetention.csv, preserving blank unobserved cells, and format M0 through M12 as percentages. Apply a colour scale to M1:M12. The segment and cohort figures are fixed across the Executive selection and refer to the Phase 5 cutoff of 20 February 2021. They must be recalculated, not merely filtered, to establish new as-of dates. Refer to Phase 5 for RFM scoring and cohort definitions.

## 6. Scenario page
Link baseline revenue to Executive!A7 and baseline COGS to Executive!M11. Set B5:B7 to zero and format as percentages. Baseline profit B12 = B10-B11. Projected revenue B13 = B10*(1+B5)*(1+B6). Projected COGS B14 = B11*(1+B7)*(1+B6). Projected profit B15 = B13-B14. Margin B16 = IFERROR(B15/B13,0). Profit change B17 = IFERROR(B15/B12-1,0). Insert a two-value chart of baseline and projected gross profit. Inputs are independent assumptions; avoid changes at or below -100%. Negative volume/price/cost is not a meaningful simulation. Test 0% inputs, then price +5%, volume unchanged, cost unchanged. Projected profit should rise by 5% of baseline revenue. This is a sensitivity tool, not a causal estimate of price elasticity.

## 7. Forecast page
Import MonthlyHistory.csv. Plot 61 complete months from January 2016 to January 2021. Append February through July 2021. Naive predictions equal the January 2021 observed revenue (absolute reference to the final historical cell). Keep unobserved actuals blank, including February: actual February source data is partial and deliberately excluded from the training series. Phase 6 selected the naive method using historical WAPE of 45.0%; do not treat this as a reliable current forecast. See Phase 6 for competing models and validation.

## 8. Validation and interpretation
The six additive checks compare All-channel KPI totals across years to the full transaction data: revenue $55,755,479.59; cost $23,092,791.21; gross profit $32,662,688.38; units 197,757; orders 26,326; sales lines 62,884. Distinct customer count across all years is 11,887, but cannot be summed across years. Each order belongs to one year, which makes yearly order counts additive in this dataset. Default 2019 All: revenue $18,264,382.48; COGS $7,566,643.58; profit $10,697,738.90; 9,083 orders; 68,440 units; 6,497 active customers. Test B4 and F4 selections against the cube, including 2021. Test the three scenario inputs and verify the chart updates. Native Excel testing is still required. The exported workbook was generated using artifact_tool and its calculated default values were inspected; it does not contain native PivotTables, live Power Query or embedded Power Pivot relationships.

## 9. Power BI handoff
Use Phase 3 FactSales and the original dimensions, not the dashboard cube, for a relational Power BI model. Set the date dimension relationship to OrderDate; use one-to-many, single direction dimension-to-fact relationships. Use SUM for revenue, COGS, units; DISTINCTCOUNT for orders and customers; DIVIDE for margins and order value. Add year and channel slicers. Reconcile to Excel's exact default selection before adding further pages. Use RFM and cohort snapshots as separate tables with explicit cutoff context. A future Power BI implementation will supply the full report design and measures. No PBIX file is included in this phase.

## 10. Rebuild the exact supplied workbook
Use Python 3 with artifact_tool installed. Run `python build_dashboard.py` from the extracted folder. The script reads the included CSVs, rebuilds the cube and workbook, and attempts a preview render. The native Excel reproduction described above is an alternative and is not claimed to be the execution method. Preserve the previous source datasets and check redistribution terms before GitHub publication. Financial amounts are estimated from list prices and unit costs, not realised revenue or net profit.
