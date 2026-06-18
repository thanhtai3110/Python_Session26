from abc import ABC, abstractmethod


# ====================== ABSTRACT CLASS ======================
class Employee(ABC):
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    def display_info(self):
        employee_type = self.__class__.__name__.replace("Employee", "")

        if employee_type == "FullTime":
            employee_type = "Full-time"
        elif employee_type == "PartTime":
            employee_type = "Part-time"

        print(
            f"Mã NV: {self.employee_id} | "
            f"Họ tên: {self.name} | "
            f"Loại: {employee_type}"
        )

    @abstractmethod
    def calculate_salary(self):
        pass


# ====================== FULL TIME ======================
class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus


# ====================== PART TIME ======================
class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.working_hours * self.hourly_rate


# ====================== INTERN ======================
class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def calculate_salary(self):
        return self.allowance


# ====================== FUNCTIONS ======================
def display_employees(employees):
    print("\n--- DANH SÁCH NHÂN VIÊN ---")

    for employee in employees:
        employee.display_info()


def display_salaries(employees):
    print("\n--- BẢNG LƯƠNG NHÂN VIÊN ---")

    for employee in employees:
        salary = employee.calculate_salary()

        print(
            f"{employee.employee_id} | "
            f"{employee.name} | "
            f"Lương: {salary:,.0f} VND"
        )


# ====================== MOCK DATA ======================
employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
]


# ====================== MENU ======================
while True:
    print("\n=== EMPLOYEE SALARY MANAGER ===")
    print("1. Xem danh sách nhân viên")
    print("2. Tính lương toàn bộ nhân viên")
    print("3. Thoát chương trình")
    print("================================")

    choice = input("Chọn chức năng (1-3): ")

    if choice == "1":
        display_employees(employees)

    elif choice == "2":
        display_salaries(employees)

    elif choice == "3":
        print("Cảm ơn bạn đã sử dụng Employee Salary Manager!")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng thử lại.")