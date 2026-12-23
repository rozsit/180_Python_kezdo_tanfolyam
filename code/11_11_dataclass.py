# 11. fejezet, ráadás: dataclass
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

from dataclasses import dataclass, field


# --- Ráadás: dataclass ---
@dataclass
class Contact:
    """Egy névjegy."""

    name: str
    phone: str
    email: str = ""
    tags: list[str] = field(default_factory=list)


anna = Contact("Kiss Anna", "+36301234567")
anna.tags.append("család")

print(anna)
print(anna == Contact("Kiss Anna", "+36301234567", tags=["család"]))
