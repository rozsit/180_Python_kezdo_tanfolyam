# 4.8 lecke: String metódusok
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mi az a metódus? ---
name = "Kiss Anna"

print(name.upper())
print(name.lower())


# --- Az eredeti nem változik meg ---
city = "szeged"
city.upper()
print(city)

city = "szeged"
city = city.upper()
print(city)


# --- Több metódus egymás után ---
raw_name = "   kiss ANNA "
clean_name = raw_name.strip().title()
print(clean_name)


# --- Tizedesvessző kezelése ---
weight_text = input("Súly (kg): ")
weight = float(weight_text.replace(",", "."))
print(f"Ez {weight * 1000:.0f} gramm.")


# --- Ezres tagolás magyarul ---
salary = 1250000
print(f"{salary:_}".replace("_", " "), "Ft")


# --- Keresés és darabolás ---
email = "anna.kiss@pelda.hu"

print("@" in email)
print(email.find("@"))
print(email.split("@"))
