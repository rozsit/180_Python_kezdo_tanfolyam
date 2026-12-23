# 5.2 lecke: Lista metódusok
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Hozzáadás ---
shopping = ["tej", "kenyér"]

shopping.append("vaj")
print(shopping)

shopping.insert(0, "tojás")
print(shopping)

shopping.extend(["só", "liszt"])
print(shopping)


# --- Törlés ---
shopping = ["tej", "kenyér", "vaj", "só", "liszt"]

shopping.remove("vaj")  # érték alapján
print(shopping)

last_item = shopping.pop()  # az utolsót kiveszi és visszaadja
print(last_item)
print(shopping)

del shopping[0]  # index alapján
print(shopping)


# --- Rendezés ---
scores = [72, 95, 58, 88]

scores.sort()
print(scores)

scores.sort(reverse=True)  # csökkenő sorrend
print(scores)

scores = [72, 95, 58, 88]
ordered = sorted(scores)

print(ordered)
print(scores)


# --- Számolás és keresés ---
votes = ["igen", "nem", "igen", "igen"]

print(votes.count("igen"))
print(votes.index("nem"))


# --- Két név, egy lista ---
original = [1, 2, 3]
same_list = original
same_list.append(4)

print(original)

original = [1, 2, 3]
real_copy = original.copy()
real_copy.append(4)

print(original)
print(real_copy)


# --- Lista és szöveg ---
text = "alma,körte,szilva"
fruits = text.split(",")

print(fruits)
print(" és ".join(fruits))
