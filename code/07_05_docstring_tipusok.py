# 7.5 lecke: Docstring és típusjelölés
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Docstring ---
def add_vat(net_price, rate=27):
    """Kiszámolja a bruttó árat."""
    return net_price * (100 + rate) / 100


help(add_vat)


def shipping_fee(total, express=False):
    """Kiszámolja a szállítási díjat.

    total: a kosár értéke forintban
    express: True, ha másnapra kérik
    Visszaadja a díjat forintban.
    """
    fee = 0 if total > 15000 else 1490
    return fee + 1000 if express else fee


print(shipping_fee(8000, express=True))


# --- Típusjelölés ---
def add_vat(net_price: float, rate: int = 27) -> float:
    """Kiszámolja a bruttó árat."""
    return net_price * (100 + rate) / 100


print(add_vat(1000))


# --- Nem kényszerít, csak jelez ---
def double(number: int) -> int:
    return number * 2


print(double("ha"))
