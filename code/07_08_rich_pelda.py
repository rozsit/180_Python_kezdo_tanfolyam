# 7.8 lecke: Külső csomag használata
# Előbb telepítsd a virtuális környezetbe: python -m pip install rich

from rich.console import Console
from rich.table import Table

table = Table(title="Készlet")
table.add_column("Termék")
table.add_column("Darab", justify="right")

table.add_row("alma", "12")
table.add_row("körte", "5")
table.add_row("szilva", "30")

Console().print(table)
