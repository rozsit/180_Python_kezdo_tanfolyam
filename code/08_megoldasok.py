# 8. fejezet: Megoldások
# Először mindig próbáld meg egyedül! Többféle jó megoldás is létezik.

import csv
import json
from datetime import date
from pathlib import Path


# --- 8.1 lecke, 1. feladat: Nyomozás ---
a = "2"
b = "3"
print(f"{a=} {b=}")
print(a + b)


# --- 8.1 lecke, 2. feladat: Melyik hiba? ---
# a) IndexError  b) AttributeError  c) ValueError  d) KeyError


# --- 8.1 lecke, 3. feladat: Csendes hiba ---
# Fölösleges a végén a - 1. A helyes átlag:
numbers = [3, 4, 5]
print(sum(numbers) / len(numbers))


# --- 8.2 lecke, 1. feladat: Biztonságos ár ---
def parse_price(text):
    try:
        return float(text.replace(",", "."))
    except ValueError:
        return None


print(parse_price("4,99"))
print(parse_price("ingyen"))


# --- 8.2 lecke, 2. feladat: Biztonságos átlag ---
def average_if(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


def average_try(numbers):
    try:
        return sum(numbers) / len(numbers)
    except ZeroDivisionError:
        return None


print(average_if([]), average_try([]))
# Itt az if a szebb, mert előre könnyen ellenőrizhető.


# --- 8.2 lecke, 3. feladat: PIN beállítása ---
def check_pin(pin):
    if len(pin) != 4 or not pin.isdigit():
        raise ValueError("A PIN pontosan négy számjegy.")
    return pin


try:
    check_pin("12a4")
except ValueError as error:
    print(error)


# --- 8.3 lecke, 1. feladat: Napló ---
DIARY_PATH = Path(__file__).parent / "diary.txt"

entry = input("Mi történt ma? ")

with open(DIARY_PATH, "a", encoding="utf-8") as file:
    file.write(f"{date.today()}: {entry}\n")

print("Bejegyezve.")


# --- 8.3 lecke, 2. feladat: Számláló ---
def count_file(path):
    line_count = 0
    word_count = 0
    with open(path, encoding="utf-8") as file:
        for line in file:
            line_count += 1
            word_count += len(line.split())
    return line_count, word_count


print(count_file(DIARY_PATH))


# --- 8.3 lecke, 3. feladat: Keresés ---
word = input("Keresett szó: ").lower()

with open(DIARY_PATH, encoding="utf-8") as file:
    for line in file:
        if word in line.lower():
            print(line.strip())


# --- 8.4 lecke, 1. feladat: Fájltípusok ---
counts = {}

for path in Path(__file__).parent.iterdir():
    if path.is_file():
        counts[path.suffix] = counts.get(path.suffix, 0) + 1

for suffix, count in sorted(counts.items()):
    print(suffix, count)


# --- 8.4 lecke, 2. feladat: Biztonsági másolat ---
def backup(path):
    folder = path.parent / "backup"
    folder.mkdir(exist_ok=True)
    target = folder / path.name
    target.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    return target


sample = Path(__file__).parent / "sample.txt"
sample.write_text("Fontos adat", encoding="utf-8")
print(backup(sample).name, "elmentve")


# --- 8.4 lecke, 3. feladat: Szedd szét! ---
path = Path("adatok/2026_kiadasok.csv")
print(path.name, path.stem, path.suffix)


# --- 8.5 lecke, 1. feladat: CSV-ből JSON ---
CSV_PATH = Path(__file__).parent / "products.csv"

# A fájlt a 08_05_csv_json.py hozza létre, előbb azt futtasd!
if CSV_PATH.exists():
    with open(CSV_PATH, encoding="utf-8-sig", newline="") as file:
        products = [
            {"name": row["name"], "price": int(row["price"])}
            for row in csv.DictReader(file, delimiter=";")
        ]
    print(json.dumps(products, ensure_ascii=False))


# --- 8.5 lecke, 2. feladat: Rekord ---
RECORD_PATH = Path(__file__).parent / "record.json"


def load_record():
    try:
        with open(RECORD_PATH, encoding="utf-8") as file:
            return json.load(file)["record"]
    except FileNotFoundError:
        return 0


def save_record(score):
    with open(RECORD_PATH, "w", encoding="utf-8") as file:
        json.dump({"record": score}, file)


score = 120
if score > load_record():
    save_record(score)
    print("Új rekord:", score)
else:
    print("A rekord még mindig:", load_record())


# --- 8.5 lecke, 3. feladat: CSV vagy JSON? ---
# a) CSV: azonos oszlopú sorok, Excelben is megnyitod
# b) JSON: különféle, egymásba ágyazott beállítások
# c) JSON: a listák miatt; CSV-ben a hozzávalók nehezen férnek el egy cellában
