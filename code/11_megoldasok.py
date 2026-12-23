# 11. fejezet: Megoldások
# Először mindig próbáld meg egyedül! Többféle jó megoldás is létezik.


# --- 11.1 lecke, 1. feladat: Könyv ---
class Book:
    """Egy könyv adatai."""


first = Book()
first.title = "Egri csillagok"
first.pages = 560

second = Book()
second.title = "A kis herceg"
second.pages = 96

longer = first if first.pages > second.pages else second
print("A hosszabb:", longer.title)


# --- 11.1 lecke, 2. feladat: Osztály vagy példány? ---
# a) osztály  b) példány  c) osztály (tervrajz)  d) példány


# --- 11.1 lecke, 3. feladat: Mi mi? ---
# anna: példány. phone: az attribútuma, ami maga is egy példány (szöveg).
# replace: a szöveg metódusa.


# --- 11.2 lecke, 1. feladat: Téglalap ---
class Rectangle:
    """Téglalap, egyetlen adattal négyzet."""

    def __init__(self, width, height=None):
        self.width = width
        self.height = width if height is None else height


room = Rectangle(5, 3)
tile = Rectangle(2)

print(room.width * room.height)
print(tile.width * tile.height)


# --- 11.2 lecke, 2. feladat: Diák ---
class Student:
    """Egy diák a jegyeivel."""

    def __init__(self, name):
        self.name = name
        self.grades = []


anna = Student("Anna")
bela = Student("Béla")
anna.grades.append(5)
anna.grades.append(4)
print(anna.grades, bela.grades)


# --- 11.2 lecke, 3. feladat: Keresd a hibát! ---
# Hiányzik a self. A name = name csak a paramétert adja értékül önmagának.
class Cat:
    def __init__(self, name):
        self.name = name


cirmi = Cat("Cirmi")
print(cirmi.name)


# --- 11.3 lecke, 1. feladat: Számláló ---
class Counter:
    """Kattintásszámláló."""

    def __init__(self, step=1):
        self.value = 0
        self.step = step

    def click(self):
        self.value += self.step

    def reset(self):
        self.value = 0


counter = Counter(step=5)
counter.click()
counter.click()
print(counter.value)
counter.reset()
print(counter.value)


# --- 11.3 lecke, 2. feladat: Átlag ---
class Student:
    """Egy diák a jegyeivel."""

    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        if not self.grades:
            return None
        return sum(self.grades) / len(self.grades)


anna = Student("Anna")
print(anna.average())
anna.add_grade(5)
anna.add_grade(4)
print(anna.average())


# --- 11.3 lecke, 3. feladat: Hőmérő ---
class Thermometer:
    """Celsiusban tárolt hőmérséklet."""

    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return self.celsius * 1.8 + 32


print(Thermometer(25).to_fahrenheit())


# --- 11.4 lecke, 1. feladat: Áfa ---
class Product:
    """Termék nettó árral."""

    VAT_RATE = 27

    def __init__(self, name, net_price):
        self.name = name
        self.net_price = net_price

    def gross_price(self):
        return round(self.net_price * (100 + self.VAT_RATE) / 100)


print(Product("lámpa", 10_000).gross_price())


# --- 11.4 lecke, 2. feladat: Könyv kivétel ---
book = Product("könyv", 4000)
book.VAT_RATE = 5  # csak ennél a példánynál takarja el a közös értéket
print(book.gross_price())
print(Product("toll", 1000).gross_price())


# --- 11.4 lecke, 3. feladat: Osztály vagy példány? ---
# Példány: rendszám, futott kilométer.
# Osztály: kerekek száma, az eddig gyártott autók száma.


# --- 11.5 lecke, 1. feladat: Pénz ---
class Money:
    """Forintösszeg."""

    def __init__(self, amount):
        self.amount = amount

    def __str__(self):
        return f"{self.amount:_} Ft".replace("_", " ")

    def __add__(self, other):
        return Money(self.amount + other.amount)


print(Money(12500) + Money(990))


# --- 11.5 lecke, 2. feladat: Könyv ---
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.author}: {self.title}"

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r})"


book = Book("Egri csillagok", "Gárdonyi Géza")
print(book)
print([book])


# --- 11.5 lecke, 3. feladat: Rendezhető ---
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Dog({self.name!r}, {self.age})"

    def __lt__(self, other):
        return self.age < other.age


print(sorted([Dog("Morzsa", 9), Dog("Bodri", 4)]))


# --- 11.6 lecke, 1. feladat: Szavazás ---
class Poll:
    """Egyszerű szavazás."""

    def __init__(self, options):
        self._votes = {option: 0 for option in options}

    def vote(self, option):
        if option in self._votes:
            self._votes[option] += 1

    def results(self):
        return self._votes.copy()


poll = Poll(["pizza", "gulyás"])
poll.vote("gulyás")
poll.vote("sushi")
poll.results()["pizza"] = 1000

print(poll.results())


# --- 11.6 lecke, 2. feladat: Melyik szint? ---
# Nyilvános: make_coffee(), serial_number.
# Belső: _heat_water(), _water_level. Az utóbbi olvasható lehetne,
# de kívülről átírni nem lenne értelme.


