> Historical development guide. For the final tested deliverables, current setup and limitations, use the root README, REPRODUCE.md and DESKTOP_TEST_RESULTS.md. Private intermediate files are not included. Do not regenerate over the tested PBIP.

# Global Electronics Retailer | Master learning and replication guide

## Start here
This is a practical curriculum for rebuilding the portfolio, not a claim that native Excel or Power BI functionality has been tested. Use the original six CSVs and the phase ZIPs 2 to 10. Keep each extracted phase in its own folder. Use Windows desktop Excel with Power Query and Power Pivot and Power BI Desktop. Python is optional for the native rebuild but required for reproducing the supplied generated snapshots. Follow the environment requirements in each original chapter. The original data covers 1 January 2016 to 20 February 2021; source prices and costs are estimates, not actual realised financial results.

## Phase 1 | Define the assignment
Act as a retail analyst asked to diagnose performance and identify actionable opportunities. Define the grain as an order line, reporting currency as USD, and distinguish customer market from store location. Use the six supplied files (Sales, Products, Customers, Stores, Exchange_Rates, Data_Dictionary). Preserve raw files privately. Success means matching control totals, producing interpretable charts, documenting assumptions and demonstrating a reproducible workflow. Do not claim discount effectiveness, net profit or causal effects. Check data redistribution terms before publishing.

## Recommended rebuild sequence
Start a new workbook rather than editing the supplied snapshots. Complete each chapter in order. Save milestone versions and evidence of reconciliation. For Power BI, use the same processed tables, then test the native model independently. A direct connection to named Excel staging tables is an optional alternative, not already implemented. At the end, write a report from your verified findings and complete the desktop acceptance checklist. The detailed chapters below preserve the actual instructions from each prior package, including limitations and optional Python reproduction paths.

| Phase | Activity | Evidence to retain |
|---|---|---|
| 1 | Scope and source inventory | Business questions and grain |
| 2 | Transform source files | Query steps and reconciliation |
| 3 | Model and measures | Relationship diagram and KPI pivot |
| 4 | Diagnose performance | Trend charts and revenue bridge |
| 5 | Segment and retain customers | RFM, cohort and Pareto tables |
| 6 | Forecast and simulate | Backtest errors and scenario tests |
| 7 | Build Excel dashboard | Filter and chart tests |
| 8 | Build Power BI report | Refresh and interaction evidence |
| 9 | Audit | Completed desktop acceptance checklist |
| 10 | Communicate | Report and executive summary |

## Checkpoint figures
Revenue $55,755,479.59; cost $23,092,791.21; gross profit $32,662,688.38; margin 58.582%; 62,884 sales lines; 26,326 distinct orders; 197,757 units; 11,887 buying customers. These are offline controls, not evidence of native execution. Monetary totals should agree within one cent. Do not sum distinct counts or local currency amounts across groups.

## Detailed chapters


---

## Chapter 2: Data preparation

Source: Phase 2 replication guide (retained below). Paths are relative to that phase, not this package.

## Phase 2 replication guide

### 1. Preserve the source files
Keep all six original CSVs in a private raw folder. Source: Maven Analytics Global Electronics Retailer, https://mavenanalytics.io/data-playground/global-electronics-retailer. Do not publish customer names or birthdays. The processed customer table keeps only key, gender, country, continent and age at cutoff.

### 2. Reproduce the prepared CSVs
Run `python prepare_data.py /path/to/raw /path/to/output` using Python 3. No third-party dependencies. The script tries UTF-8 then Windows-1252, explicitly parses US month/day/year dates and removes dollar signs, commas and spaces from money fields. It uses decimal arithmetic before writing numbers. No rows are dropped. Inspect the printed audit; unmatched keys must be zero. The raw files are not in this package.

### 3. Load into Excel Power Query
Open a new workbook (or the supplied snapshot). Go to Data > Get Data > From Other Sources > Blank Query. In Power Query Editor, Manage Parameters > New Parameter, name `DataFolder`, type Text, current value the absolute path to data/processed (without trailing slash). For each of DimCustomer, DimProduct, DimStore, DimDate, ExchangeRates and FactSales, create a blank query, open Advanced Editor, paste the matching .m script, and rename the query to match the filename. Choose Close & Load To > Only Create Connection and Add this data to the Data Model, or load to a new worksheet. Do not use FactPreview as the full sales table. Use the model for the full 62,884 rows. The provided workbook is a snapshot, not an already connected query workbook.

### 4. Understand the transformation
The source sales grain is one order line, identified by OrderNumber plus LineItem. ProductKey joins price and cost, and OrderDate plus CurrencyCode joins the FX rate. EstimatedRevenueUSD = Quantity * UnitPriceUSD. EstimatedCOGSUSD = Quantity * UnitCostUSD. EstimatedGrossProfitUSD = revenue minus cost. Example first order line: use the supplied FactSales CSV and verify quantity times price. Exchange is assumed local currency per USD; EstimatedRevenueLocal = revenue USD * Exchange. Do not sum local amounts across currencies. USD metrics require no FX conversion. DeliveryDays = delivery date minus order date, only where delivery exists. StoreKey 0 means online. Store area is null for online. Date dimension covers 2016 through 2021 with observed-date flag; February 2021 is partial, and later dates are unobserved, not zero sales. Product category codes remain text to preserve leading zeros. Customer age is fixed at 20 February 2021, not age at purchase.

### 5. Optional raw fact transformation in M
Create a text parameter RawFolder pointing to the original CSV directory. Create RawSales from RawSales.m. Keep the prepared DimProduct and ExchangeRates queries. Paste FactSales_FromRaw.m into a new query; compare row count and totals with FactSales. This demonstrates merge, expand and custom columns; Python is the actual executed raw-to-processed pipeline. The M code has not been run in Excel or Power BI.

### 6. Model relationships
In Excel Power Pivot > Manage > Diagram View, or Power BI Model view, create one-to-many single-direction relationships from DimCustomer.CustomerKey, DimProduct.ProductKey, DimStore.StoreKey and DimDate.Date to the corresponding FactSales columns (OrderDate for the date relationship). ExchangeRates is a staging table, not an additional active relationship because rate is already merged at date/currency grain. Mark DimDate as date table in Power BI. Use customer country for customer market and store country for store location; do not confuse these. Verify relationship cardinalities and type dates correctly.

### 7. Reconcile before analysis
Sales lines 62,884; distinct orders 26,326; units 197,757; estimated revenue $55,755,479.59; COGS $23,092,791.21; gross profit $32,662,688.38; margin 58.5820%. Check these in Excel and Power BI. Gross margin is total gross profit divided by total revenue, not average line margins. Missing delivery 49,719; missing store area 1, expected. No empty state code strings; omitted state codes from published model. The workbook Control financial totals are formulas referencing monthly aggregate snapshot, not live data. Refresh imports and recreate totals in the actual model.

