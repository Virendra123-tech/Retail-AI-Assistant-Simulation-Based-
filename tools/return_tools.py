from datetime import datetime
from tools.order_tools import get_order
from tools.product_tools import get_product


def evaluate_return(order_id):

    order = get_order(order_id)

    if order is None:
        return "Order not found"

    product = get_product(order["product_id"])

    order_date = order["order_date"]
    today = datetime.today()

    days = (today - order_date).days

    if product["is_clearance"]:
        return "Return not allowed. Clearance item."

    if product["is_sale"]:

        if days <= 7:
            return "Return allowed. Store credit only."
        else:
            return "Return window expired."

    if days <= 14:
        return "Return allowed. Full refund."

    return "Return window expired."
