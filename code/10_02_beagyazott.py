# 10.2 lecke: Függvény a függvényben
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- A függvény is érték ---
def shout(text):
    return text.upper() + "!"


def whisper(text):
    return text.lower() + "..."


styles = {"hangos": shout, "halk": whisper}

for name, function in styles.items():
    print(name, function("Jó reggelt"))


# --- Belső segédfüggvény ---
def print_invoice(items):
    def format_line(name, price):
        return f"{name:<10}{price:>7} Ft"

    for name, price in items.items():
        print(format_line(name, price))
    print(format_line("összesen", sum(items.values())))


print_invoice({"tej": 450, "sajt": 1290})


# --- A belső függvény emlékszik ---
def make_multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)

print(double(10))
print(triple(10))


# --- A külső változó módosítása: nonlocal ---
def make_counter():
    count = 0

    def increase():
        nonlocal count
        count += 1
        return count

    return increase


visitors = make_counter()
print(visitors(), visitors(), visitors())
