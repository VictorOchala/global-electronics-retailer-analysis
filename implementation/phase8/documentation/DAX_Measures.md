# Measures

Create each separately in its specified home table.

## FactSales
```dax
Estimated Revenue USD = SUM(FactSales[EstimatedRevenueUSD])
```

## FactSales
```dax
Estimated COGS USD = SUM(FactSales[EstimatedCOGSUSD])
```

## FactSales
```dax
Estimated Gross Profit USD = [Estimated Revenue USD] - [Estimated COGS USD]
```

## FactSales
```dax
Estimated Gross Margin = DIVIDE([Estimated Gross Profit USD], [Estimated Revenue USD])
```

## FactSales
```dax
Orders = DISTINCTCOUNT(FactSales[OrderNumber])
```

## FactSales
```dax
Units = SUM(FactSales[Quantity])
```

## FactSales
```dax
Sales Lines = COUNTROWS(FactSales)
```

## FactSales
```dax
Active Customers = DISTINCTCOUNT(FactSales[CustomerKey])
```

## FactSales
```dax
Average Order Value USD = DIVIDE([Estimated Revenue USD], [Orders])
```

## FactSales
```dax
Units per Order = DIVIDE([Units], [Orders])
```

## FactSales
```dax
Revenue per Customer USD = DIVIDE([Estimated Revenue USD], [Active Customers])
```

## FactSales
```dax
Delivered Lines = COUNT(FactSales[DeliveryDays])
```

## FactSales
```dax
Delivery Days Sum = SUM(FactSales[DeliveryDays])
```

## FactSales
```dax
Average Delivery Days per Line = DIVIDE([Delivery Days Sum], [Delivered Lines])
```

## FactSales
```dax
Online Revenue USD = CALCULATE([Estimated Revenue USD], KEEPFILTERS(DimStore[Channel] = "Online"))
```

## FactSales
```dax
Online Revenue Share = DIVIDE([Online Revenue USD], [Estimated Revenue USD])
```

## FactSales
```dax
Revenue Previous Year USD = CALCULATE([Estimated Revenue USD], SAMEPERIODLASTYEAR(DimDate[Date]))
```

## FactSales
```dax
Revenue YoY = DIVIDE([Estimated Revenue USD] - [Revenue Previous Year USD], [Revenue Previous Year USD])
```

## FactSales
```dax
Revenue YTD USD = TOTALYTD([Estimated Revenue USD], DimDate[Date])
```

## FactSales
```dax
Repeat Customers = COUNTROWS(FILTER(VALUES(FactSales[CustomerKey]), CALCULATE(DISTINCTCOUNT(FactSales[OrderNumber])) > 1))
```

## FactSales
```dax
Repeat Customer Rate = DIVIDE([Repeat Customers], [Active Customers])
```

## CustomerRFM
```dax
RFM Customers = COUNTROWS(CustomerRFM)
```

## CustomerRFM
```dax
RFM Revenue USD = SUM(CustomerRFM[RevenueUSD])
```

## CustomerRFM
```dax
RFM Profit USD = SUM(CustomerRFM[ProfitUSD])
```

## CohortLong
```dax
Cohort Retention = DIVIDE(SUM(CohortLong[RetainedCustomers]), SUM(CohortLong[CohortSize]))
```

## FactSales
```dax
Scenario Revenue USD = [Estimated Revenue USD] * (1 + SELECTEDVALUE(PriceChange[Change], 0)) * (1 + SELECTEDVALUE(VolumeChange[Change], 0))
```

## FactSales
```dax
Scenario COGS USD = [Estimated COGS USD] * (1 + SELECTEDVALUE(CostChange[Change], 0)) * (1 + SELECTEDVALUE(VolumeChange[Change], 0))
```

## FactSales
```dax
Scenario Profit USD = [Scenario Revenue USD] - [Scenario COGS USD]
```

## FactSales
```dax
Scenario Margin = DIVIDE([Scenario Profit USD], [Scenario Revenue USD])
```

## FactSales
```dax
Scenario Profit Change = DIVIDE([Scenario Profit USD] - [Estimated Gross Profit USD], [Estimated Gross Profit USD])
```
