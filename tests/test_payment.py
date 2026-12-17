import unittest

from payment import pay, pay_old


class TestPayment(unittest.TestCase):
    def test_pay_old_adds_tax(self):
        self.assertEqual(pay_old(100)["total"], 118.0)

    def test_pay_returns_known_flow(self):
        self.assertIn(pay(100)["flow"], ("OLD", "NEW"))


if __name__ == "__main__":
    unittest.main()
