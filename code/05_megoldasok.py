# 5. fejezet: Megoldások
# Először mindig próbáld meg egyedül! Többféle jó megoldás is létezik.


# --- 5.1 lecke, 1. feladat: Heti kiadás ---
expenses = [3200, 1500, 0, 4800, 2100, 9900, 700]
average = sum(expenses) / len(expenses)

print(f"Összesen: {sum(expenses)} Ft")
print(f"Naponta átlagosan: {average:.0f} Ft")
print(f"A legdrágább nap: {max(expenses)} Ft")


# --- 5.1 lecke, 2. feladat: Csapat ---
team = ["Anna", "Béla", "Cili", "Dani", "Emma"]
print(f"Az első {team[0]}, az utolsó {team[-1]}.")
team[2] = "Csaba"
print(team)


# --- 5.1 lecke, 3. feladat: Mit ír ki? ---
letters = ["a", "b", "c", "d"]
print(letters[1])  # b
print(letters[-2])  # c
print(letters[len(letters) - 1])  # d, vagyis az utolsó elem


# --- 5.2 lecke, 1. feladat: Várólista ---
waiting = ["Anna", "Béla", "Cili"]
waiting.remove("Béla")
waiting.append("Dani")
called = waiting.pop(0)

print("Behívták:", called)
print("Még vár:", waiting)


# --- 5.2 lecke, 2. feladat: Dobogó ---
results = [67, 92, 81, 75, 99]
ranking = sorted(results, reverse=True)
print("Sorrend:", ranking)
print("A legjobb:", ranking[0])
print("Eredeti:", results)


# --- 5.2 lecke, 3. feladat: Keresd a hibát! ---
# A sort() helyben rendez, és None-t ad vissza. Nem kell eltárolni:
numbers = [3, 1, 2]
numbers.sort()
print(numbers)


# --- 5.3 lecke, 1. feladat: Termékkód ---
product_code = "HU-2026-00417"

country = product_code[:2]
year = product_code[3:7]
serial = product_code[-5:]

print(country, year, serial)


# --- 5.3 lecke, 2. feladat: Hét ---
days = ["H", "K", "Sze", "Cs", "P", "Szo", "V"]
print("Munkanapok:", days[:5])
print("Hétvége:", days[5:])


# --- 5.3 lecke, 3. feladat: Mit ír ki? ---
data = [10, 20, 30, 40, 50]
print(data[1:4])  # [20, 30, 40]
print(data[:-1])  # [10, 20, 30, 40], az utolsó kimarad
print(data[::-2])  # [50, 30, 10], hátulról minden második


# --- 5.4 lecke, 1. feladat: Lift ---
trip = ("A lift", 7, 2)
name, start, end = trip

print(f"{name} {abs(end - start)} emeletet tett meg.")


# --- 5.4 lecke, 2. feladat: Szín ---
orange = (255, 165, 0)
red, green, blue = orange
print(f"Piros: {red}, zöld: {green}, kék: {blue}")


# --- 5.4 lecke, 3. feladat: Lista vagy tuple? ---
# a) tuple: a hónapok nevei nem változnak
# b) lista: a kosárba teszünk és kiveszünk belőle
# c) tuple: két összetartozó, állandó adat


# --- 5.5 lecke, 1. feladat: Ki hiányzik? ---
invited = {"Anna", "Béla", "Cili", "Dani"}
arrived = {"Anna", "Dani", "Emma"}

print("Nem jött el:", sorted(invited - arrived))
print("Hívatlan:", sorted(arrived - invited))


# --- 5.5 lecke, 2. feladat: Hány különböző betű? ---
word = input("Szó: ")
print(len(set(word.lower())), "különböző betű")


# --- 5.5 lecke, 3. feladat: Közös hozzávalók ---
pancake = {"liszt", "tojás", "tej", "olaj"}
omelette = {"tojás", "olaj", "só"}
print("Mindkettőhöz kell:", sorted(pancake & omelette))
print("Bevásárlólista:", sorted(pancake | omelette))


# --- 5.6 lecke, 1. feladat: Raktár ---
stock = {"alma": 12, "körte": 5}
stock["alma"] -= 4
stock["banán"] = 20

print(stock)
print(len(stock), "féle áru van.")


# --- 5.6 lecke, 2. feladat: Könyv ---
book = {
    "title": "Egri csillagok",
    "author": "Gárdonyi Géza",
    "pages": 560,
    "finished": False,
}
book["finished"] = True
print(f"{book['author']}: {book['title']}")


# --- 5.6 lecke, 3. feladat: Fordító ---
dictionary = {
    "alma": "apple",
    "kutya": "dog",
    "ház": "house",
    "víz": "water",
    "könyv": "book",
}
word = input("Magyar szó: ").strip().lower()
print(dictionary[word])


# --- 5.7 lecke, 1. feladat: Pizzarendelés ---
menu = {"margherita": 2490, "sonkás": 2890, "gombás": 2690}

choice = input("Melyik pizzát kéred? ").strip().lower()
price = menu.get(choice, 0)

print(f"Ár: {price} Ft")


# --- 5.7 lecke, 2. feladat: Átlagár ---
menu = {"margherita": 2490, "sonkás": 2890, "gombás": 2690}
prices = menu.values()
print(f"Átlagár: {sum(prices) / len(prices):.0f} Ft")
print(f"Legolcsóbb: {min(prices)} Ft")


# --- 5.7 lecke, 3. feladat: Kiárusítás ---
old_price = menu.pop("gombás")
print(f"A gombás ára {old_price} Ft volt.")
print(sorted(menu))


# --- 5.8 lecke, 2. feladat: Válassz! ---
# a) halmaz: nincs ismétlődés, a sorrend mindegy (a tuple is jó válasz)
# b) lista: sorrendben jönnek, és egyre több lesz
# c) szótár: az irányítószám alapján keresünk


# --- 5.8 lecke, 3. feladat: Tisztítás ---
emails = ["b@x.hu", "a@x.hu", "b@x.hu"]
print(sorted(set(emails)))
