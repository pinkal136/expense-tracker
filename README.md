Expense Tracker
Project Description

Expense Tracker is a simple Python application that allows users to record daily expenses, calculate spending totals by category, and save expense records into a CSV file.

The project uses Python dictionaries to store expense information and the CSV module to manage data.

Features
Add new expenses.
Record expense date, category, and amount.
Validate dates using YYYY-MM-DD format.
Validate amounts to ensure they are positive numbers.
Store expenses as dictionaries.
View all recorded expenses.
Calculate total spending by category.
Save expenses into a CSV file.
Load previously saved expenses when calculating totals.
Technologies Used
Python 3
CSV module
Datetime module
OS module
Project Structure
text
expense-tracker/
│
├── expense_tracker.py
├── expenses.csv
└── README.md

Installation

No external libraries are required.

Install Python 3 if it is not already installed.

Check Python installation:

bash
python --version

How to Run
Download or clone the repository.
bash
git clone YOUR_GITHUB_REPOSITORY_URL

Open the project folder.
bash
cd expense-tracker

Run the program.
bash
python expense_tracker.py

How to Use

Choose an option from the menu:

Option 1: Add an expense.
Option 2: View all expenses.
Option 3: Calculate category totals.
Option 4: Save expenses.
Option 5: Exit the application.
Sample CSV Output
Date	Category	Amount
2026-12-10	Food	250.00
2026-12-10	Transport	100.00
2026-12-10	Food	150.00
2026-12-10	Shopping	500.00
Sample Category Totals
text
Food: 400.00
Transport: 100.00
Shopping: 500.00

Validation
Invalid dates are rejected.
Invalid amounts are rejected.
Negative amounts are rejected.
Empty categories are rejected.
Decisions Made
Dates are stored in YYYY-MM-DD format.
Expense amounts must be greater than zero.
Expenses are stored as dictionaries.
CSV files are used for permanent storage.
Existing CSV records are included when calculating category totals.
New expenses are saved by appending rows to the CSV file.
Author

Pinkal Sutariya