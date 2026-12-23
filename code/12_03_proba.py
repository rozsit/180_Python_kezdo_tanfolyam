# 12.2 lecke: a telefonkönyv automatikus próbája

from pathlib import Path

from contact import Contact
from phonebook import PhoneBook

path = Path(__file__).parent / "test.json"
path.unlink(missing_ok=True)  # tiszta lappal indulunk

book = PhoneBook(path)
book.add(Contact("Kiss Anna", "06301234567"))
book.add(Contact("Kiss Anna", "06209876543"))

assert len(book) == 2
assert len(book.find("876")) == 1
assert len(PhoneBook(path)) == 2  # újra betöltve is megvan

path.unlink()
print("Minden rendben.")
