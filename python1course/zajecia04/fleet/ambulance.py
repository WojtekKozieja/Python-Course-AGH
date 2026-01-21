class Ambulance:
    __max_id = 0

    def __init__(self, vehicle_type, status, location, medical_equipment):
        self.id = self.get_next_id()
        self.vehicle_type = vehicle_type
        self.status = status  # e.g., "available", "on_mission", "servicing"
        self.location = location  # as (northing, easting)
        self.medical_equipment = medical_equipment  # List of medical equipment names
        # super().__init__(**kwargs)

    def update_location(self, new_location):
        self.location = new_location

    def __eq__(self, other):
        if not isinstance(other, Ambulance):
            return NotImplemented
        return self.id == other.id and self.vehicle_type == other.vehicle_type

    def __str__(self):
        return (
            f"Ambulance ID: {self.id}, Type: {self.vehicle_type}, "
            f"Status: {self.status}, Location: {self.location}, "
            f"Equipment: {', '.join(self.medical_equipment)}"
        )

    @classmethod
    def get_next_id(cls):
        cls.__max_id += 1
        return cls.__max_id


# Uruchomienie tej czesci jak zwyklego skryptu
if __name__ == "__main__":
    ambulance1 = Ambulance(
        vehicle_type="AZ124",
        status="Available",
        location=(50.095340, 19.920282),
        medical_equipment=["defibrillator", "stretcher"],
    )
    ambulance2 = Ambulance(
        vehicle_type="AZ2000",
        status="Available",
        location=(50.095340, 19.920282),
        medical_equipment=["defibrillator", "stretcher"],
    )
    ambulance1.update_location((23, 54))
    print(ambulance1.location)
    print(ambulance1 == ambulance2)
    print(ambulance1)
