# 4.7 lecke: Szövegek és f-string
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- A szöveg hossza ---
city = "Hajdúszoboszló"
print(len(city))
print(len("Jó nap"))


# --- Az f-string ---
name = "Anna"
age = 34

print(f"{name} most {age} éves.")

price = 1290
quantity = 3
print(f"{quantity} db ára {price * quantity} Ft.")


# --- Számok szép formában ---
average = 4.66666
population = 9500000
share = 0.375

print(f"Átlag: {average:.2f}")
print(f"Lakosság: {population:_}")
print(f"Arány: {share:.1%}")


# --- Oszlopok igazítása ---
print(f"{'Tétel':<12}{'Ár':>8}")
print(f"{'Kenyér':<12}{890:>8}")
print(f"{'Narancslé':<12}{1150:>8}")


# --- Többsoros szöveg ---
message = """Kedves Anna!

Várunk szombaton 18 órakor.
Üdv, Béla"""

print(message)


# --- Különleges karakterek ---
print("Első sor\nMásodik sor")

print("C:\new_folder")
print(r"C:\new_folder")
