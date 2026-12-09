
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

        print("Description cannot be empty. Try again.")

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
            print("Invalid date. Use the YYYY-MM-DD format.")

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


def show_menu():
    print("\n========== DAILY EXPENSE CALCULATOR ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Summary")
    print("4. Exit")


def main():
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} expense(s) from CSV.")

    while True:
        show_menu()

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_summary(expenses)

        elif choice == "4":
            print("Thank you for using Daily Expense Calculator!")
            break

        else:
            print("Invalid option. Please choose 1-4.")


if __name__ == "__main__":
    main()
