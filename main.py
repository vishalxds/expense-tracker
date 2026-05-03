from utils import add_expense, view_expenses,analyze_expenses

def menu():
    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. Analyze Expenses")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
           analyze_expenses()
        elif choice == "4":
         print("Goodbye!")
         break
        else:
            print("Invalid choice")

menu()