let
    Source = Csv.Document(File.Contents(DataFolder & "\DimCustomer.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"CustomerKey", Int64.Type}, {"Gender", type text}, {"Country", type text}, {"Continent", type text}, {"AgeAtCutoff", Int64.Type}}, "en-US")
in
    Typed
