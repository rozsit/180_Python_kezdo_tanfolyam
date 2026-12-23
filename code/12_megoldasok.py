# 12. fejezet: Megoldások
# Először mindig próbáld meg egyedül! Többféle jó megoldás is létezik.

import json
from dataclasses import dataclass
from pathlib import Path

from contact import Contact, clean_phone
from phonebook import PhoneBook


# --- 12.2 lecke, 1. feladat: Módosítás (másold be a megadott helyekre) ---
# contact.py, a Contact osztályba:
def change_phone(self, phone: str) -> None:
    """Ellenőrzés után lecseréli a telefonszámot."""
    self.phone = clean_phone(phone)


# 12_02_telefonkonyv.py, a PhoneBookApp osztályba:
# az actions szótár új sora: "6": ("Módosítás", self.edit),
def edit(self) -> None:
    for contact in self.book.find(input("Kinek a száma változott? ")):
        print(contact)
        phone = input("Új szám (üres: marad): ")
        if not phone:
            continue
        try:
            contact.change_phone(phone)
            self.book.save()
        except ValueError as error:
            print(error)


# --- 12.2 lecke, 2. feladat: Költöztetés ---
def import_old_contacts(old_path: Path, book: PhoneBook) -> int:
    """Átveszi a 9. fejezet névjegyeit, visszaadja a darabszámot."""
    with open(old_path, encoding="utf-8") as file:
        old_contacts = json.load(file)
    for name, data in old_contacts.items():
        book.add(Contact(name, data["phone"], data["email"]))
    return len(old_contacts)


# Így használd, ha a két fejezet mappája egymás mellett van:
# BASE_DIR = Path(__file__).parent
# old_path = BASE_DIR.parent / "09_fejezet" / "contacts.json"
# print(import_old_contacts(old_path, PhoneBook(BASE_DIR / "phonebook.json")))


# --- 12.2 lecke, 3. feladat: Céges névjegy ---
@dataclass
class BusinessContact(Contact):
    """Névjegy cégnévvel."""

    company: str = ""

    def __str__(self) -> str:
        return f"{super().__str__()} [{self.company}]"


print(BusinessContact("Nagy Béla", "06209876543", company="Kertész Kft."))
# Mentéshez és betöltéshez azt is tárolni kellene, melyik osztályból való.
