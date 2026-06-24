import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    expenses = load_expenses()
    expenses.append({
        "date": date,
        "category": category,
        "amount": amount
    })

    save_expenses(expenses)
    print("Expense added successfully!")

def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("\nExpenses:")
    print("-" * 40)

    total = 0
    for expense in expenses:
        print(
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Amount: ₹{expense['amount']}"
        )
        total += expense["amount"]

    print("-" * 40)
    print(f"Total Expenses: ₹{total}")

def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("No expenses to delete.")
        return

    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense}")

    choice = int(input("Enter expense number to delete: "))

    if 1 <= choice <= len(expenses):
        removed = expenses.pop(choice - 1)
        save_expenses(expenses)
        print("Deleted:", removed)
    else:
        print("Invalid choice.")

def main():
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

