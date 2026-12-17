PRODUCTS = {
    "P1": {"name": "Notebook", "price": 12.50},
    "P2": {"name": "Pen", "price": 1.20},
    "P3": {"name": "Backpack", "price": 45.00},
}


def get_product(pid):
    if pid not in PRODUCTS:
        raise KeyError(f"Unknown product: {pid}")
    return PRODUCTS[pid]