### 8. Limitations
List prices are not realised transaction prices; costs are standard unit costs. No discount, return or overhead information is supplied. No net profit claim. Currency direction is inferred from values and dictionary wording. Delivery analysis should use distinct orders rather than weight multi-line orders. Raw dates use US locale. The model and M scripts require native desktop verification. This phase is preparation, not a finished dashboard or PBIX.


---

## Chapter 3: Relational modelling and KPIs

Source: Phase 3 replication guide (retained below). Paths are relative to that phase, not this package.

## Phase 3 | Relational modelling and KPI development

### 1. Purpose and prerequisites
This phase uses the complete cleaned Phase 2 data. Keep the raw CSV files separately. Use Windows desktop Excel with Power Pivot enabled and Power BI Desktop. Excel for Mac/web does not provide the full Power Pivot authoring workflow. The supplied workbook is a validation reference, not an embedded Power Pivot model.

### 2. What was done
Read all five model tables using Python CSV parsing. Verified uniqueness of each dimension key, checked every fact foreign key against the corresponding dimension, verified the composite order-line key, and checked that each order maps to one customer. All ten checks returned zero exceptions. Grouped the full fact table by month, year, product category, store channel and customer country, joining dimension attributes by key. Calculated independent sums and distinct counts per group. Built KPI_Validation.xlsx using Excel formulas for margin, average order value, delivery duration and quality status. The build script is supplied. These summaries are static control inputs, not a refreshable pivot report.

### 3. Load into Excel
1. Extract the ZIP into a local folder. Copy the absolute path of its `data` folder (no trailing slash).
2. Open a new Excel workbook. Enable Power Pivot using File > Options > Add-ins > COM Add-ins > Go, then select Microsoft Power Pivot for Excel if available.
3. Data > Get Data > From Other Sources > Blank Query. In Power Query Editor, Home > Manage Parameters > New Parameter. Name it `DataFolder`, type Text, and paste your data folder path as Current Value.
4. Create a blank query for each of DimCustomer, DimProduct, DimStore, DimDate and FactSales. Open Advanced Editor, replace all contents with the corresponding `.m` file and rename the query exactly as the file stem. The scripts parse headers and enforce types; they read the prepared CSVs rather than repeating Phase 2 raw transformations.
5. For each query choose Close & Load To, Only Create Connection, and tick Add this data to the Data Model. Save as Retail_Model.xlsx. If a query fails, check the path and CSV types before proceeding.
6. Power Pivot > Manage > Diagram View. Create the relationships listed in Data_Model.md, dragging dimension keys onto fact keys. Confirm one-to-many and active relationships. Mark DimDate as the date table using its Date column. Hide technical keys from client tools where appropriate.
7. Power Pivot > Measures > New Measure. Add the measures in DAX_Measures.md one at a time. Select FactSales as the measure table and apply appropriate formats. Use the exact expressions and names; dependent measures must be created after their dependencies.
8. Insert a PivotTable from the Data Model. Place the base measures in Values and leave Rows empty initially. Compare against the Overall tab of KPI_Validation.xlsx. Add DimDate[YearMonth] to Rows and repeat against Monthly. Test Category, Channel and customer Country separately. Do not use fact keys as descriptive labels.

### 4. Load into Power BI
1. Open a blank Power BI Desktop report. Transform data > Manage Parameters > New Parameter; create the same DataFolder text parameter.
2. Create five blank queries and paste the same M scripts as above. Close & Apply. Disable Auto date/time for the current file if available.
3. In Model view remove any incorrect automatically inferred relationships, then create the four specified active relationships using one-to-many cardinality and single cross-filter direction from dimension to fact. Mark DimDate as date table. Sort MonthName by MonthNumber.
4. In FactSales, choose New measure and paste each DAX definition separately. Format them as in the measure library.
5. Add a table visual with the base measures and compare the grand total against Overall. Then add YearMonth, Category, Channel and customer Country to separate table visuals and compare to the corresponding workbook tabs. Save Retail_Model.pbix locally.
6. To test refresh, keep the files unchanged, refresh both models and check the same totals. If you relocate the project, edit DataFolder and refresh.

### 5. KPI logic and interpretation
Revenue = sum(quantity times USD list price); cost = sum(quantity times USD unit cost); gross profit = revenue minus cost. Margin = gross profit / revenue. AOV = revenue / distinct order count within current context. Active customers = distinct purchasing customers, not all registered customers. Delivery days per line = total nonblank delivery days / count of nonblank delivery lines; missing physical-store delivery dates remain excluded. The Excel formulas in K:M implement these ratios and return blank for zero denominator. Quality checks compare actual and expected counts. DAX DIVIDE likewise returns blank on zero denominator.

### 6. Validation targets
Overall estimated revenue $55,755,479.59; COGS $23,092,791.21; gross profit $32,662,688.38; margin 58.582%; 26,326 orders; 197,757 units; 62,884 lines; 11,887 active customers; 13,165 delivered lines; 59,626 summed delivery days; AOV $2,117.89; line-weighted delivery 4.53 days. Compare monetary totals to within $0.01 and integer counts exactly. Margin and AOV should agree before display rounding. Check that category revenue sums to overall revenue, but do not sum distinct order/customer counts across categories. Clear all slicers before checking overall. Filter to 2021 and verify partial-year coverage. Test an empty period, which should produce blank ratios.

### 7. Decisions and limitations
USD is the common reporting currency. All prices and costs are estimates; no realised transaction prices or operating costs exist. The calendar extends beyond the observed period; filter IsObservedDate = 1 for observed-date reporting, and compare equal periods for time intelligence. Customer country is not store country. The native models and DAX/M scripts have not been executed here; desktop validation remains outstanding. The control workbook has been generated and its formulas evaluated independently. No report dashboard is claimed in this phase.

### 8. Interview practice
Explain why a fact table has order-line grain, why dimensions require unique keys, why filters should flow from dimensions to fact, why DISTINCTCOUNT is non-additive, and why a weighted gross margin is more meaningful than averaging individual margins. Rebuild the model without copying the instructions verbatim, then reconcile the results.


---

## Chapter 4: Exploratory analysis

Source: Phase 4 replication guide (retained below). Paths are relative to that phase, not this package.

## Phase 4: replication guide
### 1. Prepare the model
Extract Phase 3. In Excel for Windows, select Data > Get Data > From Text/CSV for FactSales, DimCustomer, DimProduct, DimStore and DimDate. Set keys to whole numbers, dates to Date and financial amounts to decimal numbers. Select Close & Load To > Only Create Connection and Add this data to the Data Model. In Power Pivot Diagram View, create one-to-many relationships from each dimension key to the corresponding fact key, including Date to OrderDate. Mark DimDate as the date table. In Power BI Desktop, import the same CSVs and establish the same single-direction relationships. These native steps have not been executed here.

