# 6.4 lecke: Egysoros döntés: a ternary
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
age = 20

if age >= 18:
    category = "felnőtt"
else:
    category = "gyerek"

print(category)

age = 20
category = "felnőtt" if age >= 18 else "gyerek"

print(category)


# --- f-stringben is ---
count = 1
word = "üzeneted" if count == 1 else "olvasatlan üzeneted"

print(f"{count} {word} van.")
print(f"Állapot: {'van új' if count > 0 else 'nincs új'}")
