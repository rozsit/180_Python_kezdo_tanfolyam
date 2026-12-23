# 7.4 lecke: Hatókör: mi hol látszik?
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.


# --- Lokális változó ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# def make_message():
#     message = "Szia!"
#     return message
#
#
# print(make_message())
# print(message)


# --- Globális változó ---
city = "Szeged"


def show_city():
    print("Város:", city)


show_city()


# --- Azonos név, két külön változó ---
city = "Szeged"


def change_city():
    city = "Győr"
    print("Belül:", city)


change_city()
print("Kívül:", city)


# --- Módosítás kívülről ---
# Ez hibát ad. Töröld a sorok elejéről a # jelet, és nézd meg az üzenetet!
# counter = 0
#
#
# def increase():
#     counter += 1
#
#
# increase()


counter = 0


def increase():
    global counter
    counter += 1


increase()
increase()
print(counter)


def increase(counter):
    return counter + 1


counter = 0
counter = increase(counter)
counter = increase(counter)
print(counter)
