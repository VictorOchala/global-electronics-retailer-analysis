let
    Source = Csv.Document(File.Contents(DataFolder & "\MonthlyHistory.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"Month", type text}, {"EstimatedRevenueUSD", type number}, {"EstimatedCOGSUSD", type number}, {"Units", Int64.Type}}, "en-US")
in
    Typed