
class Employee:
    def __init__(self, name, department, base_salary):
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary


class FullTimeEmployee(Employee):
    def __init__(self, name, department, base_salary, hra, da, bonus):
        super().__init__(name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, name, department, hourly_rate, hours_worked):
        super().__init__(name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, name, department, stipend, attendance_factor):
        super().__init__(name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


# Creating mixed employee objects
employees = [
    FullTimeEmployee("Rahul", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee("Aman", "Accounts", 300, 80),
    Intern("Priya", "HR", 10000, 0.9)
]

# Polymorphic payroll report
total_expenditure = 0

print("\n========== MONTHLY PAYROLL REPORT ==========")

for emp in employees:
    salary = emp.calculate_salary()

    print("\nEmployee Name:", emp.name)
    print("Department:", emp.department)
    print("Monthly Salary: Rs.", salary)

    total_expenditure += salary

print("\n============================================")
print("Total Employees:", len(employees))
print("Total Monthly Expenditure: Rs.", total_expenditure)
print("============================================")
