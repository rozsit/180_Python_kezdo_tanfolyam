# 8.1 lecke: Hibaüzenetek és hibakeresés
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Ha nincs hibaüzenet, de rossz az eredmény ---
prices = [100, 250, 400]
total = 0

for price in prices:
    total = price  # itt van a hiba, += kellene
    print(f"{price=} {total=}")
