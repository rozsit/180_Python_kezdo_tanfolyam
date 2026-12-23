# 6. fejezet: Megoldások
# Először mindig próbáld meg egyedül! Többféle jó megoldás is létezik.

import random  # az utolsó megoldáshoz kell


# --- 6.1 lecke, 1. feladat: Belefér a kosárba? ---
money = 5000
basket = 4350

print("Elég a pénz:", money >= basket)
print("Marad 1000 Ft:", money - basket >= 1000)


# --- 6.1 lecke, 2. feladat: Jelszóhossz ---
password = input("Jelszó: ")
print("Elég hosszú:", len(password) >= 8)


# --- 6.1 lecke, 3. feladat: Mit ír ki? ---
x = 7
print(x > 7)  # False
print(x >= 7)  # True
print(x != 8)  # True
print(1 < x < 5)  # False


# --- 6.2 lecke, 1. feladat: Osztályzat ---
score = int(input("Pontszám: "))

if score >= 85:
    grade = 5
elif score >= 70:
    grade = 4
elif score >= 55:
    grade = 3
elif score >= 40:
    grade = 2
else:
    grade = 1

print(f"Jegy: {grade}")


# --- 6.2 lecke, 2. feladat: Páros vagy páratlan? ---
number = int(input("Szám: "))

if number % 2 == 0:
    print("Páros.")
else:
    print("Páratlan.")


# --- 6.2 lecke, 3. feladat: Szállítás ---
basket = int(input("Kosár értéke (Ft): "))

if basket > 15000:
    delivery = 0
else:
    delivery = 1490

print(f"Fizetendő: {basket + delivery} Ft")


# --- 6.3 lecke, 1. feladat: Hitelbírálat ---
age = 35
has_job = False
has_guarantor = True

if 18 <= age <= 70 and (has_job or has_guarantor):
    print("Jóváhagyva.")
else:
    print("Elutasítva.")


# --- 6.3 lecke, 2. feladat: Szökőév ---
year = int(input("Év: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Szökőév.")
else:
    print("Nem szökőév.")


# --- 6.3 lecke, 3. feladat: Bejelentkezés ---
username = input("Felhasználónév: ")
password = input("Jelszó: ")

if username == "admin" and password == "python123":
    print("Üdvözlünk!")
else:
    print("Hibás név vagy jelszó.")

# Igazi programban a jelszót soha ne írd bele a kódba!


# --- 6.4 lecke, 1. feladat: Kedvezmény ---
is_member = True
price = 8000
discount = 10 if is_member else 0

print(f"Fizetendő: {price * (100 - discount) / 100:.0f} Ft")


# --- 6.4 lecke, 2. feladat: Nagyobb szám ---
a = int(input("Első szám: "))
b = int(input("Második szám: "))
print("A nagyobb:", a if a > b else b)


# --- 6.4 lecke, 3. feladat: Alakítsd át! ---
stock = 3
status = "raktáron" if stock > 0 else "elfogyott"
print(status)


# --- 6.5 lecke, 1. feladat: Számológép ---
a = float(input("Első szám: "))
operator = input("Művelet (+ - * /): ")
b = float(input("Második szám: "))

match operator:
    case "+":
        result = a + b
    case "-":
        result = a - b
    case "*":
        result = a * b
    case "/":
        result = a / b if b != 0 else "nullával nem osztunk"
    case _:
        result = "ismeretlen művelet"

print("Eredmény:", result)


# --- 6.5 lecke, 2. feladat: Évszak ---
month = int(input("Hónap (1-12): "))

match month:
    case 12 | 1 | 2:
        print("Tél")
    case 3 | 4 | 5:
        print("Tavasz")
    case 6 | 7 | 8:
        print("Nyár")
    case 9 | 10 | 11:
        print("Ősz")
    case _:
        print("Nincs ilyen hónap.")


# --- 6.5 lecke, 3. feladat: Jelzőlámpa ---
light = input("A lámpa színe: ").strip().lower()

match light:
    case "piros":
        print("Állj!")
    case "sárga":
        print("Készülj!")
    case "zöld":
        print("Indulhatsz.")
    case _:
        print("Ilyen szín nincs a lámpán.")


# --- 6.6 lecke, 1. feladat: Átlag feletti napok ---
temperatures = [18, 21, 25, 19, 27, 24, 20]
average = sum(temperatures) / len(temperatures)

print(f"Átlag: {average:.1f} fok")

for day, temperature in enumerate(temperatures, start=1):
    if temperature > average:
        print(f"{day}. nap: {temperature} fok")


# --- 6.6 lecke, 2. feladat: Magánhangzók ---
word = input("Szó: ").lower()
vowel_count = 0

for letter in word:
    if letter in "aáeéiíoóöőuúüű":
        vowel_count += 1

print(vowel_count, "magánhangzó")


# --- 6.6 lecke, 3. feladat: FizzBuzz ---
# A legszigorúbb feltétel (mindkettővel osztható) kerül előre!
for number in range(1, 16):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)


