
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from db import get_connection


PAYSLIP_DIR = Path("payslips")
PAYSLIP_DIR.mkdir(exist_ok=True)


def add_employee():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        name = input("Employee name: ").strip()
        department = input("Department: ").strip()
        designation = input("Designation: ").strip()
        joining_date = input("Joining date (YYYY-MM-DD): ").strip()
        basic_salary = Decimal(input("Basic salary: "))
        email = input("Email: ").strip()

        if not name or not department or not designation:
            print("Name, department and designation are required.")
            return

        if basic_salary < 0:
            print("Salary cannot be negative.")
            return

        datetime.strptime(joining_date, "%Y-%m-%d")

        cursor.execute(
            """
            INSERT INTO employees
            (employee_name, department, designation,
             joining_date, basic_salary, email)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (name, department, designation,
             joining_date, basic_salary, email)
        )

        connection.commit()
        print("Employee added. ID:", cursor.lastrowid)

    except (ValueError, ArithmeticError):
        print("Enter a valid date and salary.")
    except Exception as error:
        connection.rollback()
        print("Error:", error)
    finally:
        cursor.close()
        connection.close()


def view_employees():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT * FROM employees")
        rows = cursor.fetchall()

        if not rows:
            print("No employees found.")
            return

        for row in rows:
            print(row)

    except Exception as error:
        print("Error:", error)
    finally:
        cursor.close()
        connection.close()


def search_employee():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        emp_id = int(input("Employee ID: "))
        cursor.execute(
            "SELECT * FROM employees WHERE employee_id = %s",
            (emp_id,)
        )
        employee = cursor.fetchone()

        if employee:
            for key, value in employee.items():
                print(f"{key}: {value}")
        else:
            print("Employee not found.")

    except ValueError:
        print("Enter a valid employee ID.")
    except Exception as error:
        print("Error:", error)
    finally:
        cursor.close()
        connection.close()


def update_employee():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        emp_id = int(input("Employee ID to update: "))

        cursor.execute(
            "SELECT * FROM employees WHERE employee_id = %s",
            (emp_id,)
        )
        employee = cursor.fetchone()

        if not employee:
            print("Employee not found.")
            return

        print("Press Enter to keep an existing value.")

        name = input(
            f"Name [{employee['employee_name']}]: "
        ).strip() or employee["employee_name"]

        department = input(
            f"Department [{employee['department']}]: "
        ).strip() or employee["department"]

        designation = input(
            f"Designation [{employee['designation']}]: "
        ).strip() or employee["designation"]

        salary_text = input(
            f"Basic salary [{employee['basic_salary']}]: "
        ).strip()

        basic_salary = (
            Decimal(salary_text)
            if salary_text
            else Decimal(str(employee["basic_salary"]))
        )

        if basic_salary < 0:
            print("Salary cannot be negative.")
            return

        cursor.execute(
            """
            UPDATE employees
            SET employee_name = %s,
                department = %s,
                designation = %s,
                basic_salary = %s
            WHERE employee_id = %s
            """,
            (name, department, designation, basic_salary, emp_id)
        )

        connection.commit()
        print("Employee updated successfully.")

    except (ValueError, ArithmeticError):
        print("Enter a valid employee ID and salary.")
    except Exception as error:
        connection.rollback()
        print("Error:", error)
    finally:
        cursor.close()
        connection.close()


def delete_employee():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        emp_id = int(input("Employee ID to delete: "))

        cursor.execute(
            "SELECT employee_name FROM employees WHERE employee_id = %s",
            (emp_id,)
        )
        employee = cursor.fetchone()

        if not employee:
            print("Employee not found.")
            return

        print("Employee:", employee[0])
        confirm = input("Type YES to confirm deletion: ")

        if confirm == "YES":
            cursor.execute(
                "DELETE FROM employees WHERE employee_id = %s",
                (emp_id,)
            )
            connection.commit()
            print("Employee deleted.")
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Enter a valid employee ID.")
    except Exception as error:
        connection.rollback()
        print("Error:", error)
        print("The employee may have related payroll records.")
    finally:
        cursor.close()
        connection.close()


def calculate_salary():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        emp_id = int(input("Employee ID: "))
        salary_month = input("Payroll month (YYYY-MM): ").strip()
        datetime.strptime(salary_month, "%Y-%m")

        cursor.execute(
            """
            SELECT employee_name, basic_salary
            FROM employees
            WHERE employee_id = %s
            """,
            (emp_id,)
        )
        employee = cursor.fetchone()

        if not employee:
            print("Employee not found.")
            return

        basic = Decimal(str(employee["basic_salary"]))
        hra = basic * Decimal("0.20")
        da = basic * Decimal("0.10")
        pf = basic * Decimal("0.12")

        gross = basic + hra + da
        deductions = pf
        net = gross - deductions

        # Use the existing payroll table column names.
        cursor.execute(
            """
            INSERT INTO payroll
            (employee_id, salary_month, allowances,
             deductions, gross_salary, net_salary)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (emp_id, salary_month, hra + da,
             deductions, gross, net)
        )

        connection.commit()

        print("\n--- Payroll Saved ---")
        print("Employee:", employee["employee_name"])
        print("Month:", salary_month)
        print(f"Basic salary: Rs. {basic:.2f}")
        print(f"HRA: Rs. {hra:.2f}")
        print(f"DA: Rs. {da:.2f}")
        print(f"Gross salary: Rs. {gross:.2f}")
        print(f"Deductions: Rs. {deductions:.2f}")
        print(f"Net salary: Rs. {net:.2f}")

    except ValueError:
        print("Enter a valid employee ID or month (YYYY-MM).")
    except Exception as error:
        connection.rollback()
        print("Error:", error)
    finally:
        cursor.close()
        connection.close()


def view_payroll():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT p.payroll_id, e.employee_name,
                   p.salary_month, p.allowances,
                   p.deductions, p.gross_salary, p.net_salary
            FROM payroll p
            JOIN employees e
                ON p.employee_id = e.employee_id
            ORDER BY p.salary_month DESC, p.payroll_id DESC
            """
        )
        records = cursor.fetchall()

        if not records:
            print("No payroll records found.")
            return

        for record in records:
            print(
                f"\nPayroll ID: {record[0]}\n"
                f"Employee: {record[1]}\n"
                f"Month: {record[2]}\n"
                f"Allowances: Rs. {record[3]}\n"
                f"Deductions: Rs. {record[4]}\n"
                f"Gross salary: Rs. {record[5]}\n"
                f"Net salary: Rs. {record[6]}"
            )

    except Exception as error:
        print("Error:", error)
    finally:
        cursor.close()
        connection.close()


def update_payment_status():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        payroll_id = int(input("Payroll ID: "))

        cursor.execute(
            "SHOW COLUMNS FROM payroll LIKE 'payment_status'"
        )
        if cursor.fetchone() is None:
            print(
                "Your existing payroll table has no payment_status "
                "column. Add it before using this feature."
            )
            return

        cursor.execute(
            "SHOW COLUMNS FROM payroll LIKE 'payment_date'"
        )
        has_payment_date = cursor.fetchone() is not None

        if has_payment_date:
            cursor.execute(
                """
                UPDATE payroll
                SET payment_status = 'Paid',
                    payment_date = CURRENT_DATE
                WHERE payroll_id = %s
                """,
                (payroll_id,)
            )
        else:
            cursor.execute(
                """
                UPDATE payroll
                SET payment_status = 'Paid'
                WHERE payroll_id = %s
                """,
                (payroll_id,)
            )

        connection.commit()

        if cursor.rowcount:
            print("Payment marked as Paid.")
        else:
            print("Payroll record not found or already marked Paid.")

    except ValueError:
        print("Enter a valid payroll ID.")
    except Exception as error:
        connection.rollback()
        print("Error:", error)
    finally:
        cursor.close()
        connection.close()


def generate_payslip():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        payroll_id = int(input("Payroll ID: "))

        cursor.execute(
            """
            SELECT e.employee_name, e.department, e.designation,
                   p.salary_month, e.basic_salary, p.allowances,
                   p.deductions, p.gross_salary, p.net_salary
            FROM payroll p
            JOIN employees e ON p.employee_id = e.employee_id
            WHERE p.payroll_id = %s
            """,
            (payroll_id,)
        )
        row = cursor.fetchone()

        if not row:
            print("Payroll record not found.")
            return

        name, department, designation, month, basic, allowances, deductions, gross, net = row

        content = (
            "EMPLOYEE PAYSLIP\n"
            "========================\n"
            f"Employee: {name}\n"
            f"Department: {department}\n"
            f"Designation: {designation}\n"
            f"Month: {month}\n"
            f"Basic salary: Rs. {basic}\n"
            f"Allowances: Rs. {allowances}\n"
            f"Deductions: Rs. {deductions}\n"
            f"Gross salary: Rs. {gross}\n"
            f"Net salary: Rs. {net}\n"
        )

        filename = PAYSLIP_DIR / f"payslip_{payroll_id}.txt"
        filename.write_text(content, encoding="utf-8")

        print(content)
        print("Payslip saved to:", filename)

    except ValueError:
        print("Enter a valid payroll ID.")
    except Exception as error:
        print("Error:", error)
    finally:
        cursor.close()
        connection.close()


def main():
    actions = {
        "1": add_employee,
        "2": view_employees,
        "3": search_employee,
        "4": update_employee,
        "5": delete_employee,
        "7": calculate_salary,
        "8": view_payroll,
        "9": update_payment_status,
        "10": generate_payslip,
    }

    while True:
        print("\n=== Employee Payroll Management System ===")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")
        print("7. Calculate and Save Monthly Payroll")
        print("8. View Payroll Records")
        print("9. Update Payment Status")
        print("10. Generate Payslip")

        choice = input("Enter your choice: ").strip()

        if choice == "6":
            print("Program closed.")
            break

        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
