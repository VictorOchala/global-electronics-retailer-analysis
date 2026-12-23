> Historical development guide. For the final tested deliverables, current setup and limitations, use the root README, REPRODUCE.md and DESKTOP_TEST_RESULTS.md. Private intermediate files are not included. Do not regenerate over the tested PBIP.

# Phase 4: replication guide
## 1. Prepare the model
Extract Phase 3. In Excel for Windows, select Data > Get Data > From Text/CSV for FactSales, DimCustomer, DimProduct, DimStore and DimDate. Set keys to whole numbers, dates to Date and financial amounts to decimal numbers. Select Close & Load To > Only Create Connection and Add this data to the Data Model. In Power Pivot Diagram View, create one-to-many relationships from each dimension key to the corresponding fact key, including Date to OrderDate. Mark DimDate as the date table. In Power BI Desktop, import the same CSVs and establish the same single-direction relationships. These native steps have not been executed here.

## 2. Build base measures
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

## 3. Explore time trends
Insert > PivotTable > From Data Model. Place DimDate[YearMonth] in Rows and the measures in Values. Repeat with Year. Sort chronologically. Insert a line chart of monthly revenue. Mark February 2021 partial. To reproduce Matched YTD, add a calendar calculated column `MatchedPeriod = MONTH(DimDate[Date])*100+DAY(DimDate[Date]) <= 220`, then filter TRUE and group by year. This keeps 1 January to 20 February inclusive, rather than comparing a partial year with full years. No data after the cutoff is assumed to be zero.

## 4. Explore categories, markets and channels
Create separate pivots with DimProduct[Category], DimCustomer[Country] and DimStore[Channel] in Rows. Sort revenue descending where appropriate. Use measures from step 2. To calculate revenue share in a copied summary table, divide each row's revenue by SUM of all group revenues. The workbook uses formulas in columns G:I for gross profit, margin and share. Customer country is not necessarily store country. Insert bar charts to compare categories.

## 5. Explore product concentration
Build a pivot with ProductKey and ProductName, sort by Gross Profit descending. Use all sold products for the denominator. Count sold products, round 20% up to a whole number, sum gross profit for those highest ranked products, divide by total gross profit. The workbook displays only the top 100 for readability; its share column uses those 100 as denominator. The Python script calculates the concentration across all sold products. Do not infer poor inventory performance from unsold items because stock data is absent.

## 6. Explore repeat buying
In a customer pivot, place CustomerKey in Rows and Orders in Values. Copy values to a working table or use Power Query Group By after deduplicating CustomerKey and OrderNumber pairs. Count customers at each order frequency. Repeat customers have at least two observed orders. Divide repeat customers by all buying customers, not all registered customers. This is an observed-period ratio, not a cohort retention metric; acquisition timing and differing observation windows matter.

## 7. Explore fulfilment
In Power Query filter to online sales (join DimStore on StoreKey), remove null DeliveryDays, then Group By OrderNumber using Max of DeliveryDays and Min of OrderDate. Add Year from OrderDate. Group by Year to calculate order count, mean, median and maximum duration. Add a flag for days > 7 and sum it by year. Divide by online order count. The threshold is illustrative, not a contracted SLA. Use maximum duration because the order is not fully delivered until its last line. Do not weight by line count.

## 8. Diagnose the 2020 revenue decline
Use 2019 and 2020 annual totals. Let R0 and R1 be revenue, Q0 and Q1 units, P0=R0/Q0 and P1=R1/Q1. Calculate volume effect `(Q1-Q0)*P0` and average price/mix effect `Q1*(P1-P0)`. Verify their sum equals R1-R0. This is an arithmetic bridge; it does not establish causation or isolate transaction price changes. The order of decomposition allocates interaction to the second component.

## 9. Validate
Reconcile all full group revenue and cost totals to Overview, allowing cents for rounding. Compare distinct order count with 26,326. Validate that the bridge difference is zero within one cent. Verify formulas in Overview and grouped summaries. Review Findings.md and reproduce the results using pivots, then save your own workbook. The supplied workbook uses Python-computed aggregates and Excel formulas for ratios, not live pivots. Native DAX and Power Query steps remain untested in this environment.

## 10. Reproduce the supplied snapshot programmatically
Install Python and artifact_tool in an environment where it is available. Run `python build_eda.py /path/to/phase3/data`. The script reads the four relevant CSVs, enriches fact rows using dimension key lookups, groups rows, calculates distinct counts, checks totals and exports the workbook and metrics JSON. The guide above is the Excel-native alternative; Python is not required for that route.
