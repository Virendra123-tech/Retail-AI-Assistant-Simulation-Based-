from product_tools import search_products
filters = {
    "max_price": 300,
    "size": 8,
    "sale_only": True
}

results = search_products(filters)


print(results)