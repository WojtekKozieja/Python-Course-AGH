from python1course.zajecia04.fleet.ambulance import Ambulance
from python1course.zajecia04.operations import *
from python1course.zajecia04.personnel import *


def run_application():
    # Zdefiniowanie naszych zasobów
    ambulance1 = Ambulance(
        "Type A", "available", (50.095340, 18.920282), ["Defibrillator", "Oxygen tank"]
    )
    ambulance2 = Ambulance(
        "Type B", "on mission", (50.095340, 19.920282), ["Stretcher", "First Aid Kit"]
    )

    # employee1 = Employee("John", "Doe", 12000.0)
    # employee2 = Employee("Jane", "Smith", 8000.0)

    driver1 = Driver("Mike", "Johnson", 10000.0, "DL12345", ["BLS"])  # 125,
    # driver2 = Driver("Anna", "Brown", 11500.0, "DL12346", ["ALS", "PHTLS"])  # 126,

    # Sprawdzenie czy to czasem nie są te same karetki
    if ambulance1 == ambulance2:
        raise ValueError("To są te same karetki!")

    # Stworzenie kolejki
    queue = IncidentQueue()

    # Zaraportowanie 2 zgłoszeń
    incident1 = Incident(
        "Power outage in sector 4", "low", "Waldus", "+48 123 456 789", "Warszawa"
    )
    incident2 = Incident(
        "Fire alarm in building 21", "high", "Ferdek", "+48 987 654 321", "Krakow"
    )
    queue += incident1
    queue += incident2

    # Wypisz wszystkie zgłoszenia
    print("Aktualne zgłoszenia:")
    print(queue)

    # Daj kierowcy podwyżkę za super zasługi
    print(f"Przed podwyżką: {driver1.display_info()}")
    driver1.update_salary(15000.12)
    print(f"Po podwyżce: {driver1.display_info()}")


if __name__ == "__main__":
    run_application()
