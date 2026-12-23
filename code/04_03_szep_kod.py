# 4.3 lecke: Szép kód: PEP 8 és kommentelés
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Ugyanaz a kód kétszer ---
ticket_price = 2500
ticket_count = 3
total = ticket_price * ticket_count

print("Fizetendő:", total, "Ft")


# --- 1. Nevek ---
VAT_RATE = 27  # az áfa mértéke százalékban
net_price = 1000

print("Áfa:", net_price * VAT_RATE / 100, "Ft")


# --- 3. Sorok ---
print(
    "Ez egy hosszabb üzenet,",
    "amelyet több sorba törtünk,",
    "mégis egy sorban jelenik meg.",
)


# --- 4. Behúzás ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# print("Első sor")
#   print("Második sor")


# --- 5. Kommentelés ---
# A futár 10 000 Ft felett ingyen szállít,
# ezért a szállítási díjat külön tároljuk.
delivery_fee = 1490

stay_days = 6
stay_days = stay_days + 1  # az érkezés napja is számít

print(delivery_fee, stay_days)
