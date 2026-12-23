# 7.2 lecke: Paraméterek
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
def greet(name):
    print(f"Szia, {name}!")


greet("Anna")
greet("Béla")


# --- Több paraméter: a sorrend számít ---
def introduce(name, city):
    print(f"{name} {city} városában él.")


introduce("Anna", "Szeged")
introduce("Szeged", "Anna")


# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# def introduce(name, city):
#     print(f"{name} {city} városában él.")
#
#
# introduce("Anna")


# --- Név szerint is átadhatod ---
def introduce(name, city):
    print(f"{name} {city} városában él.")


introduce(city="Szeged", name="Anna")


# --- Alapértelmezett érték ---
def order_coffee(size="közepes", sugar=0):
    print(f"Egy {size} kávé, {sugar} cukorral.")


order_coffee()
order_coffee("nagy")
order_coffee(sugar=2)


# --- Csapda: lista mint alapérték ---
def add_item(item, basket=[]):
    basket.append(item)
    print(basket)


add_item("alma")
add_item("körte")


def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    print(basket)


add_item("alma")
add_item("körte")
