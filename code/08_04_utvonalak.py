# 8.4 lecke: Útvonalak: pathlib
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

from pathlib import Path


# --- A program mellett ---
BASE_DIR = Path(__file__).parent
notes_path = BASE_DIR / "notes.txt"

print(notes_path.name)
print(notes_path.exists())


# --- Mit tudsz meg egy útvonalról? ---
photo = Path("kepek") / "nyaralas" / "balaton.jpg"

print(photo.name)
print(photo.stem)
print(photo.suffix)
print(photo.parent.name)


# --- Mappa létrehozása és bejárása ---
BASE_DIR = Path(__file__).parent
folder = BASE_DIR / "reports"
folder.mkdir(exist_ok=True)  # nem baj, ha már létezik

for month in ["január", "február", "március"]:
    path = folder / f"{month}.txt"
    path.write_text(f"{month}i jelentés", encoding="utf-8")

for path in sorted(folder.glob("*.txt")):
    print(path.name, len(path.read_text(encoding="utf-8")))
