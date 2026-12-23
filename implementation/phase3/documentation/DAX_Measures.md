# Shared measure library
Create each measure separately in FactSales. In Excel's New Measure dialog put the name in Measure Name and the expression beginning with `=` in Formula. In Power BI use the full `Name = expression`. Format monetary measures as USD, ratios as percentages, counts as whole numbers and delivery days to two decimals.

```dax
Estimated Revenue USD = SUM(FactSales[EstimatedRevenueUSD])
Estimated COGS USD = SUM(FactSales[EstimatedCOGSUSD])
Estimated Gross Profit USD = [Estimated Revenue USD] - [Estimated COGS USD]
Estimated Gross Margin = DIVIDE([Estimated Gross Profit USD], [Estimated Revenue USD])
Orders = DISTINCTCOUNT(FactSales[OrderNumber])
Units = SUM(FactSales[Quantity])
Sales Lines = COUNTROWS(FactSales)
Active Customers = DISTINCTCOUNT(FactSales[CustomerKey])
Average Order Value USD = DIVIDE([Estimated Revenue USD], [Orders])
Units per Order = DIVIDE([Units], [Orders])
Revenue per Customer USD = DIVIDE([Estimated Revenue USD], [Active Customers])
Delivered Lines = COUNT(FactSales[DeliveryDays])
Delivery Days Sum = SUM(FactSales[DeliveryDays])
Average Delivery Days per Line = DIVIDE([Delivery Days Sum], [Delivered Lines])
Online Revenue USD = CALCULATE([Estimated Revenue USD], KEEPFILTERS(DimStore[Channel] = "Online"))
Online Revenue Share = DIVIDE([Online Revenue USD], [Estimated Revenue USD])
Revenue Previous Year USD = CALCULATE([Estimated Revenue USD], SAMEPERIODLASTYEAR(DimDate[Date]))
Revenue YoY = DIVIDE([Estimated Revenue USD] - [Revenue Previous Year USD], [Revenue Previous Year USD])
Revenue YTD USD = TOTALYTD([Estimated Revenue USD], DimDate[Date])
```

Time intelligence: only use YoY on complete matching periods, or explicitly filter both periods to equivalent elapsed dates. 2021 ends on 20 February; never compare its unfiltered annual total to full-year 2020 as annual growth. The first year has no prior-year history. Delivery averages are line-weighted, not order-weighted. Distinct counts must be recalculated in each filter context. Do not sum local-currency values across currencies. Gross margin is a ratio of sums, not an average of line margins. No measure has been executed in a native DAX engine here.
