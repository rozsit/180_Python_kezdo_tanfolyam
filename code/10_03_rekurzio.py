# 10.3 lecke: Rekurzió
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

from pathlib import Path


# --- Egy függvény, amely önmagát hívja ---
def count_down(number):
    if number == 0:
        print("Rajt!")
        return
    print(number)
    count_down(number - 1)


count_down(3)


# --- Amikor vissza is ad valamit ---
def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)


print(factorial(4))


# --- Ha elfelejted megállítani ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# def forever(number):
#     return forever(number + 1)
#
#
# forever(1)


# --- Hol hasznos igazán? ---
box = ["könyv", ["toll", ["gyűrű"], "füzet"], "lámpa"]


def count_items(container):
    total = 0
    for item in container:
        if isinstance(item, list):
            total += count_items(item)
        else:
            total += 1
    return total


print(count_items(box))


def print_tree(folder, level=0):
    for path in sorted(folder.iterdir()):
        print("    " * level + path.name)
        if path.is_dir():
            print_tree(path, level + 1)


print_tree(Path(__file__).parent)
