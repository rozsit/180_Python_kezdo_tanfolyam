"""Egyetlen névjegy adatai és szabályai (12. fejezet)."""

from dataclasses import dataclass


class InvalidPhoneError(ValueError):
    """A megadott szöveg nem telefonszám."""


def clean_phone(text: str) -> str:
    """Kiszedi az elválasztó jeleket, és ellenőrzi a számot."""
    for character in " -/()":
        text = text.replace(character, "")
    if not text.removeprefix("+").isdigit() or not 8 <= len(text) <= 15:
        raise InvalidPhoneError("Ez nem tűnik telefonszámnak.")
    return text


@dataclass
class Contact:
    """Egy névjegy: név, telefonszám és elhagyható e-mail cím."""

    name: str
    phone: str
    email: str = ""

    def __post_init__(self) -> None:
        self.name = " ".join(self.name.split()).title()
        if not self.name:
            raise ValueError("A név nem lehet üres.")
        self.phone = clean_phone(self.phone)

    def __str__(self) -> str:
        return f"{self.name:<20}{self.phone:<16}{self.email}"

    def matches(self, query: str) -> bool:
        """Megmondja, szerepel-e a szöveg a névben vagy a számban."""
        return query.lower() in self.name.lower() or query in self.phone
