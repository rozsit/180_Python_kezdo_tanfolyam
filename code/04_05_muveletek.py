# 4.5 lecke: Műveletek
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Az osztás mindig törtet ad ---
print(10 / 4)
print(10 / 5)


# --- Egész osztás és maradék ---
candies = 17
children = 5

print(candies // children)  # ennyi jut egy gyereknek
print(candies % children)  # ennyi marad

minutes = 135
print(minutes // 60, "óra", minutes % 60, "perc")


# --- Mi az elsőbbség? ---
print(2 + 3 * 4)
print((2 + 3) * 4)


# --- Rövidített írásmód ---
points = 10
points += 5  # ugyanaz, mint: points = points + 5
points -= 2  # ugyanaz, mint: points = points - 2
print(points)


# --- Hasznos beépített függvények ---
print(round(3.14159, 2))  # kerekítés két tizedesre
print(abs(-7))  # abszolút érték
print(min(4, 9, 2))  # a legkisebb
print(max(4, 9, 2))  # a legnagyobb


# --- Műveletek szövegekkel ---
print("Hó" + "ember")
print("-" * 20)


# --- Tipikus hiba ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# print(100 / 0)
