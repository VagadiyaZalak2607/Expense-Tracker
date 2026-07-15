expenses = []


def show_menu():
    print("\n====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Search Expense")
    print("5. Exit")


def add_expense():
    title = input("Enter expense title: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    expense = {
        "title": title,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print("Expense added successfully!")


def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    print("\n----- Expense List -----")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['title']} | ₹{expense['amount']} | {expense['category']}")


def delete_expense():
    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses()

    try:
        index = int(input("Enter expense number to delete: "))

        if 1 <= index <= len(expenses):
            deleted = expenses.pop(index - 1)
            print(f"{deleted['title']} deleted successfully!")
        else:
            print("Invalid expense number.")

    except ValueError:
        print("Please enter a valid number.")


def search_expense():
    keyword = input("Enter title to search: ").lower()

    found = False

    for expense in expenses:
        if keyword in expense["title"].lower():
            print(f"{expense['title']} | ₹{expense['amount']} | {expense['category']}")
            found = True

    if not found:
        print("Expense not found.")


while True:
    show_menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        delete_expense()

    elif choice == "4":
        search_expense()

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid Choice!")