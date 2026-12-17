from cart import Cart
from payment import pay


def main():
    cart = Cart()
    cart.add("P1", 2)
    cart.add("P2", 5)
    print("Subtotal:", cart.subtotal())
    result = pay(cart.subtotal())
    print(f"Payment flow: {result['flow']} | Total: {result['total']}")


if __name__ == "__main__":
    main()
