
"""Daily Expense Calculator - Day 3."""

CATEGORIES = [
    "Food & Beverage",
    "Transportation",
    "Shopping",
    "Entertainment",
    "Others"
]


def add_expense(expenses):
    """Add an expense with input validation."""

    print("\n--- Add New Expense ---")

    # Validate description
    while True:
        description = input("Expense description: ").strip()

        if description:
            break

        print("Error: Description cannot be empty.")

    # Validate amount
    while True:
        amount_text = input("Amount (Rp): ").strip()

        try:
            amount = float(amount_text)

            if amount <= 0:
                print("Error: Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Error: Please enter a valid number.")

    # Display available categories
    print("\nSelect Expense Category:")

    for index, category in enumerate(CATEGORIES, start=1):
        print(f"{index}. {category}")

    # Validate category
    while True:
        choice = input("Choose category (1-5): ").strip()

        if choice in ["1", "2", "3", "4", "5"]:
            category = CATEGORIES[int(choice) - 1]
            break

        print("Error: Please select a valid category.")

    # Save expense
    expenses.append({
        "description": description,
        "amount": amount,
        "category": category
    })

    print("\nExpense added successfully!")
    print(f"Category: {category}")


def view_expenses(expenses):
    """Display all recorded expenses."""

    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n========== EXPENSE LIST ==========")

    for number, expense in enumerate(expenses, start=1):
        print(
            f"{number}. {expense['description']} | "
            f"{expense['category']} | "
            f"Rp{expense['amount']:,.0f}"
        )


def show_summary(expenses):
    """Display total expenses by category."""

    if not expenses:
        print("\nNo data available for summary.")
        return

    print("\n========== CATEGORY SUMMARY ==========")

    total = 0

    for category in CATEGORIES:
        category_total = sum(
            expense["amount"]
            for expense in expenses
            if expense["category"] == category
        )

        total += category_total

        print(f"{category:<20}: Rp{category_total:,.0f}")

    print("-" * 40)
    print(f"{'Total Expenses':<20}: Rp{total:,.0f}")


def show_menu():
    """Display the main menu."""

    print("\n" + "=" * 40)
    print("       DAILY EXPENSE CALCULATOR")
    print("=" * 40)
    print("1. Add expense")
    print("2. View expenses")
    print("3. Show category summary")
    print("4. Exit")


def main():
    """Run the application."""

    expenses = []

    while True:
        show_menu()

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_summary(expenses)

        elif choice == "4":
            print("\nThank you for using Daily Expense Calculator!")
            break

        else:
            print("\nInvalid option. Choose a number from 1 to 4.")


if __name__ == "__main__":
    main()
