# 11.8 lecke: Property
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
class Employee:
    """Dolgozó ellenőrzött fizetéssel."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("A fizetés nem lehet negatív.")
        self._salary = value


anna = Employee("Anna", 500_000)
anna.salary += 50_000
print(anna.salary)


# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# anna.salary = -1


# --- Számolt property ---
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height


room = Rectangle(5, 3)
print(room.area)
room.width = 6
print(room.area)


# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     @property
#     def area(self):
#         return self.width * self.height
#
#
# Rectangle(5, 3).area = 20


# --- Property munka közben ---
class Product:
    """Termék kedvezménnyel."""

    def __init__(self, name, price, discount=0):
        self.name = name
        self.price = price
        self.discount = discount

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError("A kedvezmény 0 és 100 közötti.")
        self._discount = percent

    @property
    def final_price(self):
        return round(self.price * (100 - self.discount) / 100)

    @property
    def is_on_sale(self):
        return self.discount > 0


lamp = Product("lámpa", 12_000)
print(lamp.final_price, lamp.is_on_sale)

lamp.discount = 25
print(lamp.final_price, lamp.is_on_sale)
