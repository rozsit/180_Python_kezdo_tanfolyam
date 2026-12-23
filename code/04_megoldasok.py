# 4. fejezet: Megoldások
# Először mindig próbáld meg egyedül! Többféle jó megoldás is létezik.


# --- 4.1 lecke, 1. feladat: Jegy ---
print("======================")
print("Film: Valahol Európában")
print("Sor:", 7, "Szék:", 12)
print("======================")


# --- 4.1 lecke, 2. feladat: Dátum ---
print(2026, 12, 24, sep=".")


# --- 4.1 lecke, 3. feladat: Idézet ---
print('A tábla szövege: "Belépni tilos!"')


# --- 4.2 lecke, 1. feladat: Mozijegy ---
ticket_price = 2500
ticket_count = 3
total = ticket_price * ticket_count
print("Fizetendő:", total, "Ft")


# --- 4.2 lecke, 2. feladat: Kedvenc könyv ---
book_title = "Egri csillagok"
page_count = 560
print("Könyv:", book_title)
print("Oldalszám:", page_count)


# --- 4.2 lecke, 3. feladat: Mit ír ki? ---
a = 5
b = a
a = 10
print(b)
# A válasz: 5.
# A b = a sor a b nevet arra az értékre teszi rá,
# amelyen az a éppen van: az 5-re.
# Amikor az a később átkerül a 10-re, a b ott marad az 5-ön.


# --- 4.3 lecke, 1. feladat: Rendrakás ---
price = 1290
quantity = 2

print("Összesen:", price * quantity)


# --- 4.3 lecke, 2. feladat: A szoba területe ---
# a méreteket méterben adjuk meg
room_length = 4.5
room_width = 3
area = room_length * room_width

print("Terület:", area)


# --- 4.3 lecke, 3. feladat: Melyik fölösleges? ---
# Az a) fölösleges, mert a print(name) sorból is látszik.
# A b) hasznos, mert elmondja, honnan jön a 2-es szám.


# --- 4.4 lecke, 1. feladat: Adatlap ---
dog_name = "Bodri"
dog_age = 4
dog_weight = 12.5
is_vaccinated = True

print(dog_name, dog_age, dog_weight, is_vaccinated)


# --- 4.4 lecke, 2. feladat: Egy autó adatlapja ---
brand = "Suzuki"
year = 2019
fuel_consumption = 5.4
has_winter_tyres = True

print(brand, type(brand))
print(year, type(year))
print(fuel_consumption, type(fuel_consumption))
print(has_winter_tyres, type(has_winter_tyres))


# --- 4.4 lecke, 3. feladat: Mit ír ki? ---
print("2" + "2")  # 22, mert szövegeket fűz össze
print(2 + 2)  # 4, mert számokat ad össze


# --- 4.5 lecke, 1. feladat: Fogyasztás ---
distance = 620
fuel = 40
consumption = fuel / distance * 100

print(round(consumption, 1), "liter / 100 km")


# --- 4.5 lecke, 2. feladat: Futóidő ---
total_seconds = 5025
hours = total_seconds // 3600
remaining = total_seconds % 3600  # ennyi marad az egész órák után
minutes = remaining // 60
seconds = remaining % 60

print(hours, "óra", minutes, "perc", seconds, "másodperc")


# --- 4.5 lecke, 3. feladat: Mit ír ki? ---
print(2 + 3 * 2 ** 2)  # 14: előbb 2 ** 2 = 4, aztán 3 * 4 = 12, végül + 2
print((2 + 3) * 2 ** 2)  # 20: a zárójel miatt 5 * 4


# --- 4.6 lecke, 1. feladat: Átváltó ---
celsius = float(input("Hőmérséklet (°C): "))
fahrenheit = celsius * 1.8 + 32

print(round(fahrenheit, 1), "°F")


# --- 4.6 lecke, 2. feladat: Közös számla ---
total = float(input("Végösszeg (Ft): "))
people = int(input("Hányan vagytok? "))

print("Egy főre jut:", round(total / people), "Ft")


# --- 4.6 lecke, 3. feladat: Keresd a hibát! ---
# Az input() szöveget ad, ezért a + összefűzött. Számmá kell alakítani:
a = int(input("Első szám: "))
b = int(input("Második szám: "))
print(a + b)


# --- 4.7 lecke, 1. feladat: Bankszámla ---
amount = 250_000
rate = 4.5
result = amount + amount * rate / 100

print(f"Egy év múlva: {result:_.0f} Ft")


# --- 4.7 lecke, 2. feladat: Névjegy ---
name = "Kiss Anna"
job = "kertész"
city = "Szeged"

print(f"{name}\n{job}\n{city}")


# --- 4.7 lecke, 3. feladat: Jegyátlag ---
average = (5 + 4 + 4 + 3) / 4
print(f"Az átlagod: {average:.2f}")


# --- 4.8 lecke, 1. feladat: Felhasználónév ---
full_name = input("Teljes név: ")
username = full_name.strip().lower().replace(" ", ".")
print(f"Felhasználónév: {username}")


# --- 4.8 lecke, 2. feladat: Telefonszám ---
phone = "06-30/123-4567"
clean_phone = phone.replace("-", "").replace("/", "")
print(clean_phone)


# --- 4.8 lecke, 3. feladat: Keresd a hibát! ---
# A capitalize() új szöveget ad vissza, ezt el kell tárolni:
name = "béla"
name = name.capitalize()
print(name)


# --- Mini projekt, bővítés: visszajáró ---
total = 3450
paid = int(input("Fizetett összeg (Ft): "))
print(f"Visszajáró: {paid - total} Ft")
