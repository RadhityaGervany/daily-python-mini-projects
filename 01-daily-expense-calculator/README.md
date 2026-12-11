# 01 - Daily Expense Calculator

A beginner-friendly command-line application for recording daily expenses and viewing simple summaries.

## Features

- Add an expense with a description and amount.
- View all recorded expenses.
- Calculate total expenses.
- Calculate average expenses.
- Validate empty expense descriptions.
- Handle invalid numeric inputs.
- Reject zero and negative amounts.
- Retry input when validation fails.
- Assign categories to expenses.
- Calculate expenses by category.
- Record the date of each expense.
- Support manual expense date input.
- Automatically use the current date when no date is provided.
- Validate date format using YYYY-MM-DD.
- Save expenses to a CSV file.
- Load previously saved expenses when the program starts.
- Automatically update CSV data when a new expense is added.
- Preserve expense descriptions, amounts, categories, and dates.
- Filter expenses by a specific date.
- Filter expenses within a date range.
- Calculate total expenses for a selected period.
- Display the number of transactions in filter results.
- Generate monthly expense reports.
- Calculate total expenses for each month.
- Count monthly transactions.
- Identify the highest spending category.

## Available Categories

- Food & Beverage
- Transportation
- Shopping
- Entertainment
- Others

> Note: This first version stores data in memory. Records are cleared when the program exits. Persistent storage will be a future improvement.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Run

```bash
python main.py
```

On some Windows installations, use:

```bash
py main.py
```

## Example

```text
====================================
       DAILY EXPENSE CALCULATOR
====================================
1. Add expense
2. View expenses
3. Show summary
4. Exit
Choose an option: 1

Expense description: Lunch
Amount (Rp): 25000
Expense added successfully.
```

## Learning goals

Practice variables, lists, dictionaries, functions, loops, conditionals, input validation, and formatted output.

## Planned improvements

- Save expenses to a JSON file.
- Add expense dates and categories.
- Filter expenses by category.
- Export records to CSV.

## Data Storage

Expense data is stored locally in `expenses.csv`.
The application automatically loads saved data when started.
