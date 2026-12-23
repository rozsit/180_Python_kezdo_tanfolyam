# 7.8 lecke: Csomagok és virtuális környezet
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

import math
import os
from datetime import date, timedelta


# --- os: mappák és fájlok ---
print(os.getcwd())  # melyik mappában fut a program
print(os.listdir())  # a mappa tartalma, listában

python_files = [name for name in os.listdir() if name.endswith(".py")]
print(len(python_files), "Python-fájl van itt.")


# --- math: számolás ---
print(math.floor(4.9))  # lefelé kerekít
print(math.hypot(3, 4))  # derékszögű háromszög átfogója
print(math.isclose(0.1 + 0.2, 0.3))  # „gyakorlatilag egyenlő”


# --- datetime: dátumok ---
start = date(2026, 12, 1)
christmas = date(2026, 12, 24)

print(christmas)
print((christmas - start).days, "nap")
print(start + timedelta(days=100))
print(f"{christmas:%Y.%m.%d.}")
