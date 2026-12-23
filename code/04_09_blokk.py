# 4. fejezet, mini projekt: Bevásárlási blokk
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mini projekt: bevásárlási blokk ---
VAT_RATE = 27  # áfa, százalékban
LINE = "-" * 30

product = input("Termék: ").strip().capitalize()
price = float(input("Egységár (Ft): ").replace(",", "."))
quantity = int(input("Darab: "))

total = price * quantity
vat = total * VAT_RATE / (100 + VAT_RATE)

print(LINE)
print(f"{product:<20}{quantity:>7} db")
print(f"{'Egységár:':<20}{price:>7.0f} Ft")
print(f"{'Összesen:':<20}{total:>7.0f} Ft")
print(f"{'Ebből áfa:':<20}{vat:>7.0f} Ft")
print(LINE)
