# 8.3 lecke: Fájlok írása és olvasása
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

from pathlib import Path


# --- Írás ---
NOTES_PATH = Path(__file__).parent / "notes.txt"

with open(NOTES_PATH, "w", encoding="utf-8") as file:
    file.write("Kenyér\n")
    file.write("Tej\n")

print("Mentve.")


# --- Olvasás ---
with open(NOTES_PATH, encoding="utf-8") as file:
    content = file.read()

print(content)

with open(NOTES_PATH, encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}. {line.strip()}")


# --- Hozzáfűzés ---
with open(NOTES_PATH, "a", encoding="utf-8") as file:
    file.write("Vaj\n")

with open(NOTES_PATH, encoding="utf-8") as file:
    print(file.read().splitlines())


# --- Ha nincs meg a fájl ---
missing_path = Path(__file__).parent / "missing.txt"

try:
    with open(missing_path, encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("Még nincs mentett adat.")
