"""Telefonkönyv osztályokkal: ezt a fájlt indítsd el (12. fejezet)."""

from pathlib import Path

from contact import Contact
from phonebook import PhoneBook

BASE_DIR = Path(__file__).parent


class PhoneBookApp:
    """A menü: kérdez, kiír, a munkát a PhoneBook végzi."""

    def __init__(self, book: PhoneBook) -> None:
        self.book = book
        self.actions = {
            "1": ("Lista", self.show_all),
            "2": ("Keresés", self.search),
            "3": ("Új név", self.add),
            "4": ("Törlés", self.delete),
            "5": ("CSV", self.export),
        }

    def run(self) -> None:
        """Addig mutatja a menüt, amíg a felhasználó ki nem lép."""
        while True:
            print(f"\n=== Telefonkönyv ({len(self.book)} név) ===")
            for key, (title, _) in self.actions.items():
                print(f"{key}. {title}", end="   ")
            choice = input("0. Kilépés\nVálasztás: ").strip()
            if choice == "0":
                print("Viszlát!")
                return
            if choice in self.actions:
                _, action = self.actions[choice]
                action()
            else:
                print("Nincs ilyen menüpont.")

    def show_all(self) -> None:
        for contact in self.book:
            print(contact)

    def search(self) -> None:
        results = self.book.find(input("Név vagy szám részlete: ").strip())
        for contact in results:
            print(contact)
        if not results:
            print("Nincs találat.")

    def add(self) -> None:
        try:
            contact = Contact(
                input("Név: "),
                input("Telefonszám: "),
                input("E-mail (elhagyható): ").strip(),
            )
        except ValueError as error:
            print(error)
        else:
            self.book.add(contact)
            print(f"{contact.name} felvéve.")

    def delete(self) -> None:
        for contact in self.book.find(input("Kit töröljünk? ").strip()):
            print(contact)
            if input("Töröljem? (i/n) ").strip().lower() == "i":
                self.book.remove(contact)
                print("Törölve.")

    def export(self) -> None:
        path = BASE_DIR / "phonebook.csv"
        self.book.export_csv(path)
        print(f"Elmentve: {path.name}")


if __name__ == "__main__":
    PhoneBookApp(PhoneBook(BASE_DIR / "phonebook.json")).run()
