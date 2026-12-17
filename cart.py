from products import get_product


class Cart:
    def __init__(self):
        self.items = {}

    def add(self, pid, qty=1):
        if qty <= 0:
            raise ValueError("Quantity must be positive")
        get_product(pid)  # unknown product -> KeyError
        self.items[pid] = self.items.get(pid, 0) + qty

    def remove(self, pid):
        self.items.pop(pid, None)

    def subtotal(self):
        total = sum(get_product(p)["price"] * q for p, q in self.items.items())
        return round(total, 2)
