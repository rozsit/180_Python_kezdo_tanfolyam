# 6.9 lecke: List comprehension
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
prices = [100, 250, 400]
doubled = []

for price in prices:
    doubled.append(price * 2)

print(doubled)

prices = [100, 250, 400]
doubled = [price * 2 for price in prices]

print(doubled)


# --- Szűréssel ---
scores = [45, 82, 67, 91, 38]
passed = [score for score in scores if score >= 50]

print(passed)


# --- Átalakítás és szűrés együtt ---
raw_names = ["  anna", "", "BÉLA ", "cili"]
names = [name.strip().title() for name in raw_names if name.strip()]

print(names)


# --- Szótár és halmaz is lehet ---
words = ["alma", "körte", "alma"]

print({word: len(word) for word in words})
print(sorted({len(word) for word in words}))
