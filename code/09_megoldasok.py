# 9. fejezet: Megoldások
# Először mindig próbáld meg egyedül! Többféle jó megoldás is létezik.


# --- 9.2 lecke, 1. feladat: Módosítás ---
def edit_contact(contacts: dict[str, dict[str, str]]) -> None:
    """Átírja egy meglévő névjegy telefonszámát."""
    name = ask_text("Kinek a száma változott? ").title()
    if name not in contacts:
        print("Nincs ilyen név.")
        return
    contacts[name]["phone"] = ask_phone("Új telefonszám: ")
    print("Módosítva.")


# --- 9.2 lecke, 2. feladat: Biztonsági másolat ---
def save_with_backup(contacts: dict[str, dict[str, str]]) -> None:
    """Elmenti a régi fájl másolatát, majd az új adatokat."""
    if DATA_PATH.exists():
        backup_path = BASE_DIR / "contacts_backup.json"
        old_text = DATA_PATH.read_text(encoding="utf-8")
        backup_path.write_text(old_text, encoding="utf-8")
    save_contacts(contacts)


# --- 9.2 lecke, 3. feladat: Magyar névsor ---
def hungarian_key(name: str) -> str:
    """Ékezet nélküli, kisbetűs alak a rendezéshez."""
    accents = str.maketrans("áéíóöőúüű", "aeiooouuu")
    return name.lower().translate(accents)


names = ["Zöld Pál", "Ádám Éva", "Kiss Anna"]
print(sorted(names, key=hungarian_key))

# A print_contacts() függvényben így használd:
# for name in sorted(contacts, key=hungarian_key):
#     data = contacts[name]
