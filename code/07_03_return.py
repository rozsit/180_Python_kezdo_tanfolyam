# 7.3 lecke: Eredmény visszaadása: return
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
def add_vat(net_price, rate=27):
    return net_price * (100 + rate) / 100


laptop = add_vat(200_000)
book = add_vat(4000, 5)

print(laptop)
print(laptop + book)


# --- print vagy return? ---
def double_print(number):
    print(number * 2)


def double_return(number):
    return number * 2


first = double_print(5)
second = double_return(5)

print("first:", first)
print("second:", second)


# --- A return azonnal kilép ---
def shipping_fee(total):
    if total > 15000:
        return 0
    return 1490


print(shipping_fee(20000))
print(shipping_fee(5000))


# --- Több érték visszaadása ---
def statistics_of(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


lowest, highest, average = statistics_of([4, 8, 6])
print(lowest, highest, average)


# --- Függvény függvényben hívva ---
def add_vat(net_price, rate=27):
    return net_price * (100 + rate) / 100


def format_price(price):
    return f"{price:_.0f}".replace("_", " ") + " Ft"


print(format_price(add_vat(200_000)))
