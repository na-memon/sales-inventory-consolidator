let
    ShopifyRaw =
        Csv.Document(
            File.Contents("D:\sales-inventory-consolidator\raw_exports\shopify_sales.csv"),
            [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
        ),

    ShopifyPromoted =
        Table.PromoteHeaders(ShopifyRaw, [PromoteAllScalars=true]),

    ShopifyClean =
        Table.TransformColumns(
            Table.AddColumn(ShopifyPromoted, "Channel", each "Shopify", type text),
            {
                {"Order_ID", each Text.Trim(Text.From(_)), type text},
                {"Order_Date", each Date.From(_), type date},
                {"Product_SKU", each Text.Upper(Text.Trim(Text.From(_))), type text},
                {"Qty_Sold", each Number.From(_), Int64.Type},
                {"Total_USD", each Number.FromText(Text.Replace(Text.From(_), "$", "")), type number}
            }
        ),

    ShopifyRenamed =
        Table.RenameColumns(
            ShopifyClean,
            {
                {"Product_SKU","SKU"},
                {"Qty_Sold","Qty"},
                {"Total_USD","Revenue_USD"}
            }
        ),

    ShopifySelected =
        Table.SelectColumns(
            ShopifyRenamed,
            {"Channel","Order_ID","Order_Date","SKU","Qty","Revenue_USD"}
        ),

    AmazonRaw =
        Csv.Document(
            File.Contents("D:\sales-inventory-consolidator\raw_exports\amazon_sales.csv"),
            [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
        ),

    AmazonPromoted =
        Table.PromoteHeaders(AmazonRaw,[PromoteAllScalars=true]),

    AmazonClean =
        Table.TransformColumns(
            Table.AddColumn(AmazonPromoted,"Channel",each "Amazon",type text),
            {
                {"amazon-order-id", each Text.Trim(Text.From(_)), type text},
                {"purchase-date", each Date.From(_), type date},
                {"sku", each Text.Upper(Text.Trim(Text.From(_))), type text},
                {"quantity", each Number.From(_), Int64.Type},
                {"item-price", each Number.From(_), type number}
            }
        ),

    AmazonRenamed =
        Table.RenameColumns(
            AmazonClean,
            {
                {"amazon-order-id","Order_ID"},
                {"purchase-date","Order_Date"},
                {"sku","SKU"},
                {"quantity","Qty"},
                {"item-price","Revenue_USD"}
            }
        ),

    AmazonSelected =
        Table.SelectColumns(
            AmazonRenamed,
            {"Channel","Order_ID","Order_Date","SKU","Qty","Revenue_USD"}
        ),

    CombinedSales =
        Table.Combine({ShopifySelected, AmazonSelected}),

    DeduplicatedSales =
        Table.Distinct(CombinedSales, {"Channel","Order_ID"})

in
    DeduplicatedSales