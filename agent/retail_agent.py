import re

from tools.product_tools import search_products
from tools.return_tools import evaluate_return


def run_agent(user_input):

    user_input_lower = user_input.lower()

    # -------- Shopping request --------
    if "recommend" in user_input_lower or "gown" in user_input_lower:

        filters = {
            "max_price": 300,
            "size": 8,
            "sale_only": True
        }

        products = search_products(filters)

        if not products:
            return "No products found matching your criteria."

        response = (
            "Here are the best options based on your request "
            "(under $300, size 8, on sale, sorted by bestseller score):\n\n"
        )

        for p in products:
            response += (
                f"- {p['title']} by {p['vendor']} "
                f"(Price: ${p['price']}, Bestseller Score: {p['bestseller_score']})\n"
            )

        return response

    # -------- Return request --------
    if "order" in user_input_lower:

        # extract order id like O0001
        match = re.search(r"O\d+", user_input.upper())

        if match:
            order_id = match.group()

            result = evaluate_return(order_id)

            return f"Return evaluation for order {order_id}: {result}"

        return "Please provide a valid order ID (example: O0001)."

    return "I cannot answer this request. Please ask about product recommendations or order returns."