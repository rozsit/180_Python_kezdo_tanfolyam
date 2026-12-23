# 10.4 lecke: Dekorátor
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

import time
from functools import cache
from functools import wraps


# --- 1. lépés: becsomagoljuk kézzel ---
def add_frame(function):
    def wrapper():
        print("*" * 20)
        function()
        print("*" * 20)

    return wrapper


def greet():
    print("Boldog új évet!")


greet = add_frame(greet)
greet()


# --- 2. lépés: a @ jel ---
def add_frame(function):
    def wrapper():
        print("*" * 20)
        function()
        print("*" * 20)

    return wrapper


@add_frame
def greet():
    print("Boldog új évet!")


greet()


# --- 3. lépés: paraméter és visszatérési érték ---
def log_call(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"Hívás: {function.__name__} {args} {kwargs}")
        result = function(*args, **kwargs)
        print("Eredmény:", result)
        return result

    return wrapper


@log_call
def add_vat(price, rate=27):
    return round(price * (100 + rate) / 100)


total = add_vat(1000, rate=5) + add_vat(2000)
print("Összesen:", total)


# --- Időmérés ---
def measure_time(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        seconds = time.perf_counter() - start
        print(f"{function.__name__}: {seconds:.1f} másodperc")
        return result

    return wrapper


@measure_time
def slow_task():
    time.sleep(0.5)  # fél másodperc várakozás


slow_task()


# --- Kész dekorátorok ---
@cache
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(80))
