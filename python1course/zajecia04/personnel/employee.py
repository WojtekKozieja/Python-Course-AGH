class Employee:
    __max_id = 0

    # tutaj zaimplementuj klasę Employee
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.employee_id = self.get_next_id()
        self.salary = salary
        # super().__init__(**kwargs)

    def display_info(self):
        return (
            f"Employee ID: {self.employee_id}, "
            f"Name: {self.first_name} {self.last_name}, Salary: {self.salary} zł"
        )

    def update_salary(self, new_salary):
        self.salary = new_salary
        print(f"Updated salary: {self.salary}")

    def __str__(self):
        return f"Employee({self.first_name} {self.last_name}, ID: {self.employee_id})"

    def __repr__(self):
        return (
            f"Employee('{self.first_name}', '{self.last_name}', {self.employee_id}, "
            f"{self.salary})"
        )

    @classmethod
    def get_next_id(cls):
        Employee.__max_id += 1
        return Employee.__max_id


if __name__ == "__main__":
    employee1 = Employee("Marek", "Psikuta", 7635.32)
    print(employee1.first_name)

    print(employee1.display_info())
    employee1.update_salary(8694.12)
    # print(employee1.__str__)
    print(
        employee1
    )  # jakby nie było funkcji __str__ to by wydrukowalo funkcje __repr__
    # (mozna dodac jeszcze str analogicznie jak w nastepnym kroku)
    # print(employee1.__repr__)
    print(repr(employee1))
