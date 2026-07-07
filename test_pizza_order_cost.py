import unittest

from pizza_order_cost import calculate_total_cost, get_base_price, get_delivery_cost


class PizzaOrderCostTests(unittest.TestCase):
    def test_small_pizza_total_within_five_miles(self):
        total_cost = calculate_total_cost("small", 2, 4)

        self.assertEqual(total_cost, 12.00)

    def test_large_pizza_total_beyond_five_miles(self):
        total_cost = calculate_total_cost("large", 3, 8)

        self.assertEqual(total_cost, 20.00)

    def test_base_price_for_large_pizza(self):
        self.assertEqual(get_base_price("large"), 12.00)

    def test_delivery_cost_after_five_miles(self):
        self.assertEqual(get_delivery_cost(7), 4.00)

    def test_invalid_pizza_size_raises_error(self):
        with self.assertRaises(ValueError):
            calculate_total_cost("medium", 1, 3)


if __name__ == "__main__":
    unittest.main()