# from python1course.zajecia07.cinema import *
from python1course.zajecia07.utils.logging import get_logger

logger = get_logger(__name__)


class MultipleUserError(Exception):
    pass


class SitReservetedError(Exception):
    pass


class LackOfSit(Exception):
    pass


class CancelingError(Exception):
    pass


class Kino:
    def __init__(self, miejsca):
        self.miejsca = miejsca
        self.zarezerwowane = {}

    def rezerwacja(self, siedzenie, imie, nazwisko):
        name = imie + " " + nazwisko
        logger.debug(f"imie i nazwisko: {name}; siedzenie: {siedzenie}")
        row = siedzenie[0]
        col = int(siedzenie[1:])
        # sprawdzanie czy sa jakiekolwiek wolne miejsca
        if all(check == [] for check in self.miejsca.values()):
            logger.error("nieudana operacja")
            raise LackOfSit("Brak wolnych miejsc")

        # sprawdzanie czy mozna zarezerwowac dane miejsce
        if name in self.zarezerwowane.values():
            raise MultipleUserError
        elif siedzenie in self.zarezerwowane:
            logger.warning("mijesce jest zajete")
            raise SitReservetedError

        # rezerwowanie
        if row in self.miejsca:
            if col in self.miejsca[row]:
                self.zarezerwowane[siedzenie] = name
                self.miejsca[row].remove(col)
                logger.info("sukces")
            else:
                logger.error("nieudana operacja")
                raise ValueError("nie ma takiego miejsca")
        else:
            logger.error("nieudana operacja")
            raise ValueError("nie ma takiego miejsca")

    def __str__(self):
        return (
            f"wolne miejsca: {self.miejsca} \n\n"
            f"miejsca zarezerwowane: {self.zarezerwowane}"
        )

    def anulowanie(self, siedzenie, imie, nazwisko):
        name = imie + " " + nazwisko
        if not (
            (siedzenie in self.zarezerwowane)
            and (name == self.zarezerwowane[siedzenie])
        ):
            logger.error("nieudana operacja")
            raise CancelingError

        self.miejsca[siedzenie[0]].append(int(siedzenie[1:]))
        del self.zarezerwowane[siedzenie]
        logger.info("sukces")


if __name__ == "__main__":
    try:
        lista = [2]
        slownik = {k: list(range(1, 11)) for k in ["A", "B", "C", "D", "E", "F"]}

        kino = Kino(slownik)
        kino.rezerwacja("A1", "Wojtek", "Kozieja")
        kino.rezerwacja("B2", "Wojtek", "Kozieja2")
        kino.anulowanie("B2", "Wojtek", "Kozieja2")

        # sprawdzanie wyjatkow
        # kino.rezerwacja("A2", "Wojtek", "Kozieja")
        # kino.rezerwacja("A2", "Wojtek", "Kowalski")
        # kino.rezerwacja("A11", "Wojtek", "Kowalski")
        # kino.anulowanie("A2", "Wojtek", "Kozieja2")
        # kino.anulowanie("A2", "Wojtek", "Kozieja2")

        print(str(kino))

    except MultipleUserError:
        print(
            "ERROR: nie mozna przypisac wiecej "
            "niz jednego siedzenia do pojedynczego uztkownika"
        )
    except SitReservetedError:
        print("ERROR: miejsce niedostepne (juz zarezerwowane)")
    except ValueError as e:
        print(f"ERROR: {e}")
    except LackOfSit as e:
        print(f"ERROR: {e}")
    except CancelingError:
        print("ERROR: miejsce nie jest zarezerwowane lub zle imie/nazwisko")
