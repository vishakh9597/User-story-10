import json
import logging


def generate_customer_report(df, path):
   

    df.to_csv(path, index=False)
    logging.info("Customer loyalty report generated")


def generate_summary(df, path):
    summary = {

        "total_customers": len(df),

        "active_customers":
        len(df[df["customer_activity_status"] == "ACTIVE_CUSTOMER"]),

        "inactive_customers":
        len(df[df["customer_activity_status"] == "INACTIVE_CUSTOMER"]),

        "platinum_customers":
        len(df[df["loyalty_segment"] == "PLATINUM"]),

        "gold_customers":
        len(df[df["loyalty_segment"] == "GOLD"]),

        "silver_customers":
        len(df[df["loyalty_segment"] == "SILVER"]),

        "bronze_customers":
        len(df[df["loyalty_segment"] == "BRONZE"]),

        "total_revenue":
        float(df["total_spent"].sum())
    }

    with open(path, "w") as f:
        json.dump(summary, f, indent=4)

    logging.info("Analytics summary generated")