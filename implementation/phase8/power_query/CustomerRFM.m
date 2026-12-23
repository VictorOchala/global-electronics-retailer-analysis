let
    Source = Csv.Document(File.Contents(DataFolder & "\CustomerRFM.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"CustomerKey", Int64.Type}, {"LastOrder", type date}, {"RecencyDays", Int64.Type}, {"DistinctOrders", Int64.Type}, {"RevenueUSD", type number}, {"ProfitUSD", type number}, {"RScore", Int64.Type}, {"FScore", Int64.Type}, {"MScore", Int64.Type}, {"Segment", type text}}, "en-US")
in
    Typed