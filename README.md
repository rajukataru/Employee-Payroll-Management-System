# 💼 Employee Payroll Management System

## 📌 Project Overview

The Employee Payroll Management System is a Python-based application developed using Python and MySQL. It helps organizations manage employee information, calculate monthly salaries, maintain payroll records, update payment statuses, and generate employee payslips.

The application provides a menu-driven interface that allows users to perform different employee and payroll management operations efficiently.

## 🎯 Project Objectives

- Manage employee information efficiently.
- Store employee details in a MySQL database.
- Calculate and save monthly payroll.
- Maintain employee salary records.
- Track payment status.
- Generate employee payslips.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic and payroll calculations |
| MySQL | Employee and payroll data storage |
| MySQL Connector | Connecting Python with MySQL |

## ✨ Key Features

### 1. Employee Management
- Add new employee details.
- View all employees.
- Search employees.
- Update employee information.
- Delete employee records.

### 2. Payroll Management
- Calculate monthly employee salaries.
- Calculate gross salary and net salary.
- Save monthly payroll records.
- View payroll history.

### 3. Payment Management
- Update employee payment status.
- Maintain payment information.

### 4. Payslip Generation
- Generate employee payslips.
- Save generated payslips in the payslips folder.

## 📋 Application Menu

The application provides the following operations:

| Option | Function |
|---|---|
| 1 | Add Employee |
| 2 | View Employees |
| 3 | Search Employee |
| 4 | Update Employee |
| 5 | Delete Employee |
| 6 | Exit |
| 7 | Calculate and Save Monthly Payroll |
| 8 | View Payroll Records |
| 9 | Update Payment Status |
| 10 | Generate Payslip |

## 🗄️ Database Details

**Database Name:** `employee_payroll`

The application uses MySQL to store employee and payroll information.

### Employee Details
- Employee ID
- Employee Name
- Department
- Designation
- Joining Date
- Salary
- Email

### Payroll Details
- Payroll ID
- Employee ID
- Salary Month
- Allowances
- Deductions
- Gross Salary
- Net Salary

## 🧮 Salary Calculation

The application handles salary calculations using the following concepts:

**Gross Salary:**

Gross Salary = Basic Salary + Allowances

**Net Salary:**

Net Salary = Gross Salary - Deductions

## 📂 Project Structure

```text
EmployeePayrollSystem/
│
├── main.py
│   └── Main application and payroll operations
│
├── db.py
│   └── MySQL database connection
│
├── payslips/
│   └── Generated employee payslips
│
├── venv/
│   └── Python virtual environment
│
├── .gitignore
│
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/rajukataru/Employee-Payroll-Management-System.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Employee-Payroll-Management-System
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Required Package

```bash
pip install mysql-connector-python
```

### Step 6: Configure MySQL

- Start your MySQL server.
- Create the `employee_payroll` database.
- Configure the MySQL connection details in `db.py`.
- Ensure the required employee and payroll tables are created.

**Important:** Update the database username and password according to your MySQL configuration. Never upload database passwords to GitHub.

### Step 7: Run the Application

```bash
python main.py
```

## 🔄 Project Workflow

1. Start the Python application.
2. Connect to the MySQL database.
3. Select an operation from the menu.
4. Add, view, search, update, or delete employee details.
5. Calculate monthly payroll.
6. Save payroll records in MySQL.
7. Update payment status.
8. Generate employee payslips.

## 💡 Advantages

- Easy employee information management.
- Accurate and organized payroll calculations.
- Centralized database storage.
- Easy access to payroll history.
- Simplified payslip generation.
- Reduces manual payroll management work.

## 🚀 Future Enhancements

- Develop a graphical user interface.
- Add employee login and authentication.
- Integrate email notifications for payslips.
- Generate monthly payroll summary reports.
- Add automated salary payment integration.

## 👨‍💻 Author

**Katturu Venkata Thirumal Raju**

GitHub: [rajukataru](https://github.com/rajukataru)

## 📌 Project Information

- **Project Name:** Employee Payroll Management System
- **Project Type:** Mini Project
- **Programming Language:** Python
- **Database:** MySQL

---

⭐ Thank you for visiting my repository!
