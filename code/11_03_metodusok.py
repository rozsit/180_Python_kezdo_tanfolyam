# 11.3 lecke: Metódusok
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
class BankAccount:
    """Egyszerű bankszámla."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """Befizetés a számlára."""
        self.balance += amount

    def withdraw(self, amount):
        """Kivét, ha van elég fedezet. Visszaadja, sikerült-e."""
        if amount > self.balance:
            return False
        self.balance -= amount
        return True


account = BankAccount("Anna", 10_000)
account.deposit(5_000)

print(account.withdraw(12_000), account.balance)
print(account.withdraw(12_000), account.balance)


# --- Metódus hív metódust ---
class Cart:
    """Bevásárlókosár."""

    def __init__(self):
        self.items = {}

    def add(self, name, price):
        self.items[name] = price

    def total(self):
        return sum(self.items.values())

    def print_receipt(self):
        for name, price in self.items.items():
            print(f"{name:<8}{price:>6} Ft")
        print(f"{'összesen':<8}{self.total():>6} Ft")


cart = Cart()
cart.add("tej", 450)
cart.add("sajt", 1290)
cart.print_receipt()


# --- Tipikus hiba: lemaradt a self ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# class Dog:
#     def bark():
#         print("Vau!")
#
#
# Dog().bark()
