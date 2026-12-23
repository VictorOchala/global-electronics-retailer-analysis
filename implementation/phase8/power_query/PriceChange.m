let
    Source = Csv.Document(File.Contents(DataFolder & "\PriceChange.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"Change", type number}}, "en-US")
in
    Typed