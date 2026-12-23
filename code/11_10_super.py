# 11.10 lecke: Felülírás és super()
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
class Employee:
    """Dolgozó havi fizetéssel."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def yearly_salary(self):
        return self.salary * 12


class Manager(Employee):
    """Vezető csapattal és prémiummal."""

    def __init__(self, name, salary, team):
        super().__init__(name, salary)
        self.team = team

    def yearly_salary(self):
        bonus = 100_000 * len(self.team)
        return super().yearly_salary() + bonus


bela = Employee("Béla", 500_000)
anna = Manager("Anna", 900_000, ["Béla", "Cili"])

print(f"{bela.yearly_salary():_}")
print(f"{anna.yearly_salary():_}")


# --- Ha elmarad a super().__init__() ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# class Employee:
#     def __init__(self, name):
#         self.name = name
#
#
# class Manager(Employee):
#     def __init__(self, name, team):
#         self.team = team  # a szülőt elfelejtettük
#
#
# anna = Manager("Anna", ["Béla"])
# print(anna.name)


# --- Ugyanaz a hívás, más viselkedés ---
class Shape:
    """Közös ős: minden alakzatnak van területe."""

    def area(self):
        raise NotImplementedError("Az alosztály írja meg!")

    def describe(self):
        return f"{type(self).__name__}: {self.area():.1f}"


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


for shape in [Square(4), Circle(2)]:
    print(shape.describe())
