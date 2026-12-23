"""Névjegyek gyűjteménye, amely magától ment (12. fejezet)."""

import csv
import json
from collections.abc import Iterator
from dataclasses import asdict
from pathlib import Path

from contact import Contact


class PhoneBook:
    """Telefonkönyv JSON-fájlban."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._contacts = self._load()

    def __len__(self) -> int:
        return len(self._contacts)

    def __iter__(self) -> Iterator[Contact]:
        return iter(sorted(self._contacts, key=lambda item: item.name))

    def add(self, contact: Contact) -> None:
        """Felvesz egy névjegyet, és ment."""
        self._contacts.append(contact)
        self.save()

    def remove(self, contact: Contact) -> None:
        """Töröl egy névjegyet, és ment."""
        self._contacts.remove(contact)
        self.save()

    def find(self, query: str) -> list[Contact]:
        """Visszaadja a találatokat névsorban."""
        return [contact for contact in self if contact.matches(query)]

    def save(self) -> None:
        """JSON-fájlba menti a névjegyeket."""
        data = [asdict(contact) for contact in self]
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def export_csv(self, path: Path) -> None:
        """Excelben is megnyitható CSV-fájlt készít."""
        with open(path, "w", encoding="utf-8-sig", newline="") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(["Név", "Telefonszám", "E-mail"])
            for contact in self:
                writer.writerow([contact.name, contact.phone, contact.email])

    def _load(self) -> list[Contact]:
        try:
            with open(self.path, encoding="utf-8") as file:
                return [Contact(**data) for data in json.load(file)]
        except FileNotFoundError:
            return []
