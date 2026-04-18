from .employee import Employee


class Driver(Employee):
    # tutaj zaimplementuj klasę Driver
    def __init__(self, first_name, last_name, salary, license_number, qualifications):
        super().__init__(first_name, last_name, salary)  # employee_id,
        self.license_number = license_number
        self.qualifications = qualifications

    def display_info(self):
        qualifications_joined = ", ".join(self.qualifications)
        return (
            f"Driver ID: {self.employee_id}, Name: {self.first_name} {self.last_name}, "
            f"Salary: {self.salary}, License Number: {self.license_number}, "
            f"Qualifications: {qualifications_joined}"
        )

    def __str__(self):
        return (
            f"Driver({self.first_name} {self.last_name}, ID: {self.employee_id}, "
            f"License: {self.license_number})"
        )

    def __repr__(self):
        return (
            f"Driver('{self.first_name}', '{self.last_name}', {self.employee_id}, "
            f"{self.salary}, '{self.license_number}', {self.qualifications})"
        )


# Uruchomienie tego kodu: python -m python1course.zajecia04.personnel.driver
if __name__ == "__main__":
    driver1 = Driver("Jane", "Smith", 12000.00, "LIC1001", ["BLS"])
    print(driver1.display_info())

    # moje wywolywanie
    print("\n----------------------------------------\n")
    driver3 = Driver(
        "Marek", "Psikuta", 7635.32, "abc-123", ["qual1", "qual2", "qual3"]
    )

    print(driver1.display_info())
    print(driver1)
    print(repr(driver1))
    driver2 = Driver("Anna", "Brown", 11500.0, "DL12346", ["ALS", "PHTLS"])
