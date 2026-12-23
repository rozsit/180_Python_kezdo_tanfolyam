# 6.1 lecke: Összehasonlítás: igaz vagy hamis?
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
age = 20

print(age >= 18)
print(age == 18)

is_adult = age >= 18
print(is_adult)


# --- Szövegek összehasonlítása ---
print("alma" == "Alma")
print("alma" == "Alma".lower())
print("alma" < "banán")


# --- Tartomány vizsgálata ---
score = 72
print(0 <= score <= 100)


# --- Páros vagy páratlan? ---
number = 14
print(number % 2 == 0)
