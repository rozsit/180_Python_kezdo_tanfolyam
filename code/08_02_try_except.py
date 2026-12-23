# 8.2 lecke: Hibakezelés: try és except
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
text = "harmincnégy"

try:
    age = int(text)
    print("Jövőre", age + 1)
except ValueError:
    print("Ez nem szám.")

print("A program megy tovább.")


# --- Mindig nevezd meg a hibát ---
def divide(a, b):
    try:
        return float(a) / float(b)
    except ValueError:
        return "Számot adj meg!"
    except ZeroDivisionError:
        return "Nullával nem lehet osztani."


print(divide("10", "4"))
print(divide("10", "nulla"))
print(divide("10", "0"))


# --- A hiba szövege ---
try:
    number = int("tíz")
except ValueError as error:
    print("Részletek:", error)


# --- else és finally ---
def read_number(text):
    try:
        number = int(text)
    except ValueError:
        print("Hibás adat.")
    else:
        print("Rendben:", number)
    finally:
        print("Ellenőrzés vége.")


read_number("12")
read_number("abc")


# --- Kérdezd, amíg jó nem lesz ---
def ask_int(question):
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Egész számot írj be!")


age = ask_int("Életkor: ")
print("Köszönöm:", age)


# --- Saját hiba jelzése: raise ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# def set_discount(percent):
#     if not 0 <= percent <= 100:
#         raise ValueError("A kedvezmény 0 és 100 közötti lehet.")
#     return percent
#
#
# set_discount(150)
