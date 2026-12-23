let
    Source = Csv.Document(File.Contents(DataFolder & "\FactSales.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"OrderNumber", Int64.Type}, {"LineItem", Int64.Type}, {"OrderDate", type date}, {"DeliveryDate", type date}, {"CustomerKey", Int64.Type}, {"StoreKey", Int64.Type}, {"ProductKey", Int64.Type}, {"Quantity", Int64.Type}, {"CurrencyCode", type text}, {"Exchange", type number}, {"UnitPriceUSD", type number}, {"UnitCostUSD", type number}, {"EstimatedRevenueUSD", type number}, {"EstimatedCOGSUSD", type number}, {"EstimatedGrossProfitUSD", type number}, {"EstimatedRevenueLocal", type number}, {"DeliveryDays", Int64.Type}}, "en-US")
in
    Typed
