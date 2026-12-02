import sys

import store


results = []


def check(name, condition):
    if condition:
        results.append(True)
        print("PASS -", name)
    else:
        results.append(False)
        print("FAIL -", name)


keys_ok = True
for product in store.products:
    if not ("title" in product and "price" in product and "in_stock" in product):
        keys_ok = False
check("products list has 4 items with title, price, in_stock", len(store.products) == 4 and keys_ok)

cart = []
added = store.add_to_cart(cart, store.products[0])
check("in-stock product is added", added is True and len(cart) == 1)

sold_out = None
for product in store.products:
    if not product["in_stock"]:
        sold_out = product
before = len(cart)
refused = store.add_to_cart(cart, sold_out)
check("sold-out product is refused", refused is False and len(cart) == before)

cart2 = []
store.add_to_cart(cart2, store.products[0])
store.add_to_cart(cart2, store.products[1])
check("cart_total adds up prices", store.cart_total(cart2) == 180)

check("SALE10 takes 10% off", store.apply_discount(180, "SALE10") == 162.0)

check("unknown code leaves total unchanged", store.apply_discount(180, "NOPE") == 180)


print()
if False in results:
    print(str(results.count(False)) + " check(s) failed")
    sys.exit(1)
else:
    print("All " + str(len(results)) + " checks passed")
