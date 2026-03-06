import pandas as pd
products=pd.read_excel("C:\\Users\\user\\Downloads\\product_inventory.xlsx")
def search_products(filters):

    results = products.copy()

    if "max_price" in filters:
        results = results[results["price"] <= filters["max_price"]]

    if "size" in filters:
        results = results[
            results["sizes_available"].astype(str).str.contains(str(filters["size"]))
        ]

    if "sale_only" in filters and filters["sale_only"]:
        results = results[results["is_sale"].astype(bool)]

    results = results.sort_values(by="bestseller_score", ascending=False)

    return results.head(5).to_dict(orient="records")


def get_product(product_id):

    product = products[products["product_id"] == product_id]

    if product.empty:
        return None

    return product.iloc[0].to_dict()
