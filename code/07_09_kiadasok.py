# 7. fejezet, mini projekt: Kiadáskövető
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mini projekt: kiadáskövető ---
def format_price(amount: int) -> str:
    """Szóközzel tagolt árat ad vissza, például: 12 500 Ft."""
    return f"{amount:_}".replace("_", " ") + " Ft"


def read_expenses() -> dict[str, int]:
    """Bekéri a tételeket, amíg üres nevet nem kap."""
    expenses = {}
    while True:
        name = input("Tétel (üres: vége): ").strip().lower()
        if not name:
            return expenses
        amount = int(input("Összeg: "))
        expenses[name] = expenses.get(name, 0) + amount


def sort_by_amount(expenses: dict[str, int]) -> list[tuple[str, int]]:
    """Összeg szerint csökkenő sorrendbe rendezi a tételeket."""
    return sorted(expenses.items(), key=lambda item: item[1], reverse=True)


def print_report(expenses: dict[str, int]) -> None:
    """Kiírja az összesítést."""
    print("-" * 26)
    for name, amount in sort_by_amount(expenses):
        print(f"{name:<12}{format_price(amount):>14}")
    print("-" * 26)
    print(f"{'összesen':<12}{format_price(sum(expenses.values())):>14}")


def main() -> None:
    expenses = read_expenses()
    if expenses:
        print_report(expenses)
    else:
        print("Nem volt kiadás.")


if __name__ == "__main__":
    main()
