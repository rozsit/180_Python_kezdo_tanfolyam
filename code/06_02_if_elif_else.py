# 6.2 lecke: Döntés: if, elif, else
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Ha ---
temperature = 33

if temperature > 30:
    print("Hőség van.")
    print("Igyál sok vizet!")

print("Szép napot!")


# --- Különben ---
age = 16

if age >= 18:
    print("Beléphetsz.")
else:
    print("Csak felnőtteknek.")


# --- Több lehetőség ---
temperature = 24

if temperature > 30:
    print("Hőség van.")
elif temperature > 20:
    print("Kellemes.")
else:
    print("Hűvös van.")


# --- Döntés a döntésben ---
has_ticket = True
age = 15

if has_ticket:
    if age >= 16:
        print("Jó szórakozást!")
    else:
        print("Csak kísérővel.")
else:
    print("Előbb vegyél jegyet!")


# --- Tipikus hibák ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# age = 20
# if age >= 18
#     print("Beléphetsz.")

# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# age = 20
# if age >= 18:
# print("Beléphetsz.")
