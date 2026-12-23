# 4.6 lecke: Adatbekérés és típuskonverzió
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Kérdés és válasz ---
name = input("Hogy hívnak? ")
print("Szia,", name)


# --- Az input() mindig szöveget ad ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# age = input("Hány éves vagy? ")
# print(age + 1)


# --- Átalakítás egyik típusból a másikba ---
age = int(input("Hány éves vagy? "))
print("Jövőre", age + 1, "éves leszel.")

age_text = input("Hány éves vagy? ")
age = int(age_text)
print("Tíz év múlva", age + 10, "éves leszel.")


# --- Ha nem szám érkezik ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# age = int(input("Hány éves vagy? "))


# --- Az int() levág, nem kerekít ---
print(int(3.99))
print(round(3.99))