### 2. Build base measures
Create measures in Power Pivot or Power BI:
```dax
Revenue := SUM(FactSales[EstimatedRevenueUSD])
COGS := SUM(FactSales[EstimatedCOGSUSD])
Gross Profit := [Revenue] - [COGS]
Gross Margin := DIVIDE([Gross Profit], [Revenue])
Orders := DISTINCTCOUNT(FactSales[OrderNumber])
Units := SUM(FactSales[Quantity])
Buying Customers := DISTINCTCOUNT(FactSales[CustomerKey])
```
Check against Overview. Do not sum distinct order or customer counts across categories or periods: a customer can buy in multiple groups. Margin is a ratio of totals, not an average of individual margins. Use USD only; local currency values cannot be combined across currencies.

### 3. Explore time trends
Insert > PivotTable > From Data Model. Place DimDate[YearMonth] in Rows and the measures in Values. Repeat with Year. Sort chronologically. Insert a line chart of monthly revenue. Mark February 2021 partial. To reproduce Matched YTD, add a calendar calculated column `MatchedPeriod = MONTH(DimDate[Date])*100+DAY(DimDate[Date]) <= 220`, then filter TRUE and group by year. This keeps 1 January to 20 February inclusive, rather than comparing a partial year with full years. No data after the cutoff is assumed to be zero.

### 4. Explore categories, markets and channels
Create separate pivots with DimProduct[Category], DimCustomer[Country] and DimStore[Channel] in Rows. Sort revenue descending where appropriate. Use measures from step 2. To calculate revenue share in a copied summary table, divide each row's revenue by SUM of all group revenues. The workbook uses formulas in columns G:I for gross profit, margin and share. Customer country is not necessarily store country. Insert bar charts to compare categories.

### 5. Explore product concentration
Build a pivot with ProductKey and ProductName, sort by Gross Profit descending. Use all sold products for the denominator. Count sold products, round 20% up to a whole number, sum gross profit for those highest ranked products, divide by total gross profit. The workbook displays only the top 100 for readability; its share column uses those 100 as denominator. The Python script calculates the concentration across all sold products. Do not infer poor inventory performance from unsold items because stock data is absent.

### 6. Explore repeat buying
In a customer pivot, place CustomerKey in Rows and Orders in Values. Copy values to a working table or use Power Query Group By after deduplicating CustomerKey and OrderNumber pairs. Count customers at each order frequency. Repeat customers have at least two observed orders. Divide repeat customers by all buying customers, not all registered customers. This is an observed-period ratio, not a cohort retention metric; acquisition timing and differing observation windows matter.

### 7. Explore fulfilment
In Power Query filter to online sales (join DimStore on StoreKey), remove null DeliveryDays, then Group By OrderNumber using Max of DeliveryDays and Min of OrderDate. Add Year from OrderDate. Group by Year to calculate order count, mean, median and maximum duration. Add a flag for days > 7 and sum it by year. Divide by online order count. The threshold is illustrative, not a contracted SLA. Use maximum duration because the order is not fully delivered until its last line. Do not weight by line count.

### 8. Diagnose the 2020 revenue decline
Use 2019 and 2020 annual totals. Let R0 and R1 be revenue, Q0 and Q1 units, P0=R0/Q0 and P1=R1/Q1. Calculate volume effect `(Q1-Q0)*P0` and average price/mix effect `Q1*(P1-P0)`. Verify their sum equals R1-R0. This is an arithmetic bridge; it does not establish causation or isolate transaction price changes. The order of decomposition allocates interaction to the second component.

### 9. Validate
Reconcile all full group revenue and cost totals to Overview, allowing cents for rounding. Compare distinct order count with 26,326. Validate that the bridge difference is zero within one cent. Verify formulas in Overview and grouped summaries. Review Findings.md and reproduce the results using pivots, then save your own workbook. The supplied workbook uses Python-computed aggregates and Excel formulas for ratios, not live pivots. Native DAX and Power Query steps remain untested in this environment.

### 10. Reproduce the supplied snapshot programmatically
Install Python and artifact_tool in an environment where it is available. Run `python build_eda.py /path/to/phase3/data`. The script reads the four relevant CSVs, enriches fact rows using dimension key lookups, groups rows, calculates distinct counts, checks totals and exports the workbook and metrics JSON. The guide above is the Excel-native alternative; Python is not required for that route.


---

## Chapter 5: Advanced analytics

Source: Phase 5 replication guide (retained below). Paths are relative to that phase, not this package.

## Phase 5 replication guide

### 1. Prepare the model
In Excel desktop, use Data > Get Data > From Text/CSV to import Phase 2 FactSales, DimProduct, DimStore and DimCustomer. Set keys and quantity to whole numbers, order date to Date, and financial columns to decimal numbers. Load to the Data Model. In Power Pivot Diagram View relate each dimension key (one) to the matching fact key (many). Repeat in Power BI using Get Data and Model View. Keep filter direction from dimensions to fact. Use the Phase 3 calendar relationship. All calculations below use the same fixed historical observation window ending 20 February 2021.

### 2. Customer RFM segmentation
1. Reference FactSales in Power Query. Group by CustomerKey with All Rows named Transactions. Add columns `List.Max([Transactions][OrderDate])`, `List.Count(List.Distinct([Transactions][OrderNumber]))`, `List.Sum([Transactions][EstimatedRevenueUSD])` and `List.Sum([Transactions][EstimatedGrossProfitUSD])`. Name them LastOrder, DistinctOrders, RevenueUSD and ProfitUSD. Remove Transactions.
2. Add RecencyDays: `Duration.Days(#date(2021,2,20)-[LastOrder])`. Do not use today's date, as the dataset is historical. Exclude customers with no observed purchases.
3. Load the result to an Excel table named RFM. On a separate sheet create percentile thresholds using `=PERCENTILE.INC(RFM[RecencyDays],0.2)` and repeat for 0.4, 0.6, 0.8. Repeat for RevenueUSD. Name the four-cell recency range RThresholds and the monetary range MThresholds. Expected recency thresholds: 343, 432, 605, 876 days. Monetary: 849.114, 2160.982, 4076.378, 7495.834 USD.
4. Add scores: `=5-COUNTIF(RThresholds,"<"&[@RecencyDays])`, `=MIN([@DistinctOrders],5)`, `=1+COUNTIF(MThresholds,"<"&[@RevenueUSD])`. Name these RScore, FScore, MScore. Higher scores mean more recent, frequent or valuable. Frequency uses capped counts rather than quantiles because purchases are discrete and tied.
5. Add Segment: `=IFS(AND([@RScore]>=4,[@FScore]>=3,[@MScore]>=4),"Champions",AND([@RScore]<=2,[@MScore]>=4),"At risk high value",AND([@RScore]>=4,[@FScore]=1),"Recent single order",[@FScore]>=2,"Repeat customers",TRUE,"Other single order")`. Rules are applied in order, ensuring mutually exclusive segments. They are analyst-defined, not a trained churn model.
6. Insert PivotTable from RFM. Rows: Segment; Values: count of CustomerKey, sum of RevenueUSD, ProfitUSD, DistinctOrders. Add revenue/customer and gross margin as ratios of totals. Insert bar chart. Verify 11,887 customers and 7,272 with at least two distinct orders (61.18%). The segment called Repeat customers is only one mutually exclusive group; it is not the total repeat customer count.
7. In Power BI import CustomerRFM.csv, set CustomerKey to whole number, and merge Segment into DimCustomer on CustomerKey (left join); use segment as slicer. Unmatched customers have no observed order. This classification is a fixed snapshot, not dynamically recalculated by a date filter.

