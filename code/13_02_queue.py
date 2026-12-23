# 13.1 lecke: Feladatsor (queue)
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

import queue
import threading
import time


def worker(jobs):
    while True:
        job = jobs.get()  # ha üres a sor, itt vár
        time.sleep(0.1)
        print("Kész:", job)
        jobs.task_done()


jobs = queue.Queue()
threading.Thread(target=worker, args=(jobs,), daemon=True).start()

for name in ["számla", "levél", "jelentés"]:
    jobs.put(name)

print("Minden feladat a sorban van.")
jobs.join()  # megvárjuk, amíg a sor kiürül
print("Végeztünk.")
