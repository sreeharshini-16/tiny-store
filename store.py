products = [
    {"title": "Notebook", "price": 60, "in_stock": True},
    {"title": "Pen Pack", "price": 120, "in_stock": True},
    {"title": "Pouch", "price": 379, "in_stock": True},
    {"title": "Desk Lamp", "price": 800, "in_stock": False},
]


def add_to_cart(cart, product):
    if not product["in_stock"]:
        return False
    cart.append(product)
    return True


def cart_total(cart):
    total = 0
    for product in cart:
        total = total + product["price"]
    return total


def apply_discount(total, code):
    if code == "SALE10":
        return round(total * 0.9, 2)
    return total
