let
    Source = Csv.Document(File.Contents(DataFolder & "\CohortLong.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"Cohort", type text}, {"MonthOffset", Int64.Type}, {"CohortSize", Int64.Type}, {"RetainedCustomers", Int64.Type}}, "en-US")
in
    Typed