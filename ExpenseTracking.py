import datetime

# List or dictionary 
expenses = []

# add expenses
def add_expenses(amount, category, description="", date=None):
    if date is None:
        date = datetime.date.today().strftime("%Y-%m-%d")

    expense = {
        "amount" : amount,
        "category" : category.lower(),
        "description" : description,
        "date" : date
    }   

    expenses.append(expense)
    print("\n Expense added Successfullyy")

# Remove Expenses

def remove_expenses(index):
    if 0 <= index < len(expenses):
        removed = expenses.pop(index)
        print(f"\n Removed expense: {removed}\n")
    else:
        print("\n Invalid index. No expense removed.\n")

# Total expenses

def get_total_expenses():
    return sum(exp["amount"] for exp in expenses)


# Total expemses by category

def get_expenses_by_category(category):
    return sum(exp["amount"] for exp in expenses if exp["category"] == category.lower())


# Generate Summary

def generate_summary():
    print("\n----- Expense Summary -----")
    
    total = get_total_expenses()
    print(f"Total Expense: ₹{total}")

    # Find unique categories
    categories = set(exp["category"] for exp in expenses)

    print("\n Expenses by Category:")
    for cat in categories:
        cat_total = get_expenses_by_category(cat)
        print(f" - {cat.title()}: ₹{cat_total}")

    print("-----------------------------------\n")

# Show all expenses
def show_all_expenses():
    print("\n------ All Expenses -------")
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    for idx, exp in enumerate(expenses):
        print(f"{idx}. ₹{exp['amount']} | {exp['category']} | {exp['description']} | {exp['date']}")
    print("-----------------------------------\n")


# Menu bar
def menu():
    while True:
        print("\n---------- Expense Tracker ---------")
        print("1. Add Expense")
        print("2. Remove Expense")
        print("3. View All Expenses")
        print("4. Total Expenses")
        print("5. Category-wise Expenses")
        print("6. Summary")
        print("7. Exit")
        print("=====================================")

        choice = input("\n Enter your choice (1-7): ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category (food, transport, utilities, etc.): ")
            desc = input("Enter description (optional): ")
            date = input("Enter date (YYYY-MM-DD) or leave blank for today: ")

            if date.strip() == "":
                date = None

            add_expenses(amount, category, desc, date)

        elif choice == "2":
            show_all_expenses()
            idx = int(input("Enter index to remove: "))
            remove_expenses(idx)

        elif choice == "3":
            show_all_expenses()

        elif choice == "4":
            print(f"\nTotal Expense: ₹{get_total_expenses()}\n")

        elif choice == "5":
            category = input("Enter category: ")
            print(f"\nTotal for '{category}': ₹{get_expenses_by_category(category)}\n")

        elif choice == "6":
            generate_summary()

        elif choice == "7":
            print("\n Exiting... Goodbye!!!!")
            break

        else:
            print("\n Invalid choice. Try again.\n")


# main program start from here :
menu()