# --- 11.6 lecke, 3. feladat: PIN ---
class Card:
    """Bankkártya, három hiba után letilt."""

    def __init__(self, pin):
        self.__pin = pin
        self._mistakes = 0

    def check_pin(self, guess):
        if self._mistakes >= 3:
            return False
        if guess == self.__pin:
            self._mistakes = 0
            return True
        self._mistakes += 1
        return False


card = Card("1234")
print([card.check_pin(g) for g in ("1", "2", "3", "1234")])


# --- 11.7 lecke, 1. feladat: Hőmérséklet ---
class Temperature:
    """Hőmérséklet Celsiusban."""

    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius):
        self.set_celsius(celsius)

    def get_celsius(self):
        return self._celsius

    def set_celsius(self, value):
        if value < self.ABSOLUTE_ZERO:
            raise ValueError("Ennél hidegebb nem lehet.")
        self._celsius = value


print(Temperature(21.5).get_celsius())


# --- 11.7 lecke, 2. feladat: Hangerő ---
class Speaker:
    """Hangszóró 0 és 100 közötti hangerővel."""

    def __init__(self, volume=50):
        self.set_volume(volume)

    def get_volume(self):
        return self._volume

    def set_volume(self, value):
        self._volume = max(0, min(100, value))


speaker = Speaker()
speaker.set_volume(140)
print(speaker.get_volume())


# --- 11.7 lecke, 3. feladat: Kell-e? ---
# a) igen: ellenőrizni kell, érvényes-e
# b) nem: bármilyen szám jó, elég a sima attribútum
# c) nem: egyszer kapja meg, utána csak olvasható legyen


# --- 11.8 lecke, 1. feladat: Hőmérő két skálával ---
class Thermometer:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def fahrenheit(self):
        return self.celsius * 1.8 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) / 1.8


oven = Thermometer(100)
print(oven.fahrenheit)
oven.fahrenheit = 392
print(oven.celsius)


# --- 11.8 lecke, 2. feladat: Teljes név ---
class Person:
    def __init__(self, last_name, first_name):
        self.last_name = last_name
        self.first_name = first_name

    @property
    def full_name(self):
        return f"{self.last_name} {self.first_name}"

    @property
    def initials(self):
        return self.last_name[0] + self.first_name[0]


anna = Person("Kiss", "Anna")
print(anna.full_name, anna.initials)


# --- 11.8 lecke, 3. feladat: E-mail ---
class User:
    def __init__(self, email):
        self.email = email

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Hiányzik a @ jel.")
        self._email = value.strip().lower()


print(User(" Anna@Pelda.HU ").email)


# --- 11.9 lecke, 1. feladat: Járművek ---
class Vehicle:
    def __init__(self, brand):
        self.brand = brand
        self.kilometers = 0

    def travel(self, distance):
        self.kilometers += distance


class Bicycle(Vehicle):
    def ring(self):
        print("Csing!")


class Van(Vehicle):
    def load(self, cargo):
        print(f"{self.brand}: {cargo} berakodva.")


bike = Bicycle("Csepel")
bike.travel(12)
bike.ring()
print(bike.brand, bike.kilometers)
Van("Ford").load("kanapé")


# --- 11.9 lecke, 2. feladat: Van vagy egyfajta? ---
# a) öröklés: a négyzet egyfajta alakzat
# b) kompozíció: a háznak van konyhája
# c) öröklés: az e-könyv egyfajta könyv
# d) kompozíció: a csapatnak vannak játékosai


# --- 11.9 lecke, 3. feladat: Saját hiba ---
class LowBalanceError(Exception):
    """Nincs elég pénz a számlán."""


class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise LowBalanceError(f"Hiányzik {amount - self.balance} Ft.")
        self.balance -= amount


try:
    BankAccount(1000).withdraw(1500)
except LowBalanceError as error:
    print(error)


# --- 11.10 lecke, 1. feladat: Megtakarítási számla ---
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True


class SavingsAccount(BankAccount):
    MINIMUM = 10_000

    def __init__(self, balance, rate):
        super().__init__(balance)
        self.rate = rate

    def add_interest(self):
        self.balance += round(self.balance * self.rate / 100)

    def withdraw(self, amount):
        if self.balance - amount < self.MINIMUM:
            return False
        return super().withdraw(amount)


savings = SavingsAccount(50_000, 4)
savings.add_interest()
print(savings.balance)
print(savings.withdraw(45_000), savings.withdraw(30_000), savings.balance)


# --- 11.10 lecke, 2. feladat: Állathangok ---
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError


class Dog(Animal):
    def speak(self):
        return "Vau!"


class Cat(Animal):
    def speak(self):
        return "Miau!"


for animal in [Dog("Bodri"), Cat("Cirmi")]:
    print(animal.name, animal.speak())


# --- 11.10 lecke, 3. feladat: Szebb kiírás ---
class Employee:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name


class Manager(Employee):
    def __init__(self, name, team):
        super().__init__(name)
        self.team = team

    def __str__(self):
        return f"{super().__str__()} ({len(self.team)} fős csapat)"


print(Manager("Anna", ["Béla", "Cili"]))
