let
 P = Table.NestedJoin(RawSales,{"ProductKey"},DimProduct,{"ProductKey"},"Product",JoinKind.LeftOuter),
 PE = Table.ExpandTableColumn(P,"Product",{"UnitPriceUSD","UnitCostUSD"}),
 F = Table.NestedJoin(PE,{"OrderDate","CurrencyCode"},ExchangeRates,{"Date","Currency"},"FX",JoinKind.LeftOuter),
 FE = Table.ExpandTableColumn(F,"FX",{"Exchange"}),
 Revenue = Table.AddColumn(FE,"EstimatedRevenueUSD",each [Quantity]*[UnitPriceUSD],Currency.Type),
 Cost = Table.AddColumn(Revenue,"EstimatedCOGSUSD",each [Quantity]*[UnitCostUSD],Currency.Type),
 Profit = Table.AddColumn(Cost,"EstimatedGrossProfitUSD",each [EstimatedRevenueUSD]-[EstimatedCOGSUSD],Currency.Type),
 Local = Table.AddColumn(Profit,"EstimatedRevenueLocal",each [EstimatedRevenueUSD]*[Exchange],type number),
 Delivery = Table.AddColumn(Local,"DeliveryDays",each if [DeliveryDate]=null then null else Duration.Days([DeliveryDate]-[OrderDate]),Int64.Type)
in Delivery
