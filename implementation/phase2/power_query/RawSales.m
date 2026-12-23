let
 Source = Csv.Document(File.Contents(RawFolder & "\Sales.csv"),[Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
 H = Table.PromoteHeaders(Source,[PromoteAllScalars=true]),
 T = Table.TransformColumnTypes(H,{{"Order Number",Int64.Type},{"Line Item",Int64.Type},{"Order Date",type date},{"Delivery Date",type date},{"CustomerKey",Int64.Type},{"StoreKey",Int64.Type},{"ProductKey",Int64.Type},{"Quantity",Int64.Type},{"Currency Code",type text}},"en-US"),
 R = Table.RenameColumns(T,{{"Order Number","OrderNumber"},{"Line Item","LineItem"},{"Order Date","OrderDate"},{"Delivery Date","DeliveryDate"},{"Currency Code","CurrencyCode"}})
in R
