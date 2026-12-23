# 11.7 lecke: Getter és setter
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
class Employee:
    """Dolgozó ellenőrzött fizetéssel."""

    def __init__(self, name, salary):
        self.name = name
        self.set_salary(salary)

    def get_salary(self):
        return self._salary

    def set_salary(self, value):
        if value < 0:
            raise ValueError("A fizetés nem lehet negatív.")
        self._salary = value


anna = Employee("Anna", 500_000)
anna.set_salary(550_000)
print(anna.get_salary())

try:
    anna.set_salary(-1)
except ValueError as error:
    print("Hiba:", error)


# --- Csak olvasható adat ---
class Person:
    def __init__(self, name, birth_year):
        self.name = name
        self._birth_year = birth_year

    def get_age(self, current_year):
        return current_year - self._birth_year


print(Person("Anna", 1992).get_age(2026))
