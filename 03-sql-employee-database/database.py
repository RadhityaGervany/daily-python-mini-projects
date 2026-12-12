import sqlite3
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "employees.csv"
DB_FILE = BASE_DIR / "employees.db"


def create_database():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            salary REAL NOT NULL,
            city TEXT NOT NULL
        )
    """)

    cursor.execute("DELETE FROM employees")

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            cursor.execute("""
                INSERT INTO employees
                (employee_id, name, department, salary, city)
                VALUES (?, ?, ?, ?, ?)
            """, (
                int(row["employee_id"]),
                row["name"],
                row["department"],
                float(row["salary"]),
                row["city"]
            ))

    connection.commit()
    print("Database successfully created!")
    connection.close()


def show_all_employees():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()

    print("\n=== EMPLOYEE LIST ===")

    for employee in employees:
        print(employee)

    connection.close()


def show_department_summary():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT department,
               COUNT(*) AS total_employees,
               AVG(salary) AS average_salary
        FROM employees
        GROUP BY department
        ORDER BY average_salary DESC
    """)

    print("\n=== DEPARTMENT SUMMARY ===")

    for row in cursor.fetchall():
        department, total, average = row
        print(
            f"{department}: {total} employees, "
            f"Average salary: Rp{average:,.0f}"
        )

    connection.close()


def show_highest_paid_employee():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name, department, salary
        FROM employees
        ORDER BY salary DESC
        LIMIT 1
    """)

    employee = cursor.fetchone()

    print("\n=== HIGHEST PAID EMPLOYEE ===")
    print(f"Name: {employee[0]}")
    print(f"Department: {employee[1]}")
    print(f"Salary: Rp{employee[2]:,.0f}")

    connection.close()


def filter_by_city():
    city = input("\nEnter city name: ").strip()

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name, department, salary
        FROM employees
        WHERE LOWER(city) = LOWER(?)
    """, (city,))

    employees = cursor.fetchall()

    print(f"\n=== EMPLOYEES IN {city.upper()} ===")

    if employees:
        for employee in employees:
            print(employee)
    else:
        print("No employees found.")

    connection.close()


def main():
    create_database()

    while True:
        print("\n===== EMPLOYEE DATABASE ANALYSIS =====")
        print("1. Show All Employees")
        print("2. Department Summary")
        print("3. Highest Paid Employee")
        print("4. Filter Employees by City")
        print("5. Exit")

        choice = input("Choose menu: ").strip()

        if choice == "1":
            show_all_employees()
        elif choice == "2":
            show_department_summary()
        elif choice == "3":
            show_highest_paid_employee()
        elif choice == "4":
            filter_by_city()
        elif choice == "5":
            print("Program finished.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
