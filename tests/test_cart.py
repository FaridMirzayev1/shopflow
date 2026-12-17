import unittest

from cart import Cart
from products import get_product


class TestCart(unittest.TestCase):
    def test_add_and_subtotal(self):
        c = Cart()
        c.add("P1", 2)
        c.add("P2", 5)
        expected = round(get_product("P1")["price"] * 2 + get_product("P2")["price"] * 5, 2)
        self.assertEqual(c.subtotal(), expected)

    def test_remove(self):
        c = Cart()
        c.add("P3")
        c.remove("P3")
        self.assertEqual(c.subtotal(), 0)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            Cart().add("P1", 0)

    def test_unknown_product(self):
        with self.assertRaises(KeyError):
            Cart().add("X9")


if __name__ == "__main__":
    unittest.main()
