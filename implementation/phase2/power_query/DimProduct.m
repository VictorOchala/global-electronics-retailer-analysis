let
    Source = Csv.Document(File.Contents(DataFolder & "\DimProduct.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"ProductKey", Int64.Type}, {"ProductName", type text}, {"Brand", type text}, {"Color", type text}, {"UnitCostUSD", type number}, {"UnitPriceUSD", type number}, {"SubcategoryKey", type text}, {"Subcategory", type text}, {"CategoryKey", type text}, {"Category", type text}}, "en-US")
in
    Typed