### 3. Monthly cohort retention
1. Reference FactSales, keep CustomerKey and OrderDate. Add OrderMonth with `Date.StartOfMonth([OrderDate])`; remove duplicates on CustomerKey and OrderMonth.
2. Reference that query and group by CustomerKey, minimum OrderMonth as FirstMonth. Merge FirstMonth into the activity query by CustomerKey. Add MonthIndex: `12*(Date.Year([OrderMonth])-Date.Year([FirstMonth]))+Date.Month([OrderMonth])-Date.Month([FirstMonth])`.
3. Group activity by FirstMonth and MonthIndex, count rows as ActiveCustomers. Separately group first-month table by FirstMonth, count rows as CohortSize. Merge sizes. Retention = ActiveCustomers / CohortSize. Build a grid of every FirstMonth and indices 0 to 12; left join the activity counts. Set missing observed months to zero, but leave months >= February 2021 blank because February is incomplete and later months unobserved. M0 is 100% for complete cohorts.
4. Pivot MonthIndex into columns, FirstMonth into rows; apply colour-scale conditional formatting. Import supplied CohortRetention.csv into Power BI and unpivot M0:M12; use Matrix with cohort rows and month-index columns. Format as percent, retaining blanks. Retention is monthly purchase activity, not subscription survival; first observed purchase is not necessarily first lifetime purchase. Later cohorts have shorter follow-up.

### 4. Product Pareto
1. Create a PivotTable from the fact and product dimensions. Rows: ProductKey and ProductName; values: sum estimated revenue and COGS. Calculate profit as revenue minus COGS. Sort descending by gross profit, then ascending product key for ties. Include all sold products, not unsold catalogue entries.
2. Copy the sorted result into a table. Calculate cumulative share with `=SUM($F$4:F4)/SUM($F$4:$F$2495)` and fill down (adjust final row if your table changes). Workbook uses an equivalent running sum of shares with fixed baseline profit in Overview B12; refresh baseline and re-sort if source changes. Count rows through the first share >=80%. Expected 670 of 2,492 sold products (26.89%). Insert line chart of cumulative share against rank, with 80% reference line.
3. Power BI: build a table by product with gross profit measure, sort descending. For fixed baseline ranking import the workbook Product Pareto sheet after promoting row 3 as headers, or rebuild the ordered table in Power Query with a rank index. A static rank should not be represented as dynamic under slicers.

### 5. Store productivity
1. Filter FactSales to calendar 2019. Merge DimStore on StoreKey. Keep physical stores with positive floor area, opening date on or before 1 January 2019, and observed sales in 2019. This produces 53 stores. No closures information is available, so opening date does not prove continuous operation.
2. Group by StoreKey, country, state and floor area. Sum revenue and COGS, count distinct OrderNumber. Revenue per sqm = revenue / floor area; profit per sqm = (revenue minus COGS) / floor area. In the workbook these are `=E4/D4` and `=(E4-F4)/D4` filled down. Never sum floor area over order lines. Compare stores within similar markets; rent and staffing costs are unknown.
3. Power BI: make a store table with StoreKey, area and `[Estimated Revenue]`, `[Estimated Gross Profit]` measures; apply the same filters. Example measure `Revenue per sqm = DIVIDE([Estimated Revenue], SELECTEDVALUE(DimStore[SquareMeters]))`. Use only on individual store rows; total is intentionally blank for multiple different areas (use explicit store scope for aggregate ratios).

### 6. Category profitability
Create a PivotTable with Category on rows and sum revenue, COGS and quantity in Values. Profit = revenue minus cost; gross margin = profit / revenue; profit per unit = profit / quantity. Do not average row margins. In Power BI use `DIVIDE([Estimated Gross Profit],[Estimated Revenue])` and `DIVIDE([Estimated Gross Profit],SUM(FactSales[Quantity]))`, adapting names to Phase 3 measures.

### 7. Validate and reproduce
The workbook contains formulas for derived summary ratios, category margins, store productivity and Pareto shares; the remaining aggregations are Python-generated snapshots. Full RFM is in CSV; workbook previews 100 customers. Import the CSV into Excel if needed. Run `python build_advanced.py` with artifact_tool installed and Phase 2 extracted into sibling folder `phase2/data/processed` (or adjust DATA in script). Four reconciliation tests compare source financial totals and distinct customer counts with aggregates. Expected revenue $55,755,479.59 and gross profit $32,662,688.38. Desktop Excel and Power BI instructions are not native-tested. The dataset is fictional, and prices/costs are estimates; no discount or net-profit claims are supported.


---

## Chapter 6: Forecasting and scenarios

Source: Phase 6 replication guide (retained below). Paths are relative to that phase, not this package.

