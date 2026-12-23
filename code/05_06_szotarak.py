# 5.6 lecke: Szótárak (dictionary)
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Létrehozás és kiolvasás ---
phonebook = {
    "Anna": "06301234567",
    "Béla": "06209876543",
    "Cili": "06705551234",
}

print(phonebook["Béla"])


# --- Hozzáadás és módosítás ---
stock = {"alma": 12, "körte": 5}

stock["szilva"] = 30  # új kulcs
stock["alma"] = 10  # meglévő kulcs
stock["körte"] += 3  # növelés

print(stock)


# --- Ha nincs ilyen kulcs ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# stock = {"alma": 12, "körte": 5}
# print(stock["banán"])

stock = {"alma": 12, "körte": 5}

print("alma" in stock)
print(12 in stock)


# --- Egy dolog leírása ---
dog = {
    "name": "Bodri",
    "age": 4,
    "vaccinated": True,
    "toys": ["labda", "kötél"],
}

print(f"{dog['name']} {dog['age']} éves.")
print(dog["toys"][0])
