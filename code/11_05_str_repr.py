# 11.5 lecke: Szép kiírás: __str__ és __repr__
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Mire jó? ---
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age


print(Dog("Bodri", 4))


# --- __str__: az embernek ---
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age} éves)"


bodri = Dog("Bodri", 4)
print(bodri)
print(f"A kutyám: {bodri}")


# --- __repr__: a programozónak ---
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age} éves)"

    def __repr__(self):
        return f"Dog({self.name!r}, {self.age})"


dogs = [Dog("Bodri", 4), Dog("Morzsa", 9)]
print(dogs)
print(dogs[0])


# --- További különleges metódusok ---
class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)

    def __contains__(self, song):
        return song in self.songs


party = Playlist(["Tavasz", "Nyár", "Ősz"])
print(len(party))
print("Nyár" in party)
