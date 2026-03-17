import unittest
import sys
import os

# allow importing src modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from loyalty_engine import classify_loyalty, determine_customer_activity


class TestLoyaltyEngine(unittest.TestCase):

    def test_platinum_customer_classification(self):

        result = classify_loyalty(15000)
        self.assertEqual(result, "PLATINUM")

    def test_gold_customer_classification(self):

        result = classify_loyalty(7000)
        self.assertEqual(result, "GOLD")

    def test_silver_customer_classification(self):

        result = classify_loyalty(2000)
        self.assertEqual(result, "SILVER")

    def test_bronze_customer_classification(self):

        result = classify_loyalty(500)
        self.assertEqual(result, "BRONZE")

    def test_active_customer_with_orders(self):

        result = determine_customer_activity("ACTIVE", 3)
        self.assertEqual(result, "ACTIVE_CUSTOMER")

    def test_active_customer_without_orders(self):

        result = determine_customer_activity("ACTIVE", 0)
        self.assertEqual(result, "INACTIVE_CUSTOMER")

    def test_inactive_customer_status(self):

        result = determine_customer_activity("INACTIVE", 5)
        self.assertEqual(result, "INACTIVE_CUSTOMER")


if __name__ == "__main__":
    unittest.main()