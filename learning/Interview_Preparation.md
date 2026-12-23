# Interview preparation | Global Electronics Retailer

Use these questions to practise explaining your own rebuild. Distinguish what you personally reproduced from the supplied Python-generated artefacts. Do not claim to have executed native features until you have tested them.

| Question | Model answer and evidence |
|---|---|
| What business problem did you solve? | Management needs to understand estimated revenue, margin, customer behaviour and channel performance. The solution links common data and metric definitions across Excel and Power BI. Show the executive report and your tested dashboard. |
| What is the grain? | A sales row is one order line; the composite OrderNumber and LineItem key distinguishes lines. OrderNumber alone is not unique. |
| How did you validate joins? | Check dimension key uniqueness, then use left anti joins to find unmatched fact keys; check row counts before and after expanding joins. Reconcile USD totals. |
| Why use a star schema? | Dimensions supply descriptive filtering and the fact holds transactions. One-to-many single-direction relationships minimise ambiguous filters and preserve grain. |
| Why Power Query and DAX? | Power Query prepares typed, repeatable tables before loading; DAX measures calculate dynamically under report filter context. |
| Why not average margins? | Revenue varies by line. Total gross profit divided by total revenue gives a revenue-weighted margin. |
| Why distinct counts? | Orders have multiple lines, and buyers occur in multiple periods and categories. Counts must be recalculated for the selected context. |
| How did you handle missing delivery dates? | Physical store transactions have no delivery date; preserve blanks. For online orders, the maximum line delivery duration represents completion, preventing multi-line orders from receiving extra weight. |
| Why are the financial metrics estimates? | Product list prices and standard unit costs substitute for realised sales and cost. Discounts, returns and operating expenses are not present. |
| How did you handle currencies? | The primary analysis uses USD product amounts. For local currency analysis the date/currency rate was merged, assuming local units per USD. Do not aggregate unlike currencies. |
| Why not compare the full 2021 year? | Observation ends on 20 February 2021. Compare matched dates with earlier years and exclude incomplete months from forecast training. |
| How does the revenue bridge work? | Split the change into baseline average revenue per unit times quantity change, then current quantity times average revenue per unit change. The latter combines price and mix; the bridge is arithmetic, not causal. |
| How was RFM defined? | Fixed historical cutoff for recency, distinct orders for frequency, estimated revenue for monetary value. Quantile thresholds for R/M, capped frequency score and mutually exclusive rules. These are heuristic segments, not predicted churn. |
| What does cohort retention mean here? | The proportion of a first-observed-purchase cohort active in a later month. Unobserved months are blank; observed months with no purchases are zero. This is monthly activity, not survival. |
| What does Pareto analysis reveal? | Rank sold products by estimated gross profit and compute cumulative share. The first 670 products reach 80% of profit. This does not establish optimal assortment or inventory levels. |
| How was store productivity assessed? | Compare estimated annual revenue per square metre in complete 2019 for physical stores with valid area. This is not operating profitability. |
| How did you select a forecast? | Compare methods on identical rolling one-step historical windows using WAPE. Best reported WAPE is approximately 45%; the model is too uncertain to use as a reliable budget. No independent six-month holdout. |
| How does the scenario model work? | Independently change price, volume and unit cost. Revenue scales by price and volume, cost by cost and volume; profit is the difference. It is a sensitivity analysis, not an elasticity model. |
| How do Excel and Power BI integrate? | Both consume common processed data and consistent measures. The generated Excel dashboard is an aggregated snapshot; the Power BI draft is not a live connection. Demonstrate the native shared-source or staging-workbook route after testing. |
| What testing did you perform? | Prior package records 48 passing offline checks. Native opening, refresh, DAX execution, recalculation and interactions remain to be tested. Show your completed acceptance checklist if available. |
| What would you improve with more data? | Actual selling prices, transaction costs, returns, inventory, marketing and operating expenses; longer history and independent forecast evaluation. |

## Practical interview demonstration
1. Explain the grain and model diagram without referring to notes.
2. Show a Power Query transformation and explain the before/after validation.
3. Recreate Revenue, Gross Profit and Gross Margin measures from scratch.
4. Filter a complete year and channel in both tools and reconcile the outputs.
5. Show a customer segment and explain why it is a fixed historical snapshot.
6. Change scenario price by 10% while holding other inputs constant; explain the outcome and assumptions.
7. Describe the high forecast error and one concrete improvement.
8. State which elements you rebuilt and tested, and which were generated with assistance.
