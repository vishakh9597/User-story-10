import pandas as pd
import logging


def filter_orders(orders):
    orders["order_date"] = pd.to_datetime(
        orders["order_date"], errors="coerce"
    )

    invalid_dates = orders["order_date"].isna().sum()
    if invalid_dates > 0:
        logging.warning(f"{invalid_dates} invalid order dates ignored")

    orders = orders.dropna(subset=["order_date"])

    orders = orders[
        (orders["order_date"].dt.month == 5) &
        (orders["order_date"].dt.year == 2024)
    ]

    negative_orders = (orders["order_amount"] < 0).sum()
    if negative_orders > 0:
        logging.warning(f"{negative_orders} negative orders ignored")

    orders = orders[orders["order_amount"] >= 0]

    return orders


def aggregate_orders(orders):
    delivered_orders = orders[orders["order_status"] == "DELIVERED"]

    agg = delivered_orders.groupby("customer_id").agg(
        total_orders=("order_id", "count"),
        total_spent=("order_amount", "sum")
    ).reset_index()

    agg["average_order_value"] = (
        agg["total_spent"] / agg["total_orders"]
    )

    return agg