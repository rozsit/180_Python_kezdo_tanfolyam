# 10. fejezet: Megoldások
# Először mindig próbáld meg egyedül! Többféle jó megoldás is létezik.

from functools import wraps


# --- 10.1 lecke, 1. feladat: Átlagoló ---
def average(*grades):
    return sum(grades) / len(grades) if grades else None


print(average(5, 4, 3))
print(average())


# --- 10.1 lecke, 2. feladat: Legdrágább ---
def most_expensive(**prices):
    return max(prices, key=prices.get)


print(most_expensive(tej=450, sajt=1290, kifli=90))


# --- 10.1 lecke, 3. feladat: Mit ír ki? ---
def f(a, *b, **c):
    print(a, b, c)


f(1)  # 1 () {}
f(1, 2, 3)  # 1 (2, 3) {}
f(1, x=2)  # 1 () {'x': 2}


# --- 10.2 lecke, 1. feladat: Kedvezménykészítő ---
def make_discount(percent):
    def apply(price):
        return round(price * (100 - percent) / 100)

    return apply


student = make_discount(20)
senior = make_discount(50)

print(student(5000), senior(5000))


# --- 10.2 lecke, 2. feladat: Menü szótárból ---
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def times(a, b):
    return a * b


operations = {"+": add, "-": subtract, "*": times}
print(operations["*"](6, 7))


# --- 10.2 lecke, 3. feladat: Üdvözlőkészítő ---
def make_greeter(greeting):
    def greet(name):
        return f"{greeting}, {name}!"

    return greet


hello = make_greeter("Szia")
print(hello("Anna"))


# --- 10.3 lecke, 1. feladat: Számjegyek összege ---
def digit_sum(number):
    if number < 10:
        return number
    return number % 10 + digit_sum(number // 10)


print(digit_sum(1234))


# --- 10.3 lecke, 2. feladat: Hatvány ---
def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)


print(power(2, 10))


# --- 10.3 lecke, 3. feladat: Laposítás ---
def flatten(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


print(flatten([1, [2, [3]], 4]))


# --- 10.4 lecke, 1. feladat: Számláló ---
def count_calls(function):
    count = 0

    @wraps(function)
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"{count}. hívás")
        return function(*args, **kwargs)

    return wrapper


@count_calls
def greet(name):
    print(f"Szia, {name}!")


greet("Anna")
greet("Béla")


# --- 10.4 lecke, 2. feladat: Nagybetűs ---
def uppercase(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs).upper()

    return wrapper


@uppercase
def make_title(text):
    return f"~ {text} ~"


print(make_title("étlap"))


# --- 10.4 lecke, 3. feladat: Biztonságos ---
def safe(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except ValueError as error:
            print("Hiba:", error)
            return None

    return wrapper


@safe
def to_number(text):
    return int(text)


print(to_number("12"))
print(to_number("tizenkettő"))