## Phase 6 replication guide
### 1. Prepare monthly history
In Excel choose Data > Get Data > From File > From Text/CSV and select Phase 2 FactSales.csv. In Power Query set OrderDate to Date, Quantity to whole number and estimated revenue/COGS to decimal number. Add a month-start column using Date.StartOfMonth([OrderDate]). Filter dates before 1 February 2021 because February ends on the 20th in the source. Group by month-start, summing EstimatedRevenueUSD, EstimatedCOGSUSD and Quantity. Sort ascending; load to Monthly. Confirm 61 complete months, January 2016 through January 2021. Format month labels yyyy-mm. Do not filter out genuine low-sales months. The supplied workbook uses a static snapshot of this aggregation.
### 2. Backtest
Compare three simple models on January 2020 through January 2021. Each prediction uses only months before the target. In Backtest row 4, actual is =Monthly!B52; naive =Monthly!B51; seasonal naive =Monthly!B40; trailing mean =AVERAGE(Monthly!B49:B51). Fill down to row 16. Absolute error for naive is =ABS(B4-C4), with analogous formulas for other methods. WAPE =SUM(F4:F16)/SUM(B4:B16). Lower is better. WAPE weights absolute errors by total observed revenue; it is not a probability or prediction interval. Choose the lowest WAPE: naive 45.00%, trailing mean 51.03%, seasonal naive 113.85%. These scores reflect major changes in trading during the evaluation period; causes cannot be established from the dataset. Model selection and error reporting use the same evaluation window, so scores may be optimistic. No independent holdout remains. A rolling one-month test does not validate six-month accuracy.
### 3. Forecast
In Forecast, enter February to July 2021 as month labels. For each month use =Monthly!B64, the January 2021 revenue. The fixed-origin naive model holds the last observation constant; no later actuals are used. Total =SUM(B4:B9). Insert a line chart over A3:B9. This is a baseline forecast, not an assertion of growth. Given high backtest error, do not rely on it for inventory or budget commitments without fresh data and validation. No calibrated prediction intervals are supplied.
### 4. Financial scenarios
Use 2019 as a complete historical baseline, matching Phase 5. In Scenario sum Monthly B40:B51, C40:C51 and D40:D51. Calculate gross profit =B4-B5, gross margin =B6/B4, price per unit =B4/B8 and cost per unit =B5/B8. In B14:B16 enter illustrative changes of 3%, -2%, 4%. Blue text denotes editable assumptions. Calculate scenario units =B8*(1+$B$15), price =B9*(1+$B$14), cost =B10*(1+$B$16). Revenue =C8*C9, COGS =C8*C10, gross profit =C4-C5. Change =C4-B4 for revenue, and analogous differences for other metrics. Margin change is a percentage-point difference. Break-even volume change =IF(C9>C10,B6/(B8*(C9-C10))-1,"Not feasible"), which preserves baseline gross profit. Use inputs greater than -100%; fractional units are planning approximations. Reset all three inputs to zero and verify baseline equals scenario. Price and volume are independent; no demand elasticity, product mix change, operating costs or inflation modelled.
### 5. Sensitivity matrix
Enter price changes -10%, -5%, 0%, 5%, 10% in B4:F4 and volume changes -20%, -10%, 0%, 10%, 20% in A5:A9. In B5 enter =Scenario!$B$8*(1+$A5)*(Scenario!$B$9*(1+B$4)-Scenario!$C$10). Fill right and down. Apply a three-colour conditional formatting scale. Unit cost is held at the scenario input. At zero price and volume changes and zero unit cost change, central cell D7 must equal baseline gross profit.
### 6. Power BI integration
Import MonthlyHistory.csv as a separate monthly-grain table. Convert Month to a date by appending -01 before date conversion. Do not append it to FactSales or sum both sources together. Build a line chart using Month and EstimatedRevenueUSD. For the final forecast report import a saved copy of the Forecast worksheet or recreate the naive baseline using January 2021 revenue. For scenarios, create three numeric range parameters (price, volume, cost, each -20% to +20%, step 1%) in Power BI Desktop. Use their generated selected-value measures in the following DAX pattern (adapt names to generated measures):
```
Scenario Revenue = [Baseline Revenue] * (1 + [Price Change Value]) * (1 + [Volume Change Value])
Scenario COGS = [Baseline COGS] * (1 + [Cost Change Value]) * (1 + [Volume Change Value])
Scenario GP = [Scenario Revenue] - [Scenario COGS]
```
Define baseline measures by filtering FactSales to 2019 using DimDate, removing date filters first. Match the Excel 2019 controls. Native Power BI and Excel desktop setup have not been tested here.
### 7. Reproducibility
Run `python build_forecast.py /path/to/FactSales.csv` with artifact_tool installed. The script aggregates data, independently calculates candidate scores and generates the formula-driven workbook. Compare metrics.json to workbook results. No actual transaction prices exist; all financial amounts are estimates in USD. Publish the limitations alongside the results.


---

## Chapter 7: Excel dashboard

Source: Phase 7 replication guide (retained below). Paths are relative to that phase, not this package.

## Phase 7: Build and reproduce the Excel dashboard

### 1. Objective and inputs
Create an executive reporting workbook that connects the earlier financial, customer and forecast analyses. The source is the Phase 3 FactSales and customer, product and store dimensions, Phase 5 CustomerRFM and CohortRetention, and Phase 6 MonthlyHistory. All inputs used are included in `data/`. The generated DashboardCube is not a new transaction table.

### 2. What was done
The Python build script reads all 62,884 sales lines and joins each line to the dimensions through ProductKey, StoreKey and CustomerKey. It aggregates financial amounts in integer cents to avoid floating-point accumulation error. For each observed year, it builds selections for All, Online and Physical. Within each selection it builds KPI totals, month totals, product category totals and customer country totals. Distinct orders and customers are calculated from sets at each grain, rather than summing distinct counts across groups. Missing combinations are explicitly zero in the cube. The source is not modified. All controls reconcile to Phase 3.

### 3. Recreate the cube in Excel using Power Query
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

### 4. Build the executive page
1. Create Executive. Put Year in A4, 2019 in B4, Channel in E4 and All in F4. Data > Data Validation > List, set B4 source to `2016,2017,2018,2019,2020,2021`; F4 source to `All,Online,Physical`.
2. Place the eight cards as in the supplied workbook. In A7 enter:
   `=SUMIFS(DashboardCube!$E$2:$E$523,DashboardCube!$A$2:$A$523,$B$4,DashboardCube!$B$2:$B$523,$F$4,DashboardCube!$C$2:$C$523,"KPI",DashboardCube!$D$2:$D$523,"Total")`
   For profit E7 use column G; orders M7 column I; units A11 column H; customers E11 column J; COGS M11 column F. Margin I7 is `=IFERROR(E7/A7,0)` and average order value I11 is `=IFERROR(A7/M7,0)`. Use USD, percentage and whole number formats appropriately. A zero denominator is displayed as zero for dashboard convenience, not a meaningful measured ratio.
3. Below the dashboard (rows 48 onward), create month, category and market helper tables. Copy the SUMIFS pattern, replacing KPI with Month, Category or Market, and Total with the corresponding member cell. For month 3 onward when 2021 is selected return NA() so that a chart does not present unobserved months as zero. February 2021 is a partial observation.
4. Insert a line chart for monthly revenue/profit and bar charts for category revenue, category profit and market revenue. Set chart titles, USD axes and legible labels. Use the helper ranges as the chart data, so dropdown selections recalculate the visuals. Set automatic calculation in Formulas > Calculation Options.
5. Apply navy headings, teal card labels and pale teal KPI fills. Use yellow fill for editable cells. Do not mistake this layout for native slicers.

### 5. Customer page
Import CustomerRFM.csv, then group Segment by customer count, sum RevenueUSD and sum ProfitUSD. Each customer appears once. Display a bar chart for customer counts. Import CohortRetention.csv, preserving blank unobserved cells, and format M0 through M12 as percentages. Apply a colour scale to M1:M12. The segment and cohort figures are fixed across the Executive selection and refer to the Phase 5 cutoff of 20 February 2021. They must be recalculated, not merely filtered, to establish new as-of dates. Refer to Phase 5 for RFM scoring and cohort definitions.

