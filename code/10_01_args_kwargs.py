# 10.1 lecke: Az *args és a **kwargs
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Egy csillag: *args ---
def add_all(*numbers):
    print(numbers)
    return sum(numbers)


print(add_all(5, 10))
print(add_all(1, 2, 3, 4))
print(add_all())


# --- Két csillag: **kwargs ---
def print_card(**details):
    for key, value in details.items():
        print(f"{key}: {value}")


print_card(name="Anna", city="Szeged", job="kertész")


# --- Együtt a többivel ---
def make_order(customer, *items, express=False, **notes):
    print(f"{customer}: {', '.join(items)}")
    print("Gyors szállítás:", express)
    print("Megjegyzések:", notes)


make_order("Anna", "tej", "kenyér", express=True, floor=3)


# --- Csillag a hívásnál: kicsomagolás ---
def introduce(name, city):
    print(f"{name} {city} városában él.")


person_list = ["Anna", "Szeged"]
person_dict = {"city": "Győr", "name": "Béla"}

introduce(*person_list)
introduce(**person_dict)
print(*[1, 2, 3], sep=" - ")
