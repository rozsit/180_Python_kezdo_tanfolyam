# 6.5 lecke: Sok lehetőség: match
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
choice = "2"

match choice:
    case "1":
        print("Számlázás")
    case "2":
        print("Hibabejelentés")
    case "3":
        print("Új előfizetés")
    case _:
        print("Tartsa a vonalat!")


# --- Több érték egy ágban ---
day = "szombat"

match day:
    case "szombat" | "vasárnap":
        print("Pihenés")
    case "péntek":
        print("Mindjárt hétvége")
    case _:
        print("Munkanap")
