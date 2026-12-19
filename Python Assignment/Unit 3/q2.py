

# Unit 3 - Q3.2
# Employee Payroll System

class Employee:

    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.calculate_salary())


# Full Time Employee
class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 salary, hra, da, bonus):

        super().__init__(emp_id, name, department, salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


# Part Time Employee
class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 hourly_rate, hours):

        super().__init__(emp_id, name, department, 0)

        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


# Intern Employee
class Intern(Employee):

    def __init__(self, emp_id, name, department,
                 stipend, attendance):

        super().__init__(emp_id, name, department, 0)

        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


# Creating Objects
employees = [

    FullTimeEmployee(101, "Rahul", "IT", 30000, 5000, 3000, 2000),

    PartTimeEmployee(102, "Aman", "Sales", 500, 40),

    Intern(103, "Riya", "HR", 10000, 90)

]

total = 0

print("\n----- EMPLOYEE PAYROLL REPORT -----")

for emp in employees:

    emp.display_info()

    total += emp.calculate_salary()

    print("----------------------")

print("Total Monthly Expenditure:", total)
