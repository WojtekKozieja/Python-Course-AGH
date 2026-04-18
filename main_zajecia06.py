from python1course.zajecia06.dekorator import *
from python1course.zajecia06.kino import *

try:
    lista = [2]
    slownik = {k: list(range(1, 11)) for k in ["A", "B", "C", "D", "E", "F"]}

    kino = Kino(slownik)
    kino.rezerwacja("A1", "Wojtek", "Kozieja")
    kino.rezerwacja("A2", "Wojtek", "Malysz")
    kino.anulowanie("A2", "Wojtek", "Malysz")

    # sprawdzanie wyjatkow
    # kino.rezerwacja("A2", "Wojtek", "Kozieja")
    # kino.rezerwacja("A2", "Wojtek", "Kowalski")
    # kino.rezerwacja("A11", "Wojtek", "Kowalski")
    # kino.anulowanie("A2", "Wojtek", "Kozieja2")
    # kino.anulowanie("A2", "Wojtek", "Kozieja2")

    print(str(kino))
except MultipleUserError:
    print(
        "ERROR: nie mozna przypisac wiecej niz jednego siedzenia "
        "do pojedynczego uztkownika"
    )
except SitReservetedError:
    print("ERROR: miejsce niedostepne (juz zarezerwowane)")
except ValueError as e:
    print(f"ERROR: {e}")
except LackOfSit as e:
    print(f"ERROR: {e}")
except CancelingError:
    print("ERROR: miejsce nie jest zarezerwowane lub zle imie/nazwisko")

print("\n\ndekorator(mierzenie czasu)")
funkcja()
funkcja(unit="microseconds")

klasa1 = Klasa()
klasa1.metoda()
