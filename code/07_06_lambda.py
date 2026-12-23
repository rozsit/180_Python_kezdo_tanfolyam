# 7.6 lecke: Lambda és rendezés
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
def last_letter(word):
    return word[-1]


print(last_letter("alma"))
print((lambda word: word[-1])("alma"))


# --- Rendezés saját szempont szerint ---
words = ["banán", "kivi", "narancs", "őszibarack"]

print(sorted(words, key=len))
print(sorted(words, key=lambda word: word[-1]))


# --- Szótár rendezése érték szerint ---
scores = {"Anna": 72, "Béla": 95, "Cili": 88}

ranking = sorted(scores.items(), key=lambda item: item[1], reverse=True)

for place, (name, score) in enumerate(ranking, start=1):
    print(f"{place}. {name}: {score}")


# --- Szótárak listája ---
products = [
    {"name": "tej", "price": 450},
    {"name": "sajt", "price": 1290},
    {"name": "kifli", "price": 90},
]

cheapest = min(products, key=lambda product: product["price"])
print(cheapest["name"])

for product in sorted(products, key=lambda product: product["price"]):
    print(product["name"], product["price"])
