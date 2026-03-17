import unittest
import pandas as pd
import sys
import os

# allow importing from src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from order_processor import filter_orders, aggregate_orders


class TestOrderProcessor(unittest.TestCase):

    def test_customer_order_aggregation(self):

        data = {
            "order_id": [1, 2],
            "customer_id": ["C1", "C1"],
            "order_date": ["2024-05-10", "2024-05-15"],
            "order_amount": [1000, 2000],
            "order_status": ["DELIVERED", "DELIVERED"]
        }

        df = pd.DataFrame(data)

        filtered = filter_orders(df)
        result = aggregate_orders(filtered)

        self.assertEqual(result.iloc[0]["total_orders"], 2)
        self.assertEqual(result.iloc[0]["total_spent"], 3000)

    def test_invalid_order_date_ignored(self):

        data = {
            "order_id": [1],
            "customer_id": ["C1"],
            "order_date": ["invalid_date"],
            "order_amount": [1000],
            "order_status": ["DELIVERED"]
        }

        df = pd.DataFrame(data)

        filtered = filter_orders(df)

        self.assertEqual(len(filtered), 0)

    def test_negative_order_amount_ignored(self):

        data = {
            "order_id": [1],
            "customer_id": ["C1"],
            "order_date": ["2024-05-10"],
            "order_amount": [-500],
            "order_status": ["DELIVERED"]
        }

        df = pd.DataFrame(data)

        filtered = filter_orders(df)

        self.assertEqual(len(filtered), 0)


if __name__ == "__main__":
    unittest.main()