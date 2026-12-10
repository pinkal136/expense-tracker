
import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"

expenses = []


# Validate date
def validate_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# Validate amount
def validate_amount(amount):
    try:
        return float(amount) > 0
    except ValueError:
        return False


# Add expense
def add_expense():
    print("\n--- Add Expense ---")

    date = input("Enter date (YYYY-MM-DD): ")

    if not validate_date(date):
        print("Invalid date! Please use YYYY-MM-DD.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    amount = input("Enter amount: ")

    if not validate_amount(amount):
        print("Invalid amount! Enter a positive number.")
        return

    expense = {
        "date": date,
        "category": category,
        "amount": round(float(amount), 2)
    }

    expenses.append(expense)

    print("Expense added successfully!")


# Calculate category totals
def category_totals():
    totals = {}

    # Read previously saved expenses
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                category = row["category"]
                amount = float(row["amount"])

                totals[category] = totals.get(category, 0) + amount

    # Include newly added expenses
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    print("\n--- Spending by Category ---")

    if not totals:
        print("No expenses recorded.")
        return

    for category, total in totals.items():
        print(f"{category}: {total:.2f}")


# Save expenses to CSV
def save_expenses():
    if not expenses:
        print("No new expenses to save.")
        return

    file_exists = os.path.exists(CSV_FILE)

    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "amount"]
        )

        if not file_exists or os.path.getsize(CSV_FILE) == 0:
            writer.writeheader()

        writer.writerows(expenses)

    expenses.clear()

    print("Expenses saved successfully to expenses.csv!")


# Display all saved expenses
def view_expenses():
    print("\n--- All Expenses ---")

    found = False

    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                print(row)
                found = True

    for expense in expenses:
        print(expense)
        found = True

    if not found:
        print("No expenses found.")


# Main menu
def main():
    while True:
        print("\n==============================")
        print("       EXPENSE TRACKER")
        print("==============================")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Category Spending Totals")
        print("4. Save Expenses")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            category_totals()

        elif choice == "4":
            save_expenses()

        elif choice == "5":
            if expenses:
                save = input(
                    "You have unsaved expenses. Save them? (y/n): "
                ).lower()

                if save == "y":
                    save_expenses()

            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