### 6. Scenario page
Link baseline revenue to Executive!A7 and baseline COGS to Executive!M11. Set B5:B7 to zero and format as percentages. Baseline profit B12 = B10-B11. Projected revenue B13 = B10*(1+B5)*(1+B6). Projected COGS B14 = B11*(1+B7)*(1+B6). Projected profit B15 = B13-B14. Margin B16 = IFERROR(B15/B13,0). Profit change B17 = IFERROR(B15/B12-1,0). Insert a two-value chart of baseline and projected gross profit. Inputs are independent assumptions; avoid changes at or below -100%. Negative volume/price/cost is not a meaningful simulation. Test 0% inputs, then price +5%, volume unchanged, cost unchanged. Projected profit should rise by 5% of baseline revenue. This is a sensitivity tool, not a causal estimate of price elasticity.

### 7. Forecast page
Import MonthlyHistory.csv. Plot 61 complete months from January 2016 to January 2021. Append February through July 2021. Naive predictions equal the January 2021 observed revenue (absolute reference to the final historical cell). Keep unobserved actuals blank, including February: actual February source data is partial and deliberately excluded from the training series. Phase 6 selected the naive method using historical WAPE of 45.0%; do not treat this as a reliable current forecast. See Phase 6 for competing models and validation.

### 8. Validation and interpretation
The six additive checks compare All-channel KPI totals across years to the full transaction data: revenue $55,755,479.59; cost $23,092,791.21; gross profit $32,662,688.38; units 197,757; orders 26,326; sales lines 62,884. Distinct customer count across all years is 11,887, but cannot be summed across years. Each order belongs to one year, which makes yearly order counts additive in this dataset. Default 2019 All: revenue $18,264,382.48; COGS $7,566,643.58; profit $10,697,738.90; 9,083 orders; 68,440 units; 6,497 active customers. Test B4 and F4 selections against the cube, including 2021. Test the three scenario inputs and verify the chart updates. Native Excel testing is still required. The exported workbook was generated using artifact_tool and its calculated default values were inspected; it does not contain native PivotTables, live Power Query or embedded Power Pivot relationships.

### 9. Power BI handoff
Use Phase 3 FactSales and the original dimensions, not the dashboard cube, for a relational Power BI model. Set the date dimension relationship to OrderDate; use one-to-many, single direction dimension-to-fact relationships. Use SUM for revenue, COGS, units; DISTINCTCOUNT for orders and customers; DIVIDE for margins and order value. Add year and channel slicers. Reconcile to Excel's exact default selection before adding further pages. Use RFM and cohort snapshots as separate tables with explicit cutoff context. A future Power BI implementation will supply the full report design and measures. No PBIX file is included in this phase.

### 10. Rebuild the exact supplied workbook
Use Python 3 with artifact_tool installed. Run `python build_dashboard.py` from the extracted folder. The script reads the included CSVs, rebuilds the cube and workbook, and attempts a preview render. The native Excel reproduction described above is an alternative and is not claimed to be the execution method. Preserve the previous source datasets and check redistribution terms before GitHub publication. Financial amounts are estimated from list prices and unit costs, not realised revenue or net profit.


---

## Chapter 8: Power BI and integration

Source: Phase 8 replication guide (retained below). Paths are relative to that phase, not this package.

## Phase 8 | Step-by-step Power BI replication guide

### 1. Objectives and prerequisites
Create a management report that complements the Phase 7 Excel dashboard. Use Windows Power BI Desktop, the extracted folder, and optionally Python 3 for configuring paths. No cloud subscription is required for local authoring. The report is supplied as editable PBIP/PBIR JSON and a TMSL model, generated programmatically; it has not been opened or executed in Desktop. The manual route below is the fallback and learning exercise.

### 2. Data preparation and why
The five Phase 3 tables are copied without changing their values. CustomerRFM is the fixed Phase 5 customer snapshot. CohortLong is the Phase 5 wide cohort table unpivoted into Cohort, MonthOffset, CohortSize, RetainedCustomers. Blank (unobservable) months are excluded; retained counts are recovered by rounding cohort size multiplied by retention rate. MonthlyHistory is retained as a separate historical reference. The three scenario tables contain rates from -20% to +20% at 5 percentage point intervals, allowing independent selections. The original data is not edited. Customer names and birth dates are absent.

### 3. Open the draft project
Extract the ZIP. Open a terminal in the folder and run `py configure_path.py`. This sets the DataFolder parameter to the local data folder. Without Python, edit model.bim in a text editor: find the expression named DataFolder and replace C:\\REPLACE_ME\\data with the actual absolute path, using escaped backslashes in JSON. Save, then open `power-bi/Retail.pbip`. In Power BI Desktop select Home > Refresh. If required, enable the Power BI project and enhanced report format options under File > Options and settings > Options > Preview features, then restart. Accept local file permissions if prompted. Use View > Themes > Browse for themes to import Retail_Theme.json. Check all pages, visuals, filters and data types. Save a local PBIX via Save as if desired. The draft is based on published Microsoft file format examples but has not been validated against Desktop or the full JSON schemas.

### 4. Manual reconstruction from scratch (if the draft cannot open)
1. Open a blank Power BI Desktop report. Go to File > Options and settings > Options > Current File > Data Load. Disable Auto date/time and automatic relationship detection to avoid hidden calendars and unintended relationships.
2. Home > Transform data > Manage Parameters > New Parameter. Name it DataFolder, type Text, value the full absolute path to the supplied data folder, without trailing slash. In Power Query, Home > New Source > Blank Query. Name the query FactSales; open Advanced Editor; replace the code with the supplied `power_query/FactSales.m`. Repeat for DimCustomer, DimProduct, DimStore, DimDate, CustomerRFM, CohortLong, MonthlyHistory, PriceChange, VolumeChange and CostChange. Confirm types; keys are whole numbers, currency codes and category codes are text, dates are date, financial values decimal number. Apply changes. Verify 62,884 FactSales lines.
3. In Model view create the four relationships below. Choose many-to-one (*:1), active, single-direction filtering from dimension to fact. Do not connect the snapshots or the scenario inputs. Avoid a relationship on DeliveryDate unless deliberately creating a separate inactive date relationship and corresponding USERELATIONSHIP measure.

| Many side | One side |
|---|---|
| FactSales[CustomerKey] | DimCustomer[CustomerKey] |
| FactSales[ProductKey] | DimProduct[ProductKey] |
| FactSales[StoreKey] | DimStore[StoreKey] |
| FactSales[OrderDate] | DimDate[Date] |

