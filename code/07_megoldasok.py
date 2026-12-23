# 7. fejezet: Megoldások
# Először mindig próbáld meg egyedül! Többféle jó megoldás is létezik.

import math
import os
import random
from datetime import date


# --- 7.1 lecke, 1. feladat: Blokk fejléce ---
def print_header():
    print("-" * 24)
    print("Sarki Kisbolt")
    print("-" * 24)


print_header()


# --- 7.1 lecke, 2. feladat: Visszaszámlálás ---
def count_down():
    for number in range(5, 0, -1):
        print(number)
    print("Rajt!")


count_down()


# --- 7.1 lecke, 3. feladat: Menü ---
def print_menu():
    options = ["Új tétel", "Lista", "Kilépés"]
    for index, option in enumerate(options, start=1):
        print(f"{index}. {option}")


print_menu()


# --- 7.2 lecke, 1. feladat: Vonalhúzó ---
def print_line(length=20, character="-"):
    print(character * length)


print_line()
print_line(10)
print_line(character="=")


# --- 7.2 lecke, 2. feladat: Szorzótábla ---
def print_table(number, limit=10):
    for multiplier in range(1, limit + 1):
        print(f"{multiplier} x {number} = {multiplier * number}")


print_table(7, limit=3)


# --- 7.2 lecke, 3. feladat: Mi lesz a kimenet? ---
def f(a, b=5):
    print(a + b)


f(1)  # 6, mert b alapértéke 5
f(1, 2)  # 3
f(b=1, a=2)  # 3


# --- 7.3 lecke, 1. feladat: Páros-e? ---
def is_even(number):
    return number % 2 == 0


numbers = [3, 8, 5, 12, 7]
print([number for number in numbers if is_even(number)])


# --- 7.3 lecke, 2. feladat: Átváltó ---
def to_fahrenheit(celsius):
    return celsius * 1.8 + 32


def to_celsius(fahrenheit):
    return (fahrenheit - 32) / 1.8


print(to_fahrenheit(25))
print(to_celsius(to_fahrenheit(25)))


# --- 7.3 lecke, 3. feladat: Leghosszabb szó ---
def longest_word(sentence):
    longest = ""
    for word in sentence.split():
        if len(word) > len(longest):
            longest = word
    return longest


print(longest_word("a türelem rózsát terem"))


# --- 7.4 lecke, 1. feladat: Mit ír ki? ---
x = 10


def test(x):
    x = x + 5
    return x


print(test(1))
print(x)


# --- 7.4 lecke, 2. feladat: Tedd rendbe! ---
def deposit(balance, amount):
    return balance + amount


balance = 1000
balance = deposit(balance, 500)
print(balance)


# --- 7.4 lecke, 3. feladat: Magyarázd el! ---
# Mert a result lokális változó: a függvény végén megszűnik.
# A függvénynek return-nel kell visszaadnia, a hívónak pedig eltárolnia.


# --- 7.5 lecke, 1. feladat: Címkézd fel! ---
def average(numbers: list[float]) -> float | None:
    """Visszaadja a számok átlagát, üres listánál None-t."""
    return sum(numbers) / len(numbers) if numbers else None


print(average([4, 5, 6]))
print(average([]))


# --- 7.5 lecke, 2. feladat: Mit árul el? ---
# Egy egész számú azonosítót és egy szövegekből álló listát vár.
# Szöveget ad vissza, vagy None-t, ha valószínűleg nincs találat.


# --- 7.5 lecke, 3. feladat: Üdvözlő ---
def make_greeting(name: str, part_of_day: str = "napot") -> str:
    """Összeállít egy üdvözlő mondatot."""
    return f"Jó {part_of_day}, {name}!"


print(make_greeting("Anna"))
print(make_greeting("Béla", "estét"))


# --- 7.6 lecke, 1. feladat: Legdrágább nap ---
expenses = {"hétfő": 3200, "kedd": 9900, "szerda": 1500}

day, amount = max(expenses.items(), key=lambda item: item[1])
print(f"{day}: {amount} Ft")


# --- 7.6 lecke, 2. feladat: Névsor ---
names = ["Nagy Béla", "Kiss Zoé", "Kiss Anna"]
print(sorted(names))
# Nem kell lambda: magyarul a vezetéknév áll elöl, így a sima ABC-rend jó.


# --- 7.6 lecke, 3. feladat: Életkor ---
people = [
    {"name": "Anna", "age": 34},
    {"name": "Béla", "age": 61},
    {"name": "Cili", "age": 28},
]

for person in sorted(people, key=lambda p: p["age"], reverse=True):
    print(person["name"], person["age"])


# --- 7.7 lecke, 1. feladat: Kör ---
def circle_area(radius):
    return math.pi * radius ** 2


print(f"{circle_area(3):.2f}")


# --- 7.7 lecke, 2. feladat: Sorsolás ---
names = ["Anna", "Béla", "Cili", "Dani", "Emma"]
winner, *reserves = random.sample(names, 3)
print("Nyertes:", winner)
print("Pótnyertesek:", reserves)
# A csillag jelentése: minden további elem kerüljön ebbe a listába.


# --- 7.7 lecke, 3. feladat: Saját modul ---
# converters.py tartalma: a to_fahrenheit() és a to_celsius() függvény.
# A másik fájlban:
#
# import converters
#
# print(converters.to_fahrenheit(25))


# --- 7.8 lecke, 1. feladat: Hány napos vagy? ---
birthday = date(1992, 5, 17)
print((date.today() - birthday).days, "nap")


# --- 7.8 lecke, 2. feladat: Standard vagy külső? ---
# Külső, tehát pip kell hozzá: b) pandas és d) rich.
# A json, a math és az os a standard könyvtár része.


# --- 7.8 lecke, 3. feladat: Fájlszámláló ---
def count_files(extension: str) -> int:
    """Megszámolja az adott végződésű fájlokat az aktuális mappában."""
    return len([name for name in os.listdir() if name.endswith(extension)])


print(count_files(".py"), "Python-fájl")
