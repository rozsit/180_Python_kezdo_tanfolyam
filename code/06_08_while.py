# 6.8 lecke: A while ciklus
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
countdown = 3

while countdown > 0:
    print(countdown)
    countdown -= 1

print("Rajt!")


# --- Kérdezd, amíg jó nem lesz ---
age = int(input("Életkor: "))

while age < 0 or age > 120:
    print("Ez nem lehet jó, próbáld újra!")
    age = int(input("Életkor: "))

print("Köszönöm! Életkor:", age)


# --- while True és break ---
shopping = []

while True:
    item = input("Mit vegyünk? (üres: vége) ").strip()
    if not item:
        break
    shopping.append(item)

print("A lista:", ", ".join(shopping))
