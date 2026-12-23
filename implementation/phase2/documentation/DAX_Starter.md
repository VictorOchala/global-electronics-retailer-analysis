# Starter DAX measures (not executed)
```dax
Estimated Revenue USD = SUM(FactSales[EstimatedRevenueUSD])
Estimated COGS USD = SUM(FactSales[EstimatedCOGSUSD])
Estimated Gross Profit USD = [Estimated Revenue USD] - [Estimated COGS USD]
Estimated Gross Margin = DIVIDE([Estimated Gross Profit USD], [Estimated Revenue USD])
Orders = DISTINCTCOUNT(FactSales[OrderNumber])
Units = SUM(FactSales[Quantity])
Sales Lines = COUNTROWS(FactSales)
```
Create each measure individually, format USD and margin appropriately, compare against Control.
