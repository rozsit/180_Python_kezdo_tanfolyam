# 11.2 lecke: A konstruktor: __init__ és self
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
class Dog:
    """Egy kutya adatai."""

    def __init__(self, name, age):
        self.name = name
        self.age = age


bodri = Dog("Bodri", 4)
morzsa = Dog("Morzsa", 9)

print(bodri.name, bodri.age)
print(morzsa.name, morzsa.age)


# --- Alapértelmezett érték és számolt adat ---
class Order:
    """Egy rendelés egyetlen termékkel."""

    def __init__(self, product, price, quantity=1):
        self.product = product
        self.price = price
        self.quantity = quantity
        self.is_paid = False


order = Order("könyv", 4990)
print(order.product, order.quantity, order.is_paid)


# --- Tipikus hibák ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#
# bodri = Dog("Bodri")
