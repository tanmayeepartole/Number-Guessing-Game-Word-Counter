# Project 03: Personal Expense Tracker with CSV
import csv
from pathlib import Path
from datetime import date

FILE_NAME = Path("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]

def create_file_if_needed():
    if not FILE_NAME.exists():
        with FILE_NAME.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()

def add_expense():
    expense_date = input(f"Date (YYYY-MM-DD, blank for {date.today()}): ").strip()
    if not expense_date:
        expense_date = str(date.today())

    category = input("Category (Food/Travel/Shopping/Bills/Other): ").strip().title()
    description = input("Description: ").strip()

    while True:
        try:
            amount = float(input("Amount in INR: ₹"))
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            break
        except ValueError:
            print("Enter a valid amount.")

    with FILE_NAME.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow({
            "date": expense_date,
            "category": category,
            "description": description,
            "amount": f"{amount:.2f}"
        })
    print("Expense saved successfully.")

def view_expenses():
    with FILE_NAME.open("r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        print("No expenses recorded yet.")
        return

    print("\nDate         Category       Description              Amount")
    print("-" * 65)
    for row in rows:
        print(f"{row['date']:<12} {row['category']:<14} "
              f"{row['description'][:22]:<23} ₹{float(row['amount']):>9.2f}")

def show_summary():
    totals = {}
    grand_total = 0.0

    with FILE_NAME.open("r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            amount = float(row["amount"])
            totals[row["category"]] = totals.get(row["category"], 0) + amount
            grand_total += amount

    print("\n--- Expense Summary ---")
    for category, amount in sorted(totals.items()):
        print(f"{category}: ₹{amount:.2f}")
    print(f"Total expenses: ₹{grand_total:.2f}")

def main():
    create_file_if_needed()
    while True:
        print("\n--- Personal Expense Tracker ---")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Category-wise summary")
        print("4. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("Your expenses are saved in expenses.csv.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
