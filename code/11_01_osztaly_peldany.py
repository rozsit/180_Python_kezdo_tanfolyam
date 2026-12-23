# 11.1 lecke: Osztály és példány
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

import datetime


# --- Már régóta használod őket ---
name = "Anna"

print(type(name))
print(name.upper())


# --- Az első saját osztályod ---
class Dog:
    """Egy kutya adatai."""


bodri = Dog()
bodri.name = "Bodri"
bodri.age = 4

morzsa = Dog()
morzsa.name = "Morzsa"
morzsa.age = 9

print(bodri.name, bodri.age)
print(morzsa.name, morzsa.age)


# --- Mi van a pont előtt? ---
birthday = datetime.date(1992, 5, 17)
print(birthday.isoformat())
