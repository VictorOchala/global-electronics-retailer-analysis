> Historical development guide. For the final tested deliverables, current setup and limitations, use the root README, REPRODUCE.md and DESKTOP_TEST_RESULTS.md. Private intermediate files are not included. Do not regenerate over the tested PBIP.

# Phase 3 | Relational modelling and KPI development

## 1. Purpose and prerequisites
This phase uses the complete cleaned Phase 2 data. Keep the raw CSV files separately. Use Windows desktop Excel with Power Pivot enabled and Power BI Desktop. Excel for Mac/web does not provide the full Power Pivot authoring workflow. The supplied workbook is a validation reference, not an embedded Power Pivot model.

## 2. What was done
Read all five model tables using Python CSV parsing. Verified uniqueness of each dimension key, checked every fact foreign key against the corresponding dimension, verified the composite order-line key, and checked that each order maps to one customer. All ten checks returned zero exceptions. Grouped the full fact table by month, year, product category, store channel and customer country, joining dimension attributes by key. Calculated independent sums and distinct counts per group. Built KPI_Validation.xlsx using Excel formulas for margin, average order value, delivery duration and quality status. The build script is supplied. These summaries are static control inputs, not a refreshable pivot report.

## 3. Load into Excel
1. Extract the ZIP into a local folder. Copy the absolute path of its `data` folder (no trailing slash).
2. Open a new Excel workbook. Enable Power Pivot using File > Options > Add-ins > COM Add-ins > Go, then select Microsoft Power Pivot for Excel if available.
3. Data > Get Data > From Other Sources > Blank Query. In Power Query Editor, Home > Manage Parameters > New Parameter. Name it `DataFolder`, type Text, and paste your data folder path as Current Value.
4. Create a blank query for each of DimCustomer, DimProduct, DimStore, DimDate and FactSales. Open Advanced Editor, replace all contents with the corresponding `.m` file and rename the query exactly as the file stem. The scripts parse headers and enforce types; they read the prepared CSVs rather than repeating Phase 2 raw transformations.
5. For each query choose Close & Load To, Only Create Connection, and tick Add this data to the Data Model. Save as Retail_Model.xlsx. If a query fails, check the path and CSV types before proceeding.
6. Power Pivot > Manage > Diagram View. Create the relationships listed in Data_Model.md, dragging dimension keys onto fact keys. Confirm one-to-many and active relationships. Mark DimDate as the date table using its Date column. Hide technical keys from client tools where appropriate.
7. Power Pivot > Measures > New Measure. Add the measures in DAX_Measures.md one at a time. Select FactSales as the measure table and apply appropriate formats. Use the exact expressions and names; dependent measures must be created after their dependencies.
8. Insert a PivotTable from the Data Model. Place the base measures in Values and leave Rows empty initially. Compare against the Overall tab of KPI_Validation.xlsx. Add DimDate[YearMonth] to Rows and repeat against Monthly. Test Category, Channel and customer Country separately. Do not use fact keys as descriptive labels.

## 4. Load into Power BI
1. Open a blank Power BI Desktop report. Transform data > Manage Parameters > New Parameter; create the same DataFolder text parameter.
2. Create five blank queries and paste the same M scripts as above. Close & Apply. Disable Auto date/time for the current file if available.
3. In Model view remove any incorrect automatically inferred relationships, then create the four specified active relationships using one-to-many cardinality and single cross-filter direction from dimension to fact. Mark DimDate as date table. Sort MonthName by MonthNumber.
4. In FactSales, choose New measure and paste each DAX definition separately. Format them as in the measure library.
5. Add a table visual with the base measures and compare the grand total against Overall. Then add YearMonth, Category, Channel and customer Country to separate table visuals and compare to the corresponding workbook tabs. Save Retail_Model.pbix locally.
6. To test refresh, keep the files unchanged, refresh both models and check the same totals. If you relocate the project, edit DataFolder and refresh.

## 5. KPI logic and interpretation
Revenue = sum(quantity times USD list price); cost = sum(quantity times USD unit cost); gross profit = revenue minus cost. Margin = gross profit / revenue. AOV = revenue / distinct order count within current context. Active customers = distinct purchasing customers, not all registered customers. Delivery days per line = total nonblank delivery days / count of nonblank delivery lines; missing physical-store delivery dates remain excluded. The Excel formulas in K:M implement these ratios and return blank for zero denominator. Quality checks compare actual and expected counts. DAX DIVIDE likewise returns blank on zero denominator.

## 6. Validation targets
Overall estimated revenue $55,755,479.59; COGS $23,092,791.21; gross profit $32,662,688.38; margin 58.582%; 26,326 orders; 197,757 units; 62,884 lines; 11,887 active customers; 13,165 delivered lines; 59,626 summed delivery days; AOV $2,117.89; line-weighted delivery 4.53 days. Compare monetary totals to within $0.01 and integer counts exactly. Margin and AOV should agree before display rounding. Check that category revenue sums to overall revenue, but do not sum distinct order/customer counts across categories. Clear all slicers before checking overall. Filter to 2021 and verify partial-year coverage. Test an empty period, which should produce blank ratios.

## 7. Decisions and limitations
USD is the common reporting currency. All prices and costs are estimates; no realised transaction prices or operating costs exist. The calendar extends beyond the observed period; filter IsObservedDate = 1 for observed-date reporting, and compare equal periods for time intelligence. Customer country is not store country. The native models and DAX/M scripts have not been executed here; desktop validation remains outstanding. The control workbook has been generated and its formulas evaluated independently. No report dashboard is claimed in this phase.

## 8. Interview practice
Explain why a fact table has order-line grain, why dimensions require unique keys, why filters should flow from dimensions to fact, why DISTINCTCOUNT is non-additive, and why a weighted gross margin is more meaningful than averaging individual margins. Rebuild the model without copying the instructions verbatim, then reconcile the results.
