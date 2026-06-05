import csv

def add_expense():
    category = input("Enter Category: ")
    amount = input("Enter Amount: ")

    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([category, amount])

    print("Expense Added Successfully!")

def view_expenses():
    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)

            print("\nExpenses")
            print("-" * 25)

            total = 0

            for row in reader:
                print(f"Category: {row[0]} | Amount: {row[1]}")
                total += float(row[1])

            print("-" * 25)
            print("Total Expense:", total)

    except FileNotFoundError:
        print("No expenses found!")

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid Choice")