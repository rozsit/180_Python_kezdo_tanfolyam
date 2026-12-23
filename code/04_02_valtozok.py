# 4.2 lecke: Változók
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- 1. Az első változóink ---
name = "Anna"      # szöveg, ezért idézőjelbe kerül
age = 34           # szám, ezért nem kell idézőjel

print(name)
print(age)


# --- 2. Idézőjellel vagy anélkül? ---
print(name)        # a változó értékét írja ki: Anna
print("name")      # magát a szót írja ki: name


# --- 3. Az érték megváltoztatása ---
score = 10
print(score)

score = 15         # a név mostantól a 15-re mutat
print(score)

score = score + 5  # előbb kiszámolja a jobb oldalt (15 + 5), aztán eltárolja
print(score)


# --- 4. Több változó egy sorban ---
title, pages, price = "Python kezdőknek", 180, 4990
print(title, pages, price)


# --- 5. Tipikus hiba: elgépelt név ---
# Töröld a # jelet a következő sor elejéről, és nézd meg, milyen hibát kapsz!
# print(nam)


# --- Próbáld ki! ---
# Írd át a name és az age értékét a sajátodra, mentsd el, majd futtasd újra!
