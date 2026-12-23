# 13.1 lecke: Több szálon egyszerre
# A # jellel kezdődő sorok megjegyzések: neked szólnak, a Python átugorja őket.

import threading
import time


def download(name, seconds):
    print(f"{name}: indul")
    time.sleep(seconds)  # valódi letöltés helyett csak várunk
    print(f"{name}: kész")


start = time.perf_counter()

threads = [
    threading.Thread(target=download, args=("kép", 0.3)),
    threading.Thread(target=download, args=("zene", 0.6)),
    threading.Thread(target=download, args=("film", 0.9)),
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()  # megvárjuk, amíg végez

print(f"Összesen: {time.perf_counter() - start:.1f} másodperc")
