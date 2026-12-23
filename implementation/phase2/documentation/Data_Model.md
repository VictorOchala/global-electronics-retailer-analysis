# Star schema

```mermaid
erDiagram
 DIMCUSTOMER ||--o{ FACTSALES : CustomerKey
 DIMPRODUCT ||--o{ FACTSALES : ProductKey
 DIMSTORE ||--o{ FACTSALES : StoreKey
 DIMDATE ||--o{ FACTSALES : OrderDate
```
FactSales grain: one order line. ExchangeRates is a staging lookup joined by date and currency. No many-to-many model relationships are required. Single-direction dimension-to-fact filtering. DimDate spans complete calendar years; IsObservedDate distinguishes the actual date range.
