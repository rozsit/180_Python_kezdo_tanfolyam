# 5.8 lecke: Melyiket mikor?
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Egyikből a másikba ---
numbers = [3, 1, 3, 2, 1]

unique_numbers = set(numbers)  # ismétlődések kiszűrve
ordered = sorted(unique_numbers)  # újra rendezett lista
fixed = tuple(ordered)

print(ordered)
print(fixed)


# --- Egymásba ágyazás ---
grades = {
    "Anna": [5, 4, 5],
    "Béla": [3, 4],
}

grades["Béla"].append(5)
print(grades["Béla"])
print(len(grades["Anna"]), "jegye van Annának.")
