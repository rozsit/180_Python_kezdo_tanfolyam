# 5.5 lecke: Halmazok (set)
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Ismétlődés kiszűrése ---
visitors = ["Anna", "Béla", "Anna", "Cili", "Béla", "Anna"]
unique_visitors = set(visitors)

print(len(visitors), "látogatás")
print(len(unique_visitors), "különböző ember")


# --- Létrehozás, hozzáadás, törlés ---
languages = {"magyar", "angol"}

languages.add("német")
languages.add("angol")  # már benne van, nem történik semmi
languages.discard("magyar")

print(sorted(languages))


# --- Nincs sorrend ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# languages = {"magyar", "angol"}
# print(languages[0])


# --- Két halmaz összehasonlítása ---
anna = {"Macskajaj", "Alien", "Rocky"}
bela = {"Rocky", "Alien", "Psycho"}

print(sorted(anna | bela))  # unió: bármelyiküknek
print(sorted(anna & bela))  # metszet: mindkettőjüknek
print(sorted(anna - bela))  # különbség: csak Annának
