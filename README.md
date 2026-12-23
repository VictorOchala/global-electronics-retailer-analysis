# Global Electronics Retailer | Excel & Power BI

A historical retail intelligence portfolio case study exploring demand, estimated profitability, customer retention and scenario modelling across 62,884 sales lines.

**Tools:** Microsoft Excel, Power BI Desktop, DAX, Power Query (M), Python for repeatable data preparation.

## Executive overview

| Metric | Full observed history |
|---|---:|
| Estimated revenue | $55,755,479.59 |
| Estimated gross profit | $32,662,688.38 |
| Estimated gross margin | 58.58% |
| Distinct orders | 26,326 |
| Units sold | 197,757 |
| Active customers | 11,887 |

### Business findings

- Revenue declined 49.1% in 2020 versus 2019, primarily reflecting lower unit volume.
- Computers lead estimated revenue ($19.30m) and gross profit ($11.28m).
- 670 of 2,492 sold products contribute at least 80% of estimated gross profit.
- 1,402 high-value buyers are classified as at risk; investigate targeted retention campaigns.
- Online accounts for 20.5% of estimated revenue. Average recorded delivery time is 4.53 days per delivered sales line.
- The historical naive forecast has 45% one-step WAPE, so it should not be relied on for precise planning.

## Excel dashboard

[Download the interactive Excel workbook](excel/Retail_Executive_Dashboard.xlsx) and open in Excel Desktop. Select a year and channel, examine customer segments and retention, and explore independent price, volume and cost assumptions. The embedded analytical cube is aggregated, not a live connection to source data.

![Excel Desktop, 2019 all channels, native screenshot excerpt](images/excel_2019_all.png)

## Power BI report

![Executive performance, native Desktop screenshot](images/powerbi_executive.png)

Five pages: [Executive performance](images/powerbi_executive.png), [Product and market](images/powerbi_product_market.png), [Customer intelligence](images/powerbi_customer.png), [Channel and delivery](images/powerbi_channel.png), [Profitability simulator](images/powerbi_scenario_minus20.png) (illustration with a 20% price reduction).

[Power BI project source](implementation/phase8/power-bi/Retail.pbip) is supplied as editable PBIP files, not a hosted report or PBIX. Download the entire repository and follow [local setup instructions](REPRODUCE.md) before opening and refreshing. No local cache or individual-level CSVs are included.

## Approach and deliverables

Source CSVs → data preparation and quality checks → fact table and four dimensions → independent Excel and Power BI reporting → commercial recommendations. Both reporting tools share data definitions, not a live connection.

| Deliverable | Link |
|---|---|
| Executive summary | [PDF](reports/Executive_Summary.pdf) |
| Business report | [PDF](reports/Business_Analysis_Report.pdf) |
| Methodology and findings | [Case study](reports/Business_Analysis_Report.md) |
| Data model | [Model documentation](implementation/phase3/documentation/Data_Model.md) |
| DAX measures | [Measure library](implementation/phase8/documentation/DAX_Measures.md) |
| Data acquisition and rebuild | [Reproduction instructions](REPRODUCE.md) |
| Native testing and limitations | [Desktop test summary](DESKTOP_TEST_RESULTS.md) |
| Source and licence | [Attribution](DATA_SOURCE_AND_LICENCE.md) |

## Scope and limitations

Data: [Maven Analytics Global Electronics Retailer](https://mavenanalytics.io/data-playground/global-electronics-retailer), originally sourced from Microsoft according to Maven, which lists Public Domain. Fictional historical data, January 2016 to 20 February 2021; February is incomplete. Revenue and gross profit are estimates based on list prices and unit costs, not realised prices or net profit. Customer segmentation is a fixed snapshot; retention excludes unobserved months. The forecast is historical, not a current prediction. See [licence review](DATA_SOURCE_AND_LICENCE.md) for verification limits.

Selected Excel and all five Power BI report-page functionality tests passed in native Windows Desktop sessions. The public copies were sanitised after testing. The owner reports completing final local opening checks before publication, and the Excel workbook downloaded from GitHub opened successfully in Protected View. A fresh installation and refresh of the public Power BI project has not been independently verified; local data preparation and configuration are required. Some historical development guides refer to private workbooks and original drafts, which are not distributed. This project was developed with AI assistance and manually configured, tested and refined in Excel and Power BI Desktop by the portfolio owner. No claims of independent manual construction of every file are made.
