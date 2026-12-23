# Business analysis case study

## Scope
Historical fictional Global Electronics Retailer, 1 January 2016 to 20 February 2021. All financial values are estimated USD, calculated using product list prices and unit costs. See [full eight-page report](Business_Analysis_Report.pdf) for detailed methods and evidence.

## Findings
| Measure | Result |
|---|---:|
| Estimated revenue | $55,755,479.59 |
| Estimated COGS | $23,092,791.21 |
| Estimated gross profit | $32,662,688.38 |
| Gross margin | 58.58% |
| Orders | 26,326 |
| Units | 197,757 |
| Observed buyers | 11,887 |

Revenue fell 49.1% from 2019 to 2020; lower units explain approximately $9.07m of the reduction, partly offset by $0.10m average price and mix effect. This is an arithmetic decomposition, not evidence of causation.

![Annual revenue](annual_revenue.png)

670 of 2,492 sold products account for at least 80% of estimated gross profit. Investigate availability and substitution before changing assortment.

![Category gross profit](category_profit.png)

1,402 high-value buyers classified as at risk generated $11.77m historically. Test reactivation against a control group; historical spend is not recoverable revenue. Repeat buyer rate is 61.2%. Online sales account for 20.5% of estimated revenue. Mean online delivery duration fell from 7.17 days in 2016 to 4.03 in 2020.

The best forecasting benchmark has 45% rolling one-step WAPE; six-step accuracy is unverified. Use scenarios, not this forecast alone, for planning.

## Recommendations
Prioritise demand recovery, controlled customer reactivation, assortment availability, delivery monitoring and better planning data. Obtain actual prices, returns, inventory, operating costs and campaign exposure before making net profitability or causal claims.

## Assurance and limitations
48 offline checks passed; native Excel and Power BI execution is pending. February 2021 is incomplete. The two tools share processed inputs, not a live connection. See the [QA report](../implementation/phase9/QA_Report.md). Dataset redistribution permission remains unresolved.
