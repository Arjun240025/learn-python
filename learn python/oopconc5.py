class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, dept, name, salary):
        super().__init__(name, salary)
        self.dept = dept

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.dept)

m1 = Manager("CSE", "John", 25000)
m1.display()