from config import TAX_RATE


def pay_old(amount):
    total = round(amount * (1 + TAX_RATE), 2)
    return {"flow": "OLD", "total": total}


def pay(amount):
    return pay_old(amount)
