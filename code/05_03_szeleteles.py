# 5.3 lecke: Szeletelés (slicing)
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Két vágás ---
fruits = ["alma", "körte", "szilva", "barack", "dió"]
print(fruits[1:3])


# --- Elhagyható a széle ---
fruits = ["alma", "körte", "szilva", "barack", "dió"]

print(fruits[:3])  # az elejétől
print(fruits[3:])  # a végéig
print(fruits[-2:])  # az utolsó kettő


# --- Lépésköz ---
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

print(numbers[::2])  # minden második
print(numbers[1::2])  # minden második, a másodiktól
print(numbers[::-1])  # megfordítva


# --- Szövegre is működik ---
word = "programozás"

print(word[0])
print(word[:7])
print(word[::-1])


# --- A szelet másolat, és nem ad hibát ---
fruits = ["alma", "körte", "szilva"]

print(fruits[1:100])
print(fruits[10:20])