4. Select DimDate, Table tools > Mark as date table, select Date. Sort MonthName by MonthNumber, YearMonth ascending. The date table includes the full final calendar year; use observed-date flags or explicit matching date ranges for comparisons. Never present 2021 as a full year. Hide surrogate keys from report view if appropriate.
5. Create each measure in `DAX_Measures.md`, separately in its designated table: select table > New measure > paste formula. Format USD values as dollars, rates/margins as percentages, counts as whole numbers, delivery duration and units per order as decimal. The report uses explicit measures, not implicit sums or averages. DIVIDE returns blank where denominator is zero. Distinct counts must be evaluated in context, not summed across months. Repeat Customer Rate describes repeat purchasing within the selected period, not lifetime status.
6. Apply Retail_Theme.json. Create five report pages with 1280 × 720 canvas. Use `Visual_Build_Spec.csv`: each row gives a visual title, visual type, field roles and coordinates. For card and slicer use Values/Field; for charts map Category to categorical axis and Y to numeric values (horizontal bar charts reverse the axes). Use Format > General > Properties to set position and size; turn on title and enter the specified text. Use white visual backgrounds and consistent spacing. For bar charts sort descending by measure, month charts ascending by YearMonth and cohort charts ascending by MonthOffset. Configure year and channel slicers for appropriate pages. Do not sync slicers to the independent customer snapshot page.
7. In Scenario, select a single value for each of Price change, Volume change and Cost change (set Selection controls > Single select). Select 2019 and 0% for all inputs to reproduce the Phase 6 baseline; use any year for other scenarios. SELECTEDVALUE defaults to zero for no/multiple selections. Price/volume/cost changes are independent assumptions, not a demand elasticity forecast. The baseline is the current filter context, unlike the fixed 2019 Excel simulator. Test +10% price, -5% volume and +5% cost. Expected revenue = baseline revenue × 1.10 × 0.95; cost = baseline cost × 1.05 × 0.95; profit = revenue minus cost. Do not sum percentages.
8. For cohort retention, the measure divides summed retained counts by summed eligible cohort sizes within each month offset. This weights by cohort size, excludes unobservable months and is not a simple average of percentages. On Customer intelligence the segment counts and revenue are all-history snapshots; do not imply that the year slicer changes those labels. For an optional cohort matrix, put Cohort on rows, MonthOffset on columns and Cohort Retention on values; disable misleading totals and use conditional background colour.
9. Optional drill-through: create a Product detail page, add DimProduct[ProductName] to the drill-through filter well, add revenue, gross profit and orders cards plus monthly revenue line chart. Add a back button. Test right-click drill-through from a product table containing the same ProductName field. This is a manual enhancement, not included in the draft.

### 5. Excel integration
The existing Phase 7 workbook was generated from the same fact/dimension snapshots. It is not a live Power BI source. To create a refreshable common-data workflow in Excel for Windows: Data > Get Data > From Other Sources > Blank Query, create the DataFolder text parameter and import the five core tables using the same M scripts. Close & Load To > Only Create Connection and Add this data to the Data Model. In Power Pivot > Manage > Diagram View create the same four relationships. Create shared measures from the library (Excel version compatibility may affect SELECTEDVALUE and time functions). Insert a PivotTable from the Data Model; add DimDate[Year] and the estimated revenue, COGS, profit and margin measures. Compare against the Power BI report under matching filters. For a direct Excel-to-Power BI connection, load each processed table as an Excel named table in a new staging workbook and save it. Power BI Get data > Excel workbook > select those tables, then recreate the types and relationships. This is optional; do not mix CSV and Excel copies of the same facts. Refresh both applications from the same snapshot after any source change. Phase 7 pre-aggregated charts do not automatically update: regenerate the Phase 7 workbook from updated inputs or rebuild it with native PivotTables. If authorised to publish a semantic model to Power BI Service, Excel's Analyze in Excel is a further optional route, subject to account permissions and licence. Neither live integration route was executed here.

### 6. Validation and acceptance tests
Use Validation.json as independently computed controls, not as a claim that DAX ran. With all filters clear, expected estimated revenue $55,755,479.59, COGS $23,092,791.21, gross profit $32,662,688.38, margin 58.58%, 26,326 orders, 197,757 units, 11,887 active customers. Test revenue by year and channel against Phase 3/7 with identical filters. Test each dimension key is unique and all fact keys match; these structural checks passed in Python. Test empty filters return sensible blanks, 2021 partial period is labelled, and all slicers/chart interactions work. For online delivery the line-weighted mean is 59,626 / 13,165 days. Physical delivery should be blank. Scenario at zero should equal baseline. Test cohort month zero = 100%. RFM customer count = 11,887. Confirm report opens after saving and reopening. Capture actual Desktop screenshots only after these tests pass.

### 7. Publishing and interview preparation
Use PBIP text files for GitHub version control, excluding cache and local settings. Remove machine-specific paths from published project definitions. Check Maven dataset redistribution terms before including processed data publicly; otherwise supply acquisition and preparation instructions. Never describe draft screenshots or static previews as executed Power BI output. Explain why single-direction relationships prevent ambiguity, why ratios of sums are preferable to averages of ratios, and why shared sources and reconciliation matter. Forecast remains in Phase 6: historical six-month projection, 45% WAPE, not a present-day forecast. Revenue is estimated from list prices, gross profit excludes overhead, and no causal pricing inference is made.

### References for project format
- Microsoft Learn, Power BI Desktop projects: https://learn.microsoft.com/en-gb/power-bi/developer/projects/projects-overview
- Microsoft Learn, Report folder: https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report
- Microsoft Learn, Semantic model folder: https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset
- Microsoft Learn, Report definition examples: https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/report-definition


---

## Chapter 9: Quality assurance

Source: Phase 9 replication guide (retained below). Paths are relative to that phase, not this package.

## Phase 9 replication guide

### 1. Reproduce the offline audit
Place the six original CSVs and Retail_Phase_2.zip through Retail_Phase_8.zip in one directory. Extract this Phase 9 package separately. With Python 3 installed, run `python audit.py "C:/path/to/project"` from the extracted folder. No third-party Python packages are needed. The script rewrites QA_Results.csv and Validation.json. PASS means actual equals expected; INFO is diagnostic; PENDING requires manual evidence.

### 2. Reconcile raw data in Excel
In a new workbook choose Data > Get Data > From Text/CSV for Sales, Products and Exchange_Rates. Set date columns using the US locale (month/day/year). Set quantities and keys to whole numbers and product prices/costs to fixed decimal numbers after removing currency symbols and commas. Merge Sales with Products on ProductKey using a left outer join, expand prices and costs; check row count is unchanged. Merge rates on order date and currency code. Add custom columns `=[Quantity]*[Unit Price USD]`, `=[Quantity]*[Unit Cost USD]`, and revenue minus cost. Convert to USD totals using the control definitions (no exchange conversion is needed for USD list prices). Local estimated revenue is USD revenue multiplied by exchange rate. Use Group By or PivotTables to obtain sums and compare to QA_Report.md. For orders and customers use distinct counts, not row counts. Test null foreign keys with left anti joins. Use a unique order number and line item pair to test duplicates.

