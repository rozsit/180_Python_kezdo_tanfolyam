# 6.10 lecke: Projekt: számkitaláló játék
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- A teljes program ---
import random

MAX_NUMBER = 100
MAX_ATTEMPTS = 7

secret = random.randint(1, MAX_NUMBER)
won = False

print(f"Gondoltam egy számra 1 és {MAX_NUMBER} között.")
print(f"{MAX_ATTEMPTS} tipped van. Rajt!")

for attempt in range(1, MAX_ATTEMPTS + 1):
    guess = int(input(f"{attempt}. tipp: "))

    if guess == secret:
        won = True
        break

    if guess < secret:
        print("Nagyobbra gondoltam.")
    else:
        print("Kisebbre gondoltam.")

if won:
    print(f"Eltaláltad {attempt} tippből!")
else:
    print(f"Elfogytak a tippek. A szám: {secret}")
