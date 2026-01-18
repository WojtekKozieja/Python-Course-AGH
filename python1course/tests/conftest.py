import pytest

from python1course.zajecia06.kino import *


@pytest.fixture
def cinema_hall():
    slownik = {k: list(range(1, 6)) for k in ["A", "B", "C", "D", "E"]}
    kino = Kino(slownik)
    kino.rezerwacja("E1", "Wojtek", "Kozieja")
    kino.rezerwacja("A2", "Arnold", "Boczek")
    kino.rezerwacja("B5", "Marian", "Pazdzioch")
    kino.rezerwacja("C3", "Jan", "Kowalski")
    return kino
