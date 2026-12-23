# 7.7 lecke: Modulok
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

import math
import statistics as st
from math import sqrt

import price_tools


# --- Kész modul használata ---
print(math.sqrt(144))  # négyzetgyök
print(math.pi)
print(math.ceil(4.1))  # felfelé kerekít


# --- Az import három formája ---
grades = [5, 4, 5, 3, 4]

print(sqrt(16))
print(st.mean(grades))  # átlag
print(st.median(grades))  # középső érték


# --- Saját modul ---
print(price_tools.gross(1000))
print(price_tools.discounted(5000, 20))
print(price_tools.VAT_RATE)


# --- Ha nem találja ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# import maths
