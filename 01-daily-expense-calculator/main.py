
import csv
from pathlib import Path
from datetime import date, datetime

CATEGORIES = [
    "Food & Beverage",
    "Transportation",
    "Shopping",
    "Entertainment",
    "Others"
]

CSV_FILE = Path(__file__).parent / "expenses.csv"


def load_expenses():
    expenses = []

    if not CSV_FILE.exists():
        return expenses

    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            expenses.append({
                "description": row["description"],
                "amount": float(row["amount"]),
                "category": row["category"],
                "date": row["date"]
            })

    return expenses


def save_expenses(expenses):
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as file:
        fieldnames = ["description", "amount", "category", "date"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses):
    print("\n========== ADD EXPENSE ==========")

    while True:
        description = input("Expense description: ").strip()

        if description:
            break

        print("Description cannot be empty.")

    while True:
        try:
            amount = float(input("Expense amount (Rp): "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Invalid amount. Please enter a number.")

    print("\nAvailable Categories:")

    for index, category in enumerate(CATEGORIES, start=1):
        print(f"{index}. {category}")

    while True:
        try:
            choice = int(input("Choose category (1-5): "))

            if 1 <= choice <= len(CATEGORIES):
                category = CATEGORIES[choice - 1]
                break

            print("Please choose a number between 1 and 5.")

        except ValueError:
            print("Invalid input. Please enter a number.")

    today = date.today().isoformat()

    while True:
        expense_date = input(
            f"Expense date (YYYY-MM-DD, press Enter for {today}): "
        ).strip()

        if not expense_date:
            expense_date = today
            break

        try:
            datetime.strptime(expense_date, "%Y-%m-%d")
            break

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")

    expenses.append({
        "description": description,
        "amount": amount,
        "category": category,
        "date": expense_date
    })

    save_expenses(expenses)
    print("\nExpense added and saved successfully!")


def view_expenses(expenses):
    print("\n========== EXPENSE LIST ==========")

    if not expenses:
        print("No expenses recorded yet.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(f"\n{index}. {expense['description']}")
        print(f"   Date     : {expense['date']}")
        print(f"   Category : {expense['category']}")
        print(f"   Amount   : Rp{expense['amount']:,.0f}")


def show_summary(expenses):
    print("\n========== EXPENSE SUMMARY ==========")

    if not expenses:
        print("No expenses recorded yet.")
        return

    total = 0

    for category in CATEGORIES:
        category_total = sum(
            expense["amount"]
            for expense in expenses
            if expense["category"] == category
        )

        print(f"{category}: Rp{category_total:,.0f}")
        total += category_total

    print("-------------------------------------")
    print(f"Total Expenses: Rp{total:,.0f}")


def show_monthly_report(expenses):
    print("\n========== MONTHLY EXPENSE REPORT ==========")

    if not expenses:
        print("No expenses recorded yet.")
        return

    monthly_data = {}

    for expense in expenses:
        expense_date = datetime.strptime(
            expense["date"], "%Y-%m-%d"
        )

        month = expense_date.strftime("%Y-%m")

        if month not in monthly_data:
            monthly_data[month] = {
                "total": 0,
                "transactions": 0,
                "categories": {}
            }

        monthly_data[month]["total"] += expense["amount"]
        monthly_data[month]["transactions"] += 1

        category = expense["category"]

        monthly_data[month]["categories"][category] = (
            monthly_data[month]["categories"].get(category, 0)
            + expense["amount"]
        )

    for month in sorted(monthly_data):
        data = monthly_data[month]

        highest_category = max(
            data["categories"],
            key=data["categories"].get
        )

        print(f"\nMonth: {month}")
        print(f"Total Expenses: Rp{data['total']:,.0f}")
        print(f"Transactions: {data['transactions']}")
        print(f"Highest Category: {highest_category}")

    print("\n============================================")



def filter_expenses_by_date(expenses):
    print("\n========== FILTER BY DATE ==========")

    while True:
        selected_date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(selected_date, "%Y-%m-%d")
            break

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")

    filtered = [
        expense for expense in expenses
        if expense["date"] == selected_date
    ]

    display_filtered_expenses(filtered)


def filter_expenses_by_range(expenses):
    print("\n========== FILTER BY DATE RANGE ==========")

    while True:
        start_date = input("Start date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(start_date, "%Y-%m-%d")
            break

        except ValueError:
            print("Invalid start date.")

    while True:
        end_date = input("End date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(end_date, "%Y-%m-%d")

            if end_date < start_date:
                print("End date cannot be earlier than start date.")
                continue

            break

        except ValueError:
            print("Invalid end date.")

    filtered = [
        expense for expense in expenses
        if start_date <= expense["date"] <= end_date
    ]

    display_filtered_expenses(filtered)


def display_filtered_expenses(expenses):
    print("\n========== FILTER RESULTS ==========")

    if not expenses:
        print("No expenses found for the selected period.")
        return

    total = 0

    for index, expense in enumerate(expenses, start=1):
        print(f"\n{index}. {expense['description']}")
        print(f"   Date     : {expense['date']}")
        print(f"   Category : {expense['category']}")
        print(f"   Amount   : Rp{expense['amount']:,.0f}")

        total += expense["amount"]

    print("-------------------------------------")
    print(f"Total Expenses: Rp{total:,.0f}")
    print(f"Number of Transactions: {len(expenses)}")


def filter_menu(expenses):
    while True:
        print("\n========== EXPENSE FILTER ==========")
        print("1. Filter by Specific Date")
        print("2. Filter by Date Range")
        print("3. Back to Main Menu")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            filter_expenses_by_date(expenses)

        elif choice == "2":
            filter_expenses_by_range(expenses)

        elif choice == "3":
            break

        else:
            print("Invalid option. Please choose 1-3.")



def show_menu():
    print("\n========== DAILY EXPENSE CALCULATOR ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Summary")
    print("4. Filter Expenses by Date")
    print("5. Monthly Expense Report")
    print("6. Exit")




def main():
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} expense(s) from CSV.")

    while True:
        show_menu()

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_summary(expenses)

        elif choice == "4":
            filter_menu(expenses)

        elif choice == "5":
            show_monthly_report(expenses)

        elif choice == "6":
            print("Thank you for using Daily Expense Calculator!")
            break

        else:
            print("Invalid option. Please choose 1-6.")


if __name__ == "__main__":
    main()

