# 5.4 lecke: Tuple
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Létrehozás és kiolvasás ---
budapest = (47.4979, 19.0402)

print(budapest[0])
print(len(budapest))


# --- Nem módosítható ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# birth_date = (1992, 5, 17)
# birth_date[0] = 1993


# --- Kicsomagolás ---
birth_date = (1992, 5, 17)
year, month, day = birth_date

print(f"Év: {year}, hónap: {month}, nap: {day}")

left = "alma"
right = "körte"
left, right = right, left

print(left, right)


# --- Egyelemű tuple ---
not_tuple = ("alma")
real_tuple = ("alma",)

print(type(not_tuple))
print(type(real_tuple))


# --- Átalakítás ---
colors = ("piros", "fehér")
color_list = list(colors)
color_list.append("zöld")
colors = tuple(color_list)

print(colors)
