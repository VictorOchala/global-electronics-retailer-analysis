let
    Source = Csv.Document(File.Contents(DataFolder & "\DimStore.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"StoreKey", Int64.Type}, {"Country", type text}, {"State", type text}, {"SquareMeters", Int64.Type}, {"OpenDate", type date}, {"Channel", type text}}, "en-US")
in
    Typed
