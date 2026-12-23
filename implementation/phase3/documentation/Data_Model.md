# Star schema

```mermaid
erDiagram
 DIMCUSTOMER ||--o{ FACTSALES : CustomerKey
 DIMPRODUCT ||--o{ FACTSALES : ProductKey
 DIMSTORE ||--o{ FACTSALES : StoreKey
 DIMDATE ||--o{ FACTSALES : OrderDate
```
FactSales grain: one order line. ExchangeRates is a staging lookup joined by date and currency. No many-to-many model relationships are required. Single-direction dimension-to-fact filtering. DimDate spans complete calendar years; IsObservedDate distinguishes the actual date range.

| One side | Many side | Direction |
|---|---|---|
| DimCustomer[CustomerKey] | FactSales[CustomerKey] | Dimension to fact |
| DimProduct[ProductKey] | FactSales[ProductKey] | Dimension to fact |
| DimStore[StoreKey] | FactSales[StoreKey] | Dimension to fact |
| DimDate[Date] | FactSales[OrderDate] | Dimension to fact |

All four relationships active. DeliveryDate is not an active date relationship; all time measures use OrderDate. Exchange rate is already present in FactSales, so no separate exchange table is needed in this model.
