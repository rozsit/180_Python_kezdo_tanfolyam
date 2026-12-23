# 6.3 lecke: Összetett feltételek: and, or, not
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
age = 20
has_licence = True
day = "szombat"

if age >= 17 and has_licence:
    print("Vezethetsz.")

if day == "szombat" or day == "vasárnap":
    print("Hétvége van!")

if not has_licence:
    print("Előbb szerezz jogosítványt!")


# --- Sorrend és zárójel ---
is_member = True
is_student = False
has_ticket = False

print(is_member or is_student and has_ticket)
print((is_member or is_student) and has_ticket)


# --- A leghíresebb csapda ---
color = "zöld"

if color == "piros" or "kék":
    print("Piros vagy kék.")

color = "zöld"

print(color == "piros" or color == "kék")
print(color in ["piros", "kék"])


# --- Mi számít igaznak? ---
shopping = []

if shopping:
    print("Van mit venni.")
else:
    print("Üres a lista.")
