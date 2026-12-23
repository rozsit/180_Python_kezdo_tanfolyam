"""Kedvezmény számítása (13. fejezet)."""


def apply_discount(price, percent):
    """Visszaadja a kedvezményes árat egészre kerekítve."""
    if not 0 <= percent <= 100:
        raise ValueError("A kedvezmény 0 és 100 közötti lehet.")
    return round(price * (100 - percent) / 100)
