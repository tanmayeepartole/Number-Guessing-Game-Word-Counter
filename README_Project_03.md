# Project 03: Personal Expense Tracker with CSV

## Description
This is a beginner-friendly Python command-line application for recording and managing daily personal expenses. It stores expense records in a CSV file so the data remains available after the program is closed.

## Features
- Add a daily expense with date, category, description, and amount.
- Automatically use today's date when no date is entered.
- Save expense records in `expenses.csv`.
- View all saved expenses.
- Display category-wise expense totals.
- Calculate and display the grand total of expenses.
- Validate the amount entered by the user.
- Keep expense data persistent using CSV file handling.

## Technologies and Python Concepts
- Python 3
- `csv` module
- `pathlib` module
- `datetime` module
- Functions
- `while` loops
- Conditional statements (`if`, `elif`, `else`)
- User input and type conversion
- File handling
- Exception handling (`try` and `except`)

## Requirements
- Python 3.10 or newer
- No external libraries are required.

## How to Run
1. Install Python 3.10 or newer.
2. Download `project03_personal_expense_tracker.py`.
3. Open a terminal in the folder containing the Python file.
4. Run:

```bash
python project03_personal_expense_tracker.py
```

## How to Use
1. Run the program.
2. Choose an option from the menu:
   - `1` to add an expense.
   - `2` to view all expenses.
   - `3` to view the category-wise summary.
   - `4` to exit.
3. When adding an expense, enter the date (or leave it blank for today's date), category, description, and amount.
4. The program saves the expense in `expenses.csv`.
5. View saved records or the summary from the main menu.

## Data Storage
The program automatically creates an `expenses.csv` file in the same folder when it is first run. Expense records are stored with these columns:

- Date
- Category
- Description
- Amount

Keep `expenses.csv` in the project folder to retain your expense history. Do not delete it if you want to keep your saved records.

## Author
Python Internship – Project 03
