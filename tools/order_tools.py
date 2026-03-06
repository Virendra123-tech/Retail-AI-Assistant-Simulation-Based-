import pandas as pd

orders = pd.read_excel("C:\\Users\\user\\Downloads\\orders.xlsx")
def get_order(order_id):

    order = orders[orders["order_id"].astype(str)==str(order_id)]

    if order.empty:
        return None

    return order.iloc[0].to_dict()

