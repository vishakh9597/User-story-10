import os
import logging
import pandas as pd

from loader import load_customers, load_orders
from order_processor import filter_orders, aggregate_orders
from loyalty_engine import classify_loyalty, determine_customer_activity
from reporter import generate_customer_report, generate_summary


# Base directory of project
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
LOG_DIR = os.path.join(BASE_DIR, "logs")

os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, "analytics.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    logging.info("===== Analytics Engine Started =====")
    customers = load_customers(
        os.path.join(DATA_DIR, "customers.csv")
    )
    orders = load_orders(
        os.path.join(DATA_DIR, "orders.csv")
    )
    orders = filter_orders(orders)
    agg = aggregate_orders(orders)
    df = pd.merge(
        customers,
        agg,
        on="customer_id",
        how="left"
    )

    df["total_orders"] = df["total_orders"].fillna(0)
    df["total_spent"] = df["total_spent"].fillna(0)
    df["average_order_value"] = df["average_order_value"].fillna(0)
    df["loyalty_segment"] = df["total_spent"].apply(classify_loyalty)
    df["customer_activity_status"] = df.apply(
        lambda row: determine_customer_activity(
            row["status"],
            row["total_orders"]
        ),
        axis=1
    )

    report_columns = [
        "customer_id",
        "customer_name",
        "total_orders",
        "total_spent",
        "average_order_value",
        "loyalty_segment",
        "customer_activity_status"
    ]

    report_df = df[report_columns]

    generate_customer_report(
        report_df,
        os.path.join(BASE_DIR, "customer_loyalty_report.csv")
    )

    generate_summary(
        report_df,
        os.path.join(BASE_DIR, "analytics_summary.json")
    )

    logging.info("===== Analytics Engine Completed =====")

    print("Processing completed successfully.")


if __name__ == "__main__":
    main()