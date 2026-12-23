# 11.4 lecke: Osztály- és példányattribútumok
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
class Employee:
    """Egy cég dolgozója."""

    company = "Kertész Kft."

    def __init__(self, name):
        self.name = name


anna = Employee("Anna")
bela = Employee("Béla")

print(anna.name, anna.company)
print(bela.name, bela.company)

Employee.company = "Kertész Zrt."
print(anna.company, bela.company)


# --- Hogyan keres a Python? ---
class Employee:
    """Egy cég dolgozója."""

    company = "Kertész Kft."

    def __init__(self, name):
        self.name = name


anna = Employee("Anna")
bela = Employee("Béla")

anna.company = "Szabadúszó"

print(anna.company)
print(bela.company)
print(Employee.company)


# --- A közös lista csapdája ---
class Student:
    grades = []  # rossz helyen van!

    def __init__(self, name):
        self.name = name


anna = Student("Anna")
bela = Student("Béla")
anna.grades.append(5)

print(bela.grades)


# --- Példányok számolása ---
class Ticket:
    """Sorszámozott jegy."""

    issued = 0

    def __init__(self, event):
        Ticket.issued += 1
        self.number = Ticket.issued
        self.event = event


first = Ticket("koncert")
second = Ticket("mozi")

print(second.number, second.event)
print("Összesen:", Ticket.issued)
