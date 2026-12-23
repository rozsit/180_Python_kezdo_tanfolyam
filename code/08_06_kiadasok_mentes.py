# 8. fejezet, mini projekt: Kiadáskövető mentéssel
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

import json
from pathlib import Path


DATA_PATH = Path(__file__).parent / "expenses.json"


def load_expenses() -> dict[str, int]:
    """Betölti a mentett kiadásokat, első indításkor üres szótárat ad."""
    try:
        with open(DATA_PATH, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def save_expenses(expenses: dict[str, int]) -> None:
    """JSON-fájlba menti a kiadásokat."""
    with open(DATA_PATH, "w", encoding="utf-8") as file:
        json.dump(expenses, file, ensure_ascii=False, indent=2)


def ask_int(question: str) -> int:
    """Addig kérdez, amíg egész számot nem kap."""
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Egész számot írj be!")


def add_expenses(expenses: dict[str, int]) -> None:
    """Új tételeket kér be, amíg üres nevet nem kap."""
    while name := input("Tétel (üres: vége): ").strip().lower():
        expenses[name] = expenses.get(name, 0) + ask_int("Összeg: ")


def print_report(expenses: dict[str, int]) -> None:
    """Kiírja a tételeket összeg szerint csökkenő sorrendben."""
    ranking = sorted(expenses.items(), key=lambda item: item[1], reverse=True)
    for name, amount in ranking:
        print(f"{name:<12}{amount:>8} Ft")
    print(f"{'összesen':<12}{sum(expenses.values()):>8} Ft")


def main() -> None:
    expenses = load_expenses()
    print(f"Betöltve: {len(expenses)} tétel")
    add_expenses(expenses)
    save_expenses(expenses)
    print_report(expenses)


if __name__ == "__main__":
    main()
