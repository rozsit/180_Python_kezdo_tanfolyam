# 5.7 lecke: Szótár metódusok
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Biztonságos keresés: get() ---
stock = {"alma": 12, "körte": 5}

print(stock.get("alma"))
print(stock.get("banán"))
print(stock.get("banán", 0))


# --- Kulcsok, értékek, párok ---
stock = {"alma": 12, "körte": 5, "szilva": 30}

print(list(stock.keys()))
print(list(stock.values()))
print(list(stock.items()))
print("Összesen:", sum(stock.values()), "db")


# --- Törlés ---
stock = {"alma": 12, "körte": 5, "szilva": 30}

removed = stock.pop("körte")  # kiveszi, és visszaadja az értéket
print(removed)

del stock["alma"]
print(stock)


# --- Összefésülés ---
settings = {"color": "kék", "size": 12}
settings.update({"size": 14, "bold": True})

print(settings)


# --- Szótárak listában ---
employees = [
    {"name": "Anna", "city": "Szeged"},
    {"name": "Béla", "city": "Győr"},
]

print(employees[1]["name"])
print(len(employees), "munkatárs")
