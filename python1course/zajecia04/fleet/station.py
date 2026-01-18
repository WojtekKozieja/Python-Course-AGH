from abc import ABC, abstractmethod
from math import sqrt

from ..personnel.driver import Driver
from ..personnel.employee import Employee
from .ambulance import Ambulance


class BaseStation(ABC):
    @abstractmethod
    def is_ambulance_available(self):
        pass

    @abstractmethod
    def get_station_info(self):
        pass


class Station(BaseStation):  # Ambulance, Driver, BaseS):
    __max_id = 0
    """def __init__(self, x, y, vehicle_type, status, location, medical_equipment,
        first_name, last_name,  salary, license_number, qualifications):
        super().__init__( vehicle_type = vehicle_type,
                          status = status,
                          location = location,
                          medical_equipment = medical_equipment,
                          first_name = first_name,
                          last_name = last_name,
                          salary = salary,
                          license_number = license_number,
                          qualifications = qualifications )"""

    def __init__(
        self, location, ambulance: Ambulance, driver: Driver, employee: Employee
    ):
        self.ambulance = ambulance
        self.driver = driver
        self.employee = employee

        self.__max_id = self.get_next_id()
        self.location = location

    @classmethod
    def get_next_id(cls):
        Station.__max_id += 1
        return Station.__max_id

    def is_ambulance_available(self):
        """
        if self.ambulance.status == "Available":
            return True
        else:
            return False
        """
        return self.ambulance.status == "Available"

    def get_station_info(self):
        return f"location of station: {self.location}, \n{self.ambulance.__str__()}, \
        \n{self.driver.display_info()}, \n{self.employee.display_info()}"

    def is_ambulance_at_station(self):
        """if (
            self.location[0] == self.ambulance.location[0]
            and self.location[1] == self.ambulance.location[1]
        ):
            return True
        else:
            return False"""
        return (
            self.location[0] == self.ambulance.location[0]
            and self.location[1] == self.ambulance.location[1]
        )

    @staticmethod
    def calculate_distance(loc1, loc2):
        distance = sqrt((loc1[0] - loc2[0]) ** 2 + (loc1[1] - loc2[1]) ** 2)
        return distance


if __name__ == "__main__":
    employee1 = Employee("Marek", "Psikuta", 7635.32)
    driver1 = Driver("Jane", "Smith", 12000.00, "LIC1001", ["BLS"])
    ambulance1 = Ambulance(
        vehicle_type="AZ124",
        status="Available",
        location=(50.095340, 19.920282),
        medical_equipment=["defibrillator", "stretcher"],
    )

    stacja = Station((42.5454, 45.6546), ambulance1, driver1, employee1)
    # stacja = Station(1,2,"tfz123","Available",(50.432434, 54.43244),\
    # ['1','2','3'],"Jarek","Nowak",5435,"tl5433",["qual1", "qual2"])
    # print(stacja.vehicle_type)
    # print(stacja.__dict__)
    print(stacja.is_ambulance_available())
    print(stacja.get_station_info())
    stacja.is_ambulance_at_station()

    # Tworzenie stacji
    station2 = Station(
        location=(10, 20), ambulance=ambulance1, driver=driver1, employee=employee1
    )
    # Sprawdzenie czy karetka jest na stacji (lokalizacja się zgadza)
    print(station2.is_ambulance_at_station())  # True/False

    # Sprawdzenie czy karetka jest dostępna
    # Karetka jest dostępna gdy:
    # - Jest na stacji (lokalizacja się zgadza)
    # - Jest w stanie "available" (nie jest w drodze, nie jest na miejscu zdarzenia)
    print(station2.is_ambulance_available())  # True/False
