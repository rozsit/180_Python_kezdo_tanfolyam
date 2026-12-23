# 9.2 lecke: Telefonkönyv
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

import csv
import json
from pathlib import Path


BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "contacts.json"
CSV_PATH = BASE_DIR / "contacts.csv"


def load_contacts() -> dict[str, dict[str, str]]:
    """Betölti a névjegyeket, első indításkor üres szótárat ad."""
    try:
        with open(DATA_PATH, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def save_contacts(contacts: dict[str, dict[str, str]]) -> None:
    """JSON-fájlba menti a névjegyeket."""
    with open(DATA_PATH, "w", encoding="utf-8") as file:
        json.dump(contacts, file, ensure_ascii=False, indent=2)


def ask_text(question: str) -> str:
    """Addig kérdez, amíg nem üres választ kap."""
    while True:
        answer = " ".join(input(question).split())
        if answer:
            return answer
        print("Ezt nem hagyhatod üresen.")


def ask_phone(question: str) -> str:
    """Addig kérdez, amíg elfogadható telefonszámot nem kap."""
    while True:
        phone = input(question)
        for character in " -/()":
            phone = phone.replace(character, "")
        if phone.removeprefix("+").isdigit() and 8 <= len(phone) <= 15:
            return phone
        print("Ez nem tűnik telefonszámnak.")


def print_contacts(contacts: dict[str, dict[str, str]]) -> None:
    """Névsorban kiírja a névjegyeket."""
    if not contacts:
        print("Nincs találat.")
    for name, data in sorted(contacts.items()):
        print(f"{name:<20}{data['phone']:<16}{data['email']}")


def find_contacts(
    contacts: dict[str, dict[str, str]], query: str
) -> dict[str, dict[str, str]]:
    """Visszaadja azokat, amelyek nevében vagy számában szerepel a szöveg."""
    query = query.lower()
    return {
        name: data
        for name, data in contacts.items()
        if query in name.lower() or query in data["phone"]
    }


def add_contact(contacts: dict[str, dict[str, str]]) -> None:
    """Bekér és felvesz egy új névjegyet."""
    name = ask_text("Név: ").title()
    if name in contacts:
        print("Ez a név már szerepel a telefonkönyvben.")
        return
    phone = ask_phone("Telefonszám: ")
    email = input("E-mail (elhagyható): ").strip()
    contacts[name] = {"phone": phone, "email": email}
    print(f"{name} felvéve.")


def delete_contact(contacts: dict[str, dict[str, str]]) -> None:
    """Megerősítés után töröl egy névjegyet."""
    name = ask_text("Kit töröljünk? ").title()
    if name not in contacts:
        print("Nincs ilyen név.")
    elif input(f"Biztosan törlöd: {name}? (i/n) ").strip().lower() == "i":
        del contacts[name]
        print("Törölve.")
    else:
        print("Megtartottuk.")


def export_csv(contacts: dict[str, dict[str, str]]) -> None:
    """Excelben is megnyitható CSV-fájlba menti a névjegyeket."""
    with open(CSV_PATH, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["Név", "Telefonszám", "E-mail"])
        for name, data in sorted(contacts.items()):
            writer.writerow([name, data["phone"], data["email"]])
    print(f"Elmentve: {CSV_PATH.name}")


def print_menu() -> None:
    """Kiírja a választható műveleteket."""
    print("\n=== Telefonkönyv ===")
    print("1. Lista   2. Keresés   3. Új név")
    print("4. Törlés  5. CSV       0. Kilépés")


def main() -> None:
    contacts = load_contacts()
    while True:
        print_menu()
        match input("Választás: ").strip():
            case "1":
                print_contacts(contacts)
            case "2":
                query = ask_text("Név vagy szám részlete: ")
                print_contacts(find_contacts(contacts, query))
            case "3":
                add_contact(contacts)
                save_contacts(contacts)
            case "4":
                delete_contact(contacts)
                save_contacts(contacts)
            case "5":
                export_csv(contacts)
            case "0":
                print("Viszlát!")
                return
            case _:
                print("Nincs ilyen menüpont.")


if __name__ == "__main__":
    main()
