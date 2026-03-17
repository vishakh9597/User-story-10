import pandas as pd
import logging

def load_customers(path):
    try:
        customers = pd.read_csv(path)
        logging.info(f"Customers loaded: {len(customers)} records")
        return customers
    except Exception as e:
        logging.error(f"Failed to load customers: {e}")
        raise


def load_orders(path):
    try:
        orders = pd.read_csv(path)
        logging.info(f"Orders loaded: {len(orders)} records")
        return orders
    except Exception as e:
        logging.error(f"Failed to load orders: {e}")
        raise