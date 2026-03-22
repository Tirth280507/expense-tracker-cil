from expense import Expense, ExpenseTracker

def main():

    tracker = ExpenseTracker()
    tracker.load_expenses()

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. Show Expenses")
        print("3. Total Spending")
        print("4. Spending by Category")
        print("5. Check Remaining Budget")
        print("6. Dlete Expnese")
        print("7. Exit")

       
        while True:
            try:
                choice = int(input("Enter your choice (1-7): "))
                if choice in range(1, 7):
                    break
                else:
                    print("Choice out of range!")
            except ValueError:
                print("Invalid input! Please enter a number.")

        
        if choice == 1:
            tracker.add_expense()
        elif choice == 2:
            tracker.show_expenses()
        elif choice == 3:
            tracker.total_spend()
        elif choice == 4:
            tracker.category_summary()
        elif choice == 5:
            tracker.remaining_budget()
        elif choice == 6:
            tracker.delete_expenses()
        elif choice == 7:
            tracker.save_expenses()
            print("Exiting Expenses Tracker. Goodbye!")
            break
if __name__ == "__main__":
    main()