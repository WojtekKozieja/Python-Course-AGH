from time import sleep

from ..fleet import *
from ..personnel import *
from . import *


class IncidentManager:
    def __init__(self, station: list[Station]):
        self._lista = Station
        self.stations = station
        self.incidents = IncidentQueue()

    def add_incident(self, incident):
        self.incidents += incident
        return

    def assign_ambulance(self, incident):
        lista = self.get_available_ambulances()
        distance = Station.calculate_distance((lista[0]).location, incident.location)
        to_assign_amb = lista[0]
        for ambulance in lista:
            temp = Station.calculate_distance(
                ambulance.location, incident.location
            )  # sqrt((self.ambulance.location[0]-self.incident.location[0])^2 + \
            # (ambulance.location[1]-incident.location[1])^2)
            if temp < distance:
                distance = temp
                to_assign_amb = ambulance
        to_assign_amb.status = "On_mission"
        incident.update_status("assigned")

    @staticmethod
    def calculate_priority_score(incident):
        priority = 0
        if incident.priority == "critical":
            priority = 40
        elif incident.priority == "high":
            priority = 30
        elif incident.priority == "medium":
            priority = 20
        else:
            priority = 10

        priority += incident.get_age_in_minutes()
        return priority

    def get_available_ambulances(self):
        lista = []
        for station in self.stations:
            # print(station.ambulance)
            # for ambulance in station.ambulance: #bez tego tez moze byc
            # bo chyba jest tak ze w kazdej stacji jest tylko jedna kartka
            if station.ambulance.status == "Available":
                lista.append(station.ambulance)
        return lista

    def get_incidents_by_status(self, status):
        lista = []
        for incident in self.incidents:
            if incident.incident_status == status:
                lista.append(incident)
        return lista

    def get_statistics(self):
        lista = self.get_incidents_by_status("assigned")
        liczba = len(lista)
        difference = 0
        for incident in lista:
            difference += incident.get_age_in_minutes()
        difference /= liczba
        return [liczba, difference]


if __name__ == "__main__":
    employee1 = Employee("Marek", "Psikuta", 7635.32)
    driver1 = Driver("Jane", "Smith", 12000.00, "LIC1001", ["BLS"])
    ambulance1 = Ambulance(
        vehicle_type="AZ124",
        status="Available",
        location=(50.095340, 19.920282),
        medical_equipment=["defibrillator", "stretcher"],
    )

    station1 = Station(
        location=(42.5454, 45.6546),
        ambulance=ambulance1,
        driver=driver1,
        employee=employee1,
    )

    employee2 = Employee("Wacław", "Peszko", 5935.32)
    driver2 = Driver("Ola", "Nowak", 5430.00, "WIC1211", ["BWC"])
    ambulance2 = Ambulance(
        vehicle_type="BE124",
        status="Available",
        location=(50.095340, 19.920282),
        medical_equipment=["defibrillator", "stretcher"],
    )

    station2 = Station(
        location=(10, 20), ambulance=ambulance2, driver=driver2, employee=employee2
    )
    manager = IncidentManager([station1, station2])
    incident1 = Incident(
        "Fire",
        priority="critical",
        reporter_name="Jan",
        location=(14, 45),
        phone_number=123456789,
    )
    incident2 = Incident(
        "Injury",
        priority="medium",
        reporter_name="Jessica",
        location=(54, 23),
        phone_number=987654321,
    )

    # Dodawanie incydentów (wykorzystuje operator += z IncidentQueue)
    manager.add_incident(incident1)
    manager.add_incident(incident2)
    sleep(90)
    # Wykorzystanie magicznych metod IncidentQueue
    print(len(manager.incidents))  # Liczba incydentów
    print(incident1 in manager.incidents)  # Sprawdzenie przynależności

    # Wyszukiwanie incydentu po ID (wykorzystuje __call__)
    found_incident = manager.incidents(incident1.id)

    # Iteracja przez incydenty
    for incident in manager.incidents:
        print(incident)

    # Automatyczne przydzielanie karetek
    manager.assign_ambulance(incident1)
    print(incident1.incident_status)  # "assigned" - status został zaktualizowany

    manager.assign_ambulance(incident2)
    print(incident2.incident_status)  # "assigned"

    # Pobranie incydentów o danym statusie
    reported_incidents = manager.get_incidents_by_status(
        "reported"
    )  # Incydenty czekające
    assigned_incidents = manager.get_incidents_by_status(
        "assigned"
    )  # Incydenty z przydzieloną karetką

    # Sprawdzenie statystyk
    stats = manager.get_statistics()
    print(stats)
