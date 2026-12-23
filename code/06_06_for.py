# 6.6 lecke: A for ciklus
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
guests = ["Anna", "Béla", "Cili"]

for guest in guests:
    print(f"Kedves {guest}, várunk szombaton!")

print("Kész.")


# --- Ismétlés adott számszor: range() ---
for number in range(5):
    print(number, end=" ")

print()

for number in range(1, 6):
    print(number, end=" ")

print()

for number in range(10, 0, -3):
    print(number, end=" ")

print()


# --- Gyűjtés ciklussal ---
prices = [890, 450, 1290, 320]
expensive = []
total = 0

for price in prices:
    total += price
    if price > 500:
        expensive.append(price)

print("Összesen:", total)
print("500 Ft felett:", expensive)


# --- Sorszám is kell: enumerate() ---
tasks = ["mosás", "főzés", "tanulás"]

for index, task in enumerate(tasks, start=1):
    print(f"{index}. {task}")


# --- Szótár bejárása ---
stock = {"alma": 12, "körte": 0, "szilva": 30}

for name, quantity in stock.items():
    status = "raktáron" if quantity > 0 else "elfogyott"
    print(f"{name:<8}{quantity:>3} db  {status}")


# --- Ciklus a ciklusban ---
for row in range(1, 4):
    for column in range(1, 6):
        print(f"{row * column:>4}", end="")
    print()
