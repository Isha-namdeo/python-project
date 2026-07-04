import datetime
FILE_NAME = "expenses.txt"

# Add expense
def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category (Food, Travel, etc.): ")
    date = datetime.date.today()

    with open(FILE_NAME, "a") as file:
        file.write(f"{date},{amount},{category}\n")

    print("✅ Expense added successfully!\n")

# View all expenses
def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            print("\n📋 All Expenses:")
            for line in file:
                date, amount, category = line.strip().split(",")
                print(f"{date} | ₹{amount} | {category}")
    except FileNotFoundError:
        print("No expenses found!\n")

# Calculate total
def total_expense():
    total = 0
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                _, amount, _ = line.strip().split(",")
                total += float(amount)
        print(f"\n💰 Total Expense: ₹{total}\n")
    except FileNotFoundError:
        print("No expenses found!\n")

# Main menu
def main():
    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice!\n")

# Run program
main()