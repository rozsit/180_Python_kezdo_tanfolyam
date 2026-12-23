# 11.9 lecke: Öröklés
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
class Employee:
    """Dolgozó havi fizetéssel."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def yearly_salary(self):
        return self.salary * 12

    def introduce(self):
        print(f"{self.name}, évi {self.yearly_salary():_} Ft")


class Manager(Employee):
    """Vezető: minden, ami egy dolgozó, és szervez is."""

    def plan_meeting(self):
        print(f"{self.name} megbeszélést hív össze.")


anna = Manager("Anna", 900_000)
anna.introduce()
anna.plan_meeting()


# --- Ki kicsoda? ---
class Employee:
    pass


class Manager(Employee):
    pass


anna = Manager()

print(isinstance(anna, Manager))
print(isinstance(anna, Employee))
print(issubclass(Manager, Employee))


# --- Mikor öröklés, és mikor nem? ---
class Engine:
    def start(self):
        print("Brumm!")


class Car:
    def __init__(self):
        self.engine = Engine()

    def drive(self):
        self.engine.start()
        print("Indulás.")


Car().drive()
