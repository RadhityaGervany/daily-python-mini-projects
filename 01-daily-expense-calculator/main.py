"""Daily Expense Calculator - a beginner-friendly CLI project."""



def add_expense(expenses):
    """Add an expense with input validation."""

    # Validate expense description
    while True:
        description = input("Expense description: ").strip()

        if description:
            break

        print("Error: Description cannot be empty. Try again.")

    # Validate expense amount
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

    # Save valid expense
    expenses.append({
        "description": description,
        "amount": amount
    })

    print("Expense added successfully!")



def view_expenses(expenses):
    """Display all recorded expenses."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- Expense List ---")
    for number, expense in enumerate(expenses, start=1):
        amount = expense["amount"]
        print(f"{number}. {expense['description']} - Rp{amount:,.0f}")


def show_summary(expenses):
    """Display total and average expense amounts."""
    if not expenses:
        print("No data available for a summary.")
        return

    total = sum(expense["amount"] for expense in expenses)
    average = total / len(expenses)

    print("\n--- Expense Summary ---")
    print(f"Number of expenses : {len(expenses)}")
    print(f"Total expenses     : Rp{total:,.0f}")
    print(f"Average expense    : Rp{average:,.0f}")


def show_menu():
    """Display the main menu."""
    print("\n" + "=" * 36)
    print("       DAILY EXPENSE CALCULATOR")
    print("=" * 36)
    print("1. Add expense")
    print("2. View expenses")
    print("3. Show summary")
    print("4. Exit")


def main():
    """Run the application."""
    expenses = []

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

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
            print("Invalid option. Choose a number from 1 to 4.")


if __name__ == "__main__":
    main()
