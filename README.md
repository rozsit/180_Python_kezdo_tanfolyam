# 🐍 Python kezdő tanfolyam

Magyar nyelvű Python-tanfolyam azoknak, akik még soha nem programoztak.
Az első sortól az osztályokig vezet, és végig a magyarázaton van a hangsúly, nem a kód mennyiségén.

- **13 fejezet, 68 lecke**, kb. 300 oldal
- Windows és macOS, **Visual Studio Code**
- Hétköznapi példák, ábrák, tipikus hibák
- Feladatok minden leckéhez, megoldásokkal
- Minden példa letölthető `.py` fájlként

## Tartalom

| # | Fejezet | Miről szól? |
|---|---------|-------------|
| 1 | Elmélet | Mi a program, mi történik a gépben, mire jó a Python |
| 2 | A Python telepítése | Telepítés Windowsra és macOS-re, az első parancsok |
| 3 | VS Code | Telepítés, mappák és fájlok, az első program |
| 4 | Alapok | Kiírás, változók, PEP 8, adattípusok, műveletek, f-string |
| 5 | Adatszerkezetek | Lista, tuple, halmaz, szótár |
| 6 | Vezérlés | `if`, `match`, `for`, `while`, list comprehension, számkitaláló játék |
| 7 | Függvények | Paraméterek, `return`, hatókör, lambda, modulok, virtuális környezet |
| 8 | Hiba- és fájlkezelés | `try`/`except`, fájlok, `pathlib`, CSV és JSON |
| 9 | Projekt: telefonkönyv | Egy teljes program tervezése és megírása függvényekkel |
| 10 | Haladó függvények | `*args`, `**kwargs`, zárványok, rekurzió, dekorátor |
| 11 | Osztályok | Osztály és példány, metódusok, property, öröklés, `dataclass` |
| 12 | Záró projekt | A telefonkönyv újra, osztályokkal |
| 13 | Merre tovább? | Szálak, queue, pytest, Git, további irányok |

## Mappaszerkezet

```
python_kurzus/
├── Python_kezdo_tanfolyam.docx   ← a teljes tananyag
├── 01_fejezet/
├── 02_fejezet/
│   ...
└── 13_fejezet/
```

A fájlnevekben az első szám a fejezet, a második a lecke:
a `07_03_return.py` például a 7.3 leckéhez tartozik.
Minden fejezetben van egy `NN_megoldasok.py` fájl a feladatok megoldásaival.

## Hogyan használd?

1. Töltsd le a tárolót: zöld **Code** gomb → **Download ZIP**, vagy:
   ```
   git clone https://github.com/rozsit/180_Python_kezd-_tanfolyam.git
   ```
2. Nyisd meg a `Python_kezdo_tanfolyam.docx` fájlt, és kezdd az 1. fejezettel.
3. A példákat a VS Code-ban futtasd az adott fejezet mappájából.

**Tipp:** a kódot ne csak másold, hanem gépeld be! Így tanulsz a legtöbbet.
A megoldásokat csak azután nézd meg, hogy megpróbáltad egyedül.

## Követelmények

- **Python 3.10** vagy újabb (a példák Python 3.15-ön tesztelve)
- **Visual Studio Code** a Python bővítménnyel
- A 7. és a 13. fejezet néhány példájához külső csomag kell (`rich`, `pytest`).
  A telepítést a tananyag lépésről lépésre bemutatja.

## Szerző

**Rózsahegyi Tamás**, 2026

Ha hibát találsz, vagy javaslatod van, nyiss egy [Issue-t](../../issues).

## Licenc

Kód: MIT, tananyag: CC BY-NC 4.0
