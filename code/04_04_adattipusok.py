# 4.4 lecke: Adattípusok
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Hogyan tudod meg egy érték típusát? ---
age = 34
price = 4.99
name = "Anna"
is_student = False
middle_name = None

print(type(age))
print(type(price))
print(type(name))
print(type(is_student))
print(type(middle_name))


# --- Szám vagy szöveg? ---
print(5 + 3)
print("5" + "3")

# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# print("Életkor: " + 34)


# --- Tizedespont, nem vessző ---
print(4.99)
print(4,99)


# --- Nagy számok és pontatlan törtek ---
population = 9_500_000
print(population)

print(0.1 + 0.2)
