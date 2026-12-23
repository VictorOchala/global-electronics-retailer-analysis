> Historical development guide. For the final tested deliverables, current setup and limitations, use the root README, REPRODUCE.md and DESKTOP_TEST_RESULTS.md. Private intermediate files are not included. Do not regenerate over the tested PBIP.

# Phase 2 replication guide

## 1. Preserve the source files
Keep all six original CSVs in a private raw folder. Source: Maven Analytics Global Electronics Retailer, https://mavenanalytics.io/data-playground/global-electronics-retailer. Do not publish customer names or birthdays. The processed customer table keeps only key, gender, country, continent and age at cutoff.

## 2. Reproduce the prepared CSVs
Run `python prepare_data.py /path/to/raw /path/to/output` using Python 3. No third-party dependencies. The script tries UTF-8 then Windows-1252, explicitly parses US month/day/year dates and removes dollar signs, commas and spaces from money fields. It uses decimal arithmetic before writing numbers. No rows are dropped. Inspect the printed audit; unmatched keys must be zero. The raw files are not in this package.

## 3. Load into Excel Power Query
Open a new workbook (or the supplied snapshot). Go to Data > Get Data > From Other Sources > Blank Query. In Power Query Editor, Manage Parameters > New Parameter, name `DataFolder`, type Text, current value the absolute path to data/processed (without trailing slash). For each of DimCustomer, DimProduct, DimStore, DimDate, ExchangeRates and FactSales, create a blank query, open Advanced Editor, paste the matching .m script, and rename the query to match the filename. Choose Close & Load To > Only Create Connection and Add this data to the Data Model, or load to a new worksheet. Do not use FactPreview as the full sales table. Use the model for the full 62,884 rows. The provided workbook is a snapshot, not an already connected query workbook.

## 4. Understand the transformation
The source sales grain is one order line, identified by OrderNumber plus LineItem. ProductKey joins price and cost, and OrderDate plus CurrencyCode joins the FX rate. EstimatedRevenueUSD = Quantity * UnitPriceUSD. EstimatedCOGSUSD = Quantity * UnitCostUSD. EstimatedGrossProfitUSD = revenue minus cost. Example first order line: use the supplied FactSales CSV and verify quantity times price. Exchange is assumed local currency per USD; EstimatedRevenueLocal = revenue USD * Exchange. Do not sum local amounts across currencies. USD metrics require no FX conversion. DeliveryDays = delivery date minus order date, only where delivery exists. StoreKey 0 means online. Store area is null for online. Date dimension covers 2016 through 2021 with observed-date flag; February 2021 is partial, and later dates are unobserved, not zero sales. Product category codes remain text to preserve leading zeros. Customer age is fixed at 20 February 2021, not age at purchase.

## 5. Optional raw fact transformation in M
Create a text parameter RawFolder pointing to the original CSV directory. Create RawSales from RawSales.m. Keep the prepared DimProduct and ExchangeRates queries. Paste FactSales_FromRaw.m into a new query; compare row count and totals with FactSales. This demonstrates merge, expand and custom columns; Python is the actual executed raw-to-processed pipeline. The M code has not been run in Excel or Power BI.

## 6. Model relationships
In Excel Power Pivot > Manage > Diagram View, or Power BI Model view, create one-to-many single-direction relationships from DimCustomer.CustomerKey, DimProduct.ProductKey, DimStore.StoreKey and DimDate.Date to the corresponding FactSales columns (OrderDate for the date relationship). ExchangeRates is a staging table, not an additional active relationship because rate is already merged at date/currency grain. Mark DimDate as date table in Power BI. Use customer country for customer market and store country for store location; do not confuse these. Verify relationship cardinalities and type dates correctly.

## 7. Reconcile before analysis
Sales lines 62,884; distinct orders 26,326; units 197,757; estimated revenue $55,755,479.59; COGS $23,092,791.21; gross profit $32,662,688.38; margin 58.5820%. Check these in Excel and Power BI. Gross margin is total gross profit divided by total revenue, not average line margins. Missing delivery 49,719; missing store area 1, expected. No empty state code strings; omitted state codes from published model. The workbook Control financial totals are formulas referencing monthly aggregate snapshot, not live data. Refresh imports and recreate totals in the actual model.

## 8. Limitations
List prices are not realised transaction prices; costs are standard unit costs. No discount, return or overhead information is supplied. No net profit claim. Currency direction is inferred from values and dictionary wording. Delivery analysis should use distinct orders rather than weight multi-line orders. Raw dates use US locale. The model and M scripts require native desktop verification. This phase is preparation, not a finished dashboard or PBIX.
