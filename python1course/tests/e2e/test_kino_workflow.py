from python1course.zajecia06.kino import *
import pytest

def test_full_reservation_workflow(cinema_hall):
    
    cinema_hall.rezerwacja("A1", "Julia", "Wrona")

    with pytest.raises(SitReservetedError):
        cinema_hall.rezerwacja("A1", "Karolina", "Nowak")

    cinema_hall.anulowanie("A1", "Julia", "Wrona")
    cinema_hall.rezerwacja("A1", "Wacek", "Czech")

    assert cinema_hall.zarezerwowane["A1"] == "Wacek Czech"

