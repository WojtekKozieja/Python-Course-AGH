class Employee:
    # tutaj zaimplementuj klasę Employee
    def __init__(self, first_name, last_name, employee_id, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.employee_id = employee_id
        self.salary = salary

    def display_info(self):
        print(f"Employee ID: {self.employee_id}, Name: {self.first_name} {self.last_name}, Salary: {self.salary} zł")

    def update_salary(self, new_salary):
        self.salary = new_salary
        print(f"Updated salary: {self.salary}")

    def __str__(self):
        return f"Employee({self.first_name} {self.last_name}, ID: {self.employee_id})"

    def __repr__(self):
        return f"Employee('{self.first_name}', '{self.last_name}', {self.employee_id}, {self.salary})"

if __name__ == "__main__":
    employee1 = Employee("Marek", "Psikuta", 1, 7635.32)
    print(employee1.first_name)

    employee1.display_info()
    employee1.update_salary(8694.12)
    #print(employee1.__str__)
    print(employee1) #jakby nie było funkcji __str__ to by wydrukowalo funkcje __repr__ (mozna dodac jeszcze str analogicznie jak w nastepnym kroku)
    #print(employee1.__repr__)
    print(repr(employee1))    
