# Data source and licence verification

**Reviewed:** 23 December 2026

## Source

- Dataset: Global Electronics Retailer
- Distributor: Maven Analytics, Data Playground
- Original source as identified by Maven: Microsoft
- Published licence designation: Public Domain
- Dataset description: fictitious retail transactions, products, customers, stores and exchange rates.
- Official dataset page: https://mavenanalytics.io/data-playground/global-electronics-retailer
- Related guided project: https://mavenanalytics.io/guided-projects/global-electronics-retailer
- Microsoft source linked by Maven: https://www.microsoft.com/en-us/download/details.aspx?id=18279

## Evidence and limits

The dataset page explicitly states `Source: Microsoft` and `License: Public Domain`. The supplied project's Sales.csv contains 62,884 data rows, matching the related official guided project's description of 62,884 records. The dataset landing page itself displayed inconsistent summary metadata (499 records and 25 fields) on the review date. The related guided project reports 62,884 records and 37 fields.

The linked Microsoft download page describes a fictitious Contoso BI demo dataset but does not expressly confirm a public domain dedication for Maven's exact CSV extract. The current downloadable archive requires sign-in and was not independently compared byte for byte with the project files. The published designation is reasonable evidence for use in this portfolio, not an independent legal certification of every underlying right. Do not claim a CC0 or MIT dataset licence.

## Publication decision

- Publish original aggregate analyses, charts, reports and documentation with attribution.
- Include the final Excel dashboard and cleaned Power BI project only after inspecting the actual final saved files for individual customer records, embedded caches, sensitive information and machine-specific paths.
- Keep the raw customer file, names, birthdays and other unnecessary individual-level information private, even though the dataset is described as fictitious.
- Prefer a link to the source for raw data acquisition; keep customer-level and transaction-level extracts and Power BI data caches private by default. Supply reproducibility instructions. If distributing those extracts is essential, seek confirmation of the exact extract's terms from Maven or Microsoft first.
- Keep the intermediate Excel workbooks and the complete private working archive out of the public repository.
- Apply any separate code/documentation licence only to material the publisher has the right to license; do not relicense third-party data.

## Suggested README attribution

Data: Global Electronics Retailer, distributed by Maven Analytics (original source identified as Microsoft). Maven lists the dataset as Public Domain, checked 23 December 2026. The dataset represents a fictitious retailer. The analysis uses historical data from January 2016 to 20 February 2021. Raw customer files are not redistributed in this repository. See the official source above for acquisition and the published designation.
