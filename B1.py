from abc import ABC, abstractmethod


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, full_name):
        self.emp_code = emp_code
        self.full_name = full_name.strip().upper()
        self.__working_hours = 0

    @property
    def working_hours(self):
        return self.__working_hours

    def add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        return emp_code.startswith("RKE") and len(emp_code) == 10

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.teaching_slots = 0
        self.kpi = 0

    def conduct_class(self):
        self.teaching_slots += 1
        self.add_working_hours(2)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.kpi = progress

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
        )


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += progress

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.revenue_generated * 0.05
        )


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += progress

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
            + self.revenue_generated * 0.05
        )


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(
            f"[VCB] Đã chuyển {amount:,.0f} VND tới {employee.emp_code}"
        )


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(
            f"[TCB] Đã chuyển {amount:,.0f} VND tới {employee.emp_code}"
        )


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print(
            "Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật"
        )


employees = []
current_employee = None

while True:
    print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
    print("1. Tuyển dụng nhân sự mới")
    print("2. Xem thông tin & MRO")
    print("3. Ghi nhận công nhật & KPI")
    print("4. Tính lương")
    print("5. Overloading")
    print("6. Giải ngân lương")
    print("7. Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        print("\n1. Lecturer")
        print("2. Admission Staff")
        print("3. Hybrid Manager")

        employee_type = input("Chọn loại nhân sự: ")

        emp_code = input("Nhập mã nhân sự: ")

        if not BaseEmployee.validate_employee_code(emp_code):
            print(
                "Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE."
            )
            continue

        full_name = input("Nhập họ tên: ")

        if employee_type == "1":
            current_employee = Lecturer(emp_code, full_name)

        elif employee_type == "2":
            current_employee = AdmissionStaff(emp_code, full_name)

        elif employee_type == "3":
            current_employee = HybridManager(emp_code, full_name)

        else:
            print("Lựa chọn không hợp lệ")
            continue

        employees.append(current_employee)
        print("Tuyển dụng thành công!")

    elif choice == "2":
        if current_employee is None:
            print("Chưa có nhân sự nào.")
            continue

        print("\n----- THÔNG TIN NHÂN SỰ -----")
        print("Loại:", type(current_employee).__name__)
        print("Tên:", current_employee.full_name)
        print("Mã:", current_employee.emp_code)
        print("Giờ làm:", current_employee.working_hours)

        if isinstance(current_employee, Lecturer):
            print("Ca dạy:", current_employee.teaching_slots)

        if isinstance(current_employee,
                      (AdmissionStaff, HybridManager)):
            print(
                "Doanh số:",
                f"{current_employee.revenue_generated:,.0f}"
            )

        print("\nMRO:")
        for cls in type(current_employee).__mro__:
            print(cls.__name__)

    elif choice == "3":
        if current_employee is None:
            print("Chưa có nhân sự.")
            continue

        print("1. Ghi nhận đứng lớp")
        print("2. Cập nhật KPI")

        action = input("Chọn: ")

        try:
            if action == "1":
                if isinstance(
                    current_employee,
                    (Lecturer, HybridManager)
                ):
                    current_employee.conduct_class()
                    print("Đã cộng thêm 1 ca dạy và 2 giờ làm.")
                else:
                    print("Chức năng chỉ dành cho giảng viên.")

            elif action == "2":
                value = float(input("Nhập giá trị KPI: "))
                current_employee.update_kpi(value)
                print("Cập nhật thành công.")

        except Exception as e:
            print(e)

    elif choice == "4":
        if current_employee is None:
            print("Chưa có nhân sự.")
            continue

        salary = current_employee.calculate_salary()

        print("\nTổng lương:",
              f"{salary:,.0f} VND")

    elif choice == "5":
        if len(employees) < 2:
            print("Cần ít nhất 2 nhân sự.")
            continue

        other = employees[0]

        if other == current_employee:
            other = employees[1]

        print(
            "So sánh:",
            current_employee < other
        )

        print(
            "Tổng giờ làm:",
            current_employee + other
        )

    elif choice == "6":
        if current_employee is None:
            print("Chưa có nhân sự.")
            continue

        amount = current_employee.calculate_salary()

        print("1. Vietcombank")
        print("2. Techcombank")

        bank_choice = input("Chọn ngân hàng: ")

        if bank_choice == "1":
            bank = VietcombankCorporateService()
        else:
            bank = TechcombankCorporateService()

        execute_payroll(
            bank,
            current_employee,
            amount
        )

    elif choice == "7":
        print("Cảm ơn đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ.")
