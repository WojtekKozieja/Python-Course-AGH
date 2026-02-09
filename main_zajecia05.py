from pathlib import Path

from python1course.zajecia05.fibonacci import *
from python1course.zajecia05.file_lock import *
from python1course.zajecia05.generator import *


def run_application():
    try:
        interowanie10 = FibonacciIterator(10)
        i = 0
        while i < 10:
            print(next(interowanie10))
            i += 1
        # print(next(interowanie10)) # do testowania wyjatku
    except StopIteration:
        print("ERROR: koniec iteratora")

    # dnitygodnia = DniTygodnia()

    w = DniTygodnia()
    print(next(w))
    print(next(w))
    print(next(w))
    print(next(w))
    print(next(w))

    w = (
        DniTygodnia()
    )  # zrestartowac generator mozemy "przypisujac od nowa funkcje do zmiennej"
    print(next(w))
    print(next(w))
    print(next(w))

    # Przykład 1: Normalne użycie
    with FileLock("data.txt"), Path.open("data.txt", "a") as f:
        f.write("Dane\n")
        # Plik lock zostanie automatycznie usunięty po wyjściu z bloku with

    # Przykład 2: Sprawdzenie czy lock został utworzony
    lock_path = Path("data.txt.lock")
    with FileLock("data.txt"):
        print(f"Czy plik lock istnieje? {lock_path.exists()}")  # True
        # Operacje na pliku
    print(f"Czy plik lock istnieje po wyjściu? {lock_path.exists()}")  # False

    # Przykład 3: Timeout - jeśli plik jest już zablokowany
    # Sztucznie tworzymy plik lock, symulując sytuację gdy inny proces go trzyma:
    lock_file = Path("data.txt.lock")
    lock_file.touch()  # Tworzymy plik lock
    # sleep(10)
    # Teraz próbujemy uzyskać lock - to spowoduje TimeoutError,
    # bo plik lock już istnieje i nie zostanie zwolniony w ciągu 2 sekund:
    with FileLock("data.txt", timeout=2):
        # Ten kod się nie wykona, bo TimeoutError zostanie zgłoszony
        pass
    # sleep(10)
    # Pamiętaj, żeby usunąć sztucznie utworzony plik lock po teście:
    lock_file.unlink()


if __name__ == "__main__":
    run_application()