### 3. Verify advanced analytics
Group by customer, sum revenue and profit, count distinct orders and find latest order date. Compare with Phase 5 CustomerRFM.csv. Recency is the difference from 20 February 2021. For cohorts group customers by first order month; calculate distinct returning customers in each month divided by original cohort size. Exclude February 2021 and later from observed retention. For forecasts group by month, exclude incomplete February 2021, and calculate absolute error for each rolling one-step prediction over Jan 2020 to Jan 2021. WAPE = SUM(absolute errors)/SUM(actual revenue). Compare to Validation.json. Do not interpret one-step backtesting as six-month forecast validation.

### 4. Validate the Excel dashboards
Extract Phase 7, open the workbook in desktop Excel, enable automatic calculation, and force full recalculation (Ctrl+Alt+F9 on Windows). Test all 18 year/channel combinations against DashboardCube.csv rows with Breakdown=KPI; validate category, market and month charts against corresponding rows. Distinct counts are not additive across periods. Verify 2021 months after February are not presented as observed zero sales. In Scenario set all changes to zero; projected profit must equal baseline. Set price +10%, volume and cost zero; projected revenue must be baseline × 1.10, cost unchanged. Test negative changes and invalid inputs; record any errors. Open Phase 3 and inspect the missing cached formula after recalculation. Review all six workbooks for visual and formula errors.

### 5. Validate Power BI
Follow Phase 8 configuration instructions and open the PBIP in Power BI Desktop. If opening fails, use its manual reconstruction guide. Refresh data, confirm fact rows, relationships and measures, compare unfiltered cards to QA_Report.md. Test 2019 (revenue 18,264,382.48; COGS 7,566,643.58; 68,440 units), then channel filters and visual interactions against Phase 7 cube. Inspect customer/cohort pages for intended snapshot filter behaviour. Verify scenario controls with zero and +10% price changes. Validate comparable dates for YoY, including incomplete February 2021. Test refresh after updating a controlled copy of a source file, restore original data, and confirm both tools agree. Save evidence and record outcomes in Desktop_Acceptance.csv. No native application tests were run in this phase.

### 6. Publication gate
Verify source dataset terms for redistribution, keep personally identifying source fields out of public outputs, document permissions and complete all pending tests before claiming a fully working portfolio. Record defects and retest after changes.


---

## Chapter 10: Business reporting

Source: Phase 10 replication guide (retained below). Paths are relative to that phase, not this package.

## Phase 10 | Reporting replication guide

### 1. Assemble the evidence
Extract Phases 4, 5, 6 and 9 into separate folders. Open each metrics.json (Phase 9 uses Validation.json) alongside the associated Findings.md and QA_Report.md. Check the source data preparation and KPI definitions in Phases 2 and 3. Do not copy customer names or birth dates into the report.

### 2. Reconcile the executive figures
In Excel, load FactSales.csv from Phase 2 as a table. Sum EstimatedRevenueUSD and EstimatedCOGSUSD, subtract cost from revenue, then divide profit by revenue. Use distinct counts of OrderNumber and CustomerKey in Power Pivot, or UNIQUE and ROWS on the respective table columns in current Excel. Sum Quantity. Compare with Phase 9: revenue $55,755,479.59; cost $23,092,791.21; profit $32,662,688.38; orders 26,326; buyers 11,887; units 197,757. Format USD amounts to two decimal places and margin to two percentage decimals. Round only display values.

### 3. Build the evidence charts
In Excel insert a PivotTable with calendar year on rows and estimated revenue on values. Filter to 2016 through 2020; insert a column chart and set axis units to millions. For the category chart, use category on rows and estimated revenue and COGS on values; calculate gross profit as their difference, sort by revenue and retain the five highest-revenue categories. Insert a horizontal bar chart of gross profit. In Power BI use equivalent measures and DimDate/DimProduct fields. The supplied charts were generated with Matplotlib from the Phase 4 metrics, not screenshots from Excel or Power BI.

### 4. Interpret the financial change
Compare complete 2019 and 2020 years: percentage change = (current revenue / prior revenue)-1. Build a two-component revenue bridge: volume effect = (current units - baseline units) * baseline average revenue per unit; price/mix effect = current units * (current average revenue per unit - baseline average revenue per unit). Sum both effects with baseline revenue to obtain current revenue. Compare January 1 to February 20 for both 2020 and 2021 using the same date boundaries. Explain that the bridge does not identify causal drivers or isolate pricing.

### 5. Integrate customer and operational evidence
Use Phase 5 RFM segment counts and revenues, checking that counts sum to 11,887. Divide 7,272 repeat buyers by that total. Read the RFM scoring rules and cohort blank/zero policy in Phase 5. Use the first ranked product row reaching 80% cumulative gross profit (670 products). Compare online delivery durations from Phase 4 at order grain. Explain why floor-area productivity is not operating profit. Link each finding to a proposed action, not a proven intervention.

### 6. Explain the forecast and scenario
Open Phase 6 Backtest and Scenario worksheets. WAPE = sum absolute forecast errors / sum actual revenue. Compare the three models on the same rolling one-month evaluation window. For the six-month baseline use January 2021 revenue each month. Recalculate the scenario: revenue = baseline revenue * 1.03 * 0.98; COGS = baseline cost * 1.04 * 0.98; subtract and compare with baseline gross profit. Gross profit increases $26,405.64, while margin declines. Document the fixed assumptions and lack of independent holdout. Do not treat forecasts as reliable budgets.

### 7. Write and check the report
Start with an executive decision, then give quantified evidence, method, interpretation, action and limitations. Use the supplied action plan as a proposed management response. Include the original data source and Phase 9 QA status. Keep the report historical and label all revenue and profitability as estimates. Review the Markdown in a GitHub preview; retain both chart PNG files beside it. Review each PDF page for legibility. Do not claim native Excel or Power BI testing was completed.

### 8. Reproduce the generated files
Install Python packages reportlab and matplotlib (`python -m pip install reportlab matplotlib`). Put the original Phase 4, 5, 6 and 9 ZIP files in a single directory. Run `python build_report.py /path/to/that/directory` from this package. The script reads the archived metrics, verifies financial and customer totals, regenerates both charts, both PDFs and the Markdown report. Narrative text is a fixed interpretation of the current dataset, so manually update claims if source metrics change. It is not a dynamic reporting pipeline. The code is supplied for reproducibility; no desktop application is needed for this phase.
