"""Áras segédfüggvények a 7.7 leckéhez."""

VAT_RATE = 27


def gross(net_price):
    """Visszaadja a bruttó árat egészre kerekítve."""
    return round(net_price * (100 + VAT_RATE) / 100)


def discounted(price, percent):
    """Visszaadja a kedvezményes árat egészre kerekítve."""
    return round(price * (100 - percent) / 100)


if __name__ == "__main__":
    # Ez csak akkor fut le, ha közvetlenül ezt a fájlt indítod el.
    print("Próba:", gross(1000), discounted(1000, 10))
