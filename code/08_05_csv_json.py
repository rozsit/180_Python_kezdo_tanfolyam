# 8.5 lecke: CSV és JSON
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

import csv
import json
from pathlib import Path


# --- CSV írása ---
CSV_PATH = Path(__file__).parent / "products.csv"

products = [
    {"name": "tej", "price": 450},
    {"name": "sajt", "price": 1290},
    {"name": "túrórudi", "price": 220},
]

with open(CSV_PATH, "w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "price"], delimiter=";")
    writer.writeheader()
    writer.writerows(products)

print(CSV_PATH.read_text(encoding="utf-8-sig"))


# --- CSV olvasása ---
CSV_PATH = Path(__file__).parent / "products.csv"

with open(CSV_PATH, encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file, delimiter=";"))

print(rows[0])
print("Összesen:", sum(int(row["price"]) for row in rows), "Ft")


# --- JSON ---
JSON_PATH = Path(__file__).parent / "settings.json"

settings = {
    "user": "Anna",
    "dark_mode": True,
    "favorites": ["túra", "sütés"],
    "last_login": None,
}

with open(JSON_PATH, "w", encoding="utf-8") as file:
    json.dump(settings, file, ensure_ascii=False, indent=2)

print(JSON_PATH.read_text(encoding="utf-8"))


JSON_PATH = Path(__file__).parent / "settings.json"

with open(JSON_PATH, encoding="utf-8") as file:
    settings = json.load(file)

print(settings["favorites"][0])
print(type(settings["dark_mode"]))


# --- Ha sérült a fájl ---
try:
    data = json.loads("{név: Anna}")
except json.JSONDecodeError:
    print("A fájl nem érvényes JSON.")
