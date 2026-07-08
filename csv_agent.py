import pandas as pd

def load_orders():
    return pd.read_csv("data/orders.csv")


def get_order(order_id):
    df = load_orders()

    print(df["order_id"].tolist())     # <-- add this
    print("Searching:", order_id)      # <-- add this

    order = df[df["order_id"].str.upper() == order_id.upper()]

    print(order)                       # <-- add this

    if order.empty:
        return None

    return order.iloc[0]