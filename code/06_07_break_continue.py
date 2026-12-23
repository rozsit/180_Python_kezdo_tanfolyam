# 6.7 lecke: break és continue
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- break: megvan, mehetünk ---
pockets = ["zsebkendő", "aprópénz", "kulcs", "számla"]

for item in pockets:
    print("Megnézem:", item)
    if item == "kulcs":
        print("Megvan!")
        break


# --- continue: ezt hagyjuk ki ---
amounts = [1200, -50, 800, 0, 450]
total = 0

for amount in amounts:
    if amount <= 0:
        continue  # hibás adat, kihagyjuk
    total += amount

print("Érvényes összeg:", total)


# --- És ha nem találtuk meg? ---
names = ["Anna", "Béla", "Cili"]
found = False

for name in names:
    if name == "Dani":
        found = True
        break

print("Megvan." if found else "Nincs a listán.")
