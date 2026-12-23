# 11.6 lecke: Hozzáférési szintek
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
class BankAccount:
    def __init__(self, balance):
        self.balance = balance


account = BankAccount(10_000)
account.balance = -999_999
print(account.balance)


# --- Egy aláhúzás: megállapodás ---
class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def get_balance(self):
        return self._balance


account = BankAccount(10_000)
account.deposit(-500)
account.deposit(2_000)
print(account.get_balance())


# --- Két aláhúzás: erősebb jelzés ---
class Safe:
    def __init__(self, code):
        self.__code = code

    def is_correct(self, guess):
        return guess == self.__code


safe = Safe("4821")
print(safe.is_correct("4821"))


# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# print(safe.__code)


# --- Metódus is lehet belső ---
class Newsletter:
    def __init__(self):
        self._subscribers = []

    def _clean(self, email):
        return email.strip().lower()

    def subscribe(self, email):
        self._subscribers.append(self._clean(email))
        return len(self._subscribers)


news = Newsletter()
print(news.subscribe("  Anna@Pelda.hu "))
