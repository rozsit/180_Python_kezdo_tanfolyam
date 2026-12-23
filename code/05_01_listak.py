# 5.1 lecke: Listák
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Lista létrehozása ---
fruits = ["alma", "körte", "szilva", "barack", "dió"]

print(fruits)
print(len(fruits))


# --- Egy elem kiolvasása ---
fruits = ["alma", "körte", "szilva", "barack", "dió"]

print(fruits[0])
print(fruits[2])
print(fruits[-1])


# --- Ha nincs olyan elem ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# fruits = ["alma", "körte", "szilva"]
# print(fruits[3])


# --- Elem módosítása ---
fruits = ["alma", "körte", "szilva"]
fruits[1] = "banán"
print(fruits)


# --- Benne van? ---
fruits = ["alma", "körte", "szilva"]

print("alma" in fruits)
print("eper" in fruits)


# --- Számok a listában ---
temperatures = [21, 24, 19, 27, 25]

print("Legmelegebb:", max(temperatures))
print("Leghidegebb:", min(temperatures))
print("Átlag:", sum(temperatures) / len(temperatures))
