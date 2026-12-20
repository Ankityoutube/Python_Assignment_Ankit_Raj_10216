# Name: Ankit Raj
# ERP: RU-25-10216
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<8} {self.name:<18} {self.department:<15} Rs. {self.calculate_salary():.2f}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = float(hra)
        self.da = float(da)
        self.bonus = float(bonus)

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = float(stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


employees = []

while True:
    print("\n--- EMPLOYEE PAYROLL SYSTEM ---")
    print("1. Add full-time employee")
    print("2. Add part-time employee")
    print("3. Add intern")
    print("4. Display payroll report")
    print("0. Exit")
    choice = input("Enter choice: ").strip()

    try:
        if choice == "0":
            break
        elif choice == "1":
            emp = FullTimeEmployee(
                input("Employee ID: "), input("Name: "), input("Department: "),
                float(input("Base salary: ")), float(input("HRA: ")),
                float(input("DA: ")), float(input("Bonus: "))
            )
            employees.append(emp)
            print("Full-time employee added.")
        elif choice == "2":
            emp = PartTimeEmployee(
                input("Employee ID: "), input("Name: "), input("Department: "),
                float(input("Hourly rate: ")), float(input("Hours worked: "))
            )
            employees.append(emp)
            print("Part-time employee added.")
        elif choice == "3":
            emp = Intern(
                input("Employee ID: "), input("Name: "), input("Department: "),
                float(input("Fixed stipend: ")), float(input("Attendance factor (0 to 1): "))
            )
            if not 0 <= emp.attendance_factor <= 1:
                raise ValueError("Attendance factor must be between 0 and 1.")
            employees.append(emp)
            print("Intern added.")
        elif choice == "4":
            print("\nID       Name               Department      Monthly Salary")
            print("-" * 68)
            for employee in employees:
                print(employee.display_info())
            print("-" * 68)
            print(f"Total monthly expenditure: Rs. {sum(e.calculate_salary() for e in employees):.2f}")
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Invalid input:", error)

print("Payroll program closed.")