# --- 6.7 lecke, 1. feladat: Az első olcsó termék ---
products = {"kávé": 2490, "tea": 1190, "keksz": 690, "csoki": 590}

for name, price in products.items():
    if price < 1000:
        print(f"Az első olcsó termék: {name} ({price} Ft)")
        break


# --- 6.7 lecke, 2. feladat: Csak a páratlanok ---
for number in range(1, 21):
    if number % 2 == 0:
        continue
    print(number, end=" ")

print()


# --- 6.7 lecke, 3. feladat: Tele a doboz ---
packages = [4, 7, 3, 9, 2]
weight = 0

for package in packages:
    if weight + package > 20:
        break
    weight += package

print(weight, "kg került a dobozba.")


# --- 6.8 lecke, 1. feladat: Megtakarítás ---
savings = 200_000
goal = 500_000
months = 0

while savings < goal:
    savings += 35_000
    months += 1

print(f"{months} hónap múlva {savings} Ft lesz.")


# --- 6.8 lecke, 2. feladat: PIN-kód ---
attempts = 0
unlocked = False

while attempts < 3 and not unlocked:
    pin = input("PIN: ")
    attempts += 1
    if pin == "1234":
        unlocked = True

print("Belépve" if unlocked else "Kártya letiltva")


# --- 6.8 lecke, 3. feladat: Összeadó ---
total = 0

while True:
    number = int(input("Szám (0: vége): "))
    if number == 0:
        break
    total += number

print("Összeg:", total)


# --- 6.9 lecke, 1. feladat: Áfás árak ---
net_prices = [1000, 2500, 400]
gross_prices = [round(price * 1.27) for price in net_prices]

print(gross_prices)


# --- 6.9 lecke, 2. feladat: Hosszú szavak ---
sentence = "a programozás türelmet és gyakorlást igényel"
long_words = [word for word in sentence.split() if len(word) > 5]
print(long_words)


# --- 6.9 lecke, 3. feladat: Rövidítsd! ---
numbers = [3, -1, 8, -5]
positives = [number for number in numbers if number > 0]
print(positives)


# --- 6.10 lecke: a játék nehézségi szinttel és a tippek listájával ---
level = input("Szint (k = könnyű, n = nehéz): ").strip().lower()

match level:
    case "k":
        max_attempts = 10
    case "n":
        max_attempts = 5
    case _:
        max_attempts = 7

secret = random.randint(1, 100)
guesses = []

while len(guesses) < max_attempts and secret not in guesses:
    guess = int(input(f"{len(guesses) + 1}. tipp: "))
    guesses.append(guess)
    if guess < secret:
        print("Nagyobbra gondoltam.")
    elif guess > secret:
        print("Kisebbre gondoltam.")

print("Eltaláltad!" if secret in guesses else f"A szám: {secret}")
print("Tippjeid:", guesses)
