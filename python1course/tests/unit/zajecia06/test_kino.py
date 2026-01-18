# from python1course.tests.conftest import * conftest nie trzeba
# importowac bo od razu jest dostepne w biezacym katalogu i podkatalogach
import pytest

from python1course.zajecia06.kino import *


@pytest.mark.parametrize(
    "seat, FirstName, LastName",
    [
        ("C4", "Halina", "Kiepska"),
        ("E5", "Ferdynant", "Kiepski"),
        ("B3", "Waldemar", "Kiepski"),
        ("A4", "Helena", "Pazdzioch"),
    ],
)
def test_rezerwacja(cinema_hall, seat, FirstName, LastName):
    cinema_hall.rezerwacja(seat, FirstName, LastName)
    assert seat in cinema_hall.zarezerwowane


@pytest.mark.parametrize(
    "seat, FirstName, LastName",
    [
        ("E1", "Halina", "Kiepska"),
        ("A2", "Ferdynant", "Kiepski"),
        ("B5", "Waldemar", "Kiepski"),
        ("C3", "Helena", "Pazdzioch"),
    ],
)
def test_double_reservation_seat(
    cinema_hall, seat, FirstName, LastName
):  # rezerwacja dwa razy tego samego miejsca
    with pytest.raises(SitReservetedError):
        cinema_hall.rezerwacja(seat, FirstName, LastName)


@pytest.mark.parametrize(
    "seat, FirstName, LastName",
    [
        ("C4", "Wojtek", "Kozieja"),
        ("E5", "Arnold", "Boczek"),
        ("B3", "Marian", "Pazdzioch"),
        ("A4", "Jan", "Kowalski"),
    ],
)
def test_double_reservation_person(
    cinema_hall, seat, FirstName, LastName
):  # podwojna rezerwacja przez ta sama osobe
    with pytest.raises(MultipleUserError):
        cinema_hall.rezerwacja(seat, FirstName, LastName)


@pytest.mark.parametrize(
    "seat, FirstName, LastName",
    [
        ("E1", "Wojtek", "Kozieja"),
        ("A2", "Arnold", "Boczek"),
        ("B5", "Marian", "Pazdzioch"),
        ("C3", "Jan", "Kowalski"),
    ],
)
def test_anulowanie(cinema_hall, seat, FirstName, LastName):
    cinema_hall.anulowanie(seat, FirstName, LastName)
    assert seat not in cinema_hall.zarezerwowane


@pytest.mark.parametrize(
    "seat, FirstName, LastName",
    [
        ("A3", "Wojtek", "Kozieja"),
        ("A2", "Marian", "Pazdzioch"),
        ("C4", "Adam", "Kowalski"),
        ("C3", "Karol", "Nowak"),
    ],
)
def test_anulowanie_zle_dane(cinema_hall, seat, FirstName, LastName):
    with pytest.raises(CancelingError):
        cinema_hall.anulowanie(seat, FirstName, LastName)
