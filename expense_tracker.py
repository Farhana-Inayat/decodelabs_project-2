import os

FILE_NAME = "expenses.txt"

# Load expenses from file
def load_expenses():
    expenses = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) == 2:
                    expenses.append((data[0], float(data[1])))
    return expenses

# Save expenses to file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        for name, amount in expenses:
            file.write(f"{name},{amount}\n")

# Add expense
def add_expense(expenses):
    name = input("Enter Expense Name: ")
    amount = float(input("Enter Amount: "))
    expenses.append((name, amount))
    save_expenses(expenses)
    print("Expense Added Successfully!")

# View expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
    else:
        print("\n----- Expense List -----")
        total = 0
        for i, (name, amount) in enumerate(expenses, start=1):
            print(f"{i}. {name} - Rs {amount}")
            total += amount
        print("------------------------")
        print(f"Total Expense: Rs {total}")

# Delete expense
def delete_expense(expenses):
    view_expenses(expenses)
    if expenses:
        try:
            num = int(input("Enter expense number to delete: "))
            if 1 <= num <= len(expenses):
                removed = expenses.pop(num - 1)
                save_expenses(expenses)
                print(f"{removed[0]} deleted successfully!")
            else:
                print("Invalid number.")
        except:
            print("Please enter a valid number.")

# Main Program
expenses = load_expenses()

while True:
    print("\n====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        delete_expense(expenses)
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice. Try again.")