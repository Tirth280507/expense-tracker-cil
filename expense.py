import csv


class Expense:

    def __init__(self, name, amount, category):
        self.name = name
        self.amount = amount
        self.category = category
       
    
    def __str__(self):
        return f"{self.name} - ${self.amount} ({self.category})"

class ExpenseTracker:

    def __init__(self):
        self.expenses : list[Expense] = []
        self.categories = ["Food", "Home", "Work", "Fun"]

    def add_expense(self) -> None:

        while True :
            name = input("Enter expense name: ")

            try:
                amount = float(input("Enter amount ($): "))
            except ValueError:
                print("Invalid amount! Try again.")
                return

            print("\nSelect Category:")
            for i,cat in enumerate(self.categories,start=1):
                print(f"{i}. {cat}")

            while True: 
                try: 
                    selected = int(input(f"Enter category number (1 - {len(self.categories)}) : ")) - 1
                    if selected in range(len(self.categories)):
                        break
                    else:
                         print("Invalid category number.")
                except ValueError:
                    print("Please enter a valid number.")
            
            category = self.categories[selected]
            expense = Expense(name, amount,category)
            self.expenses.append(expense)
            print(f"✅ Expense '{name}' added successfully!")

            more = input("Want to add more expense (y/n) : ")
        
            if more.lower() == "n":
                break
            

    def show_expenses(self):
        if not self.expenses:
            print("No Expenses yet.")
            return
        
        print("\n📋 All Expenses:")
        for i,expense in enumerate(self.expenses, start=1):
            print(f"{i}. {expense}")

    def total_spend(self):
            total = sum(exp.amount for exp in self.expenses)
            print(f"\n💰 Total Spent: ${total}")

    def category_summary(self):
        summary = {}
        for exp in self.expenses:
            summary[exp.category] = summary.get(exp.category,0) + exp.amount

        print("\n📊 Spending by Category:")
        for cat,amount in summary.items():
            print(f"{cat} : ${amount}")

    def remaining_budget(self):
        try:
            budget = float(input("\nEnter your monthly budget: "))
        except ValueError:
            print("Invalid budget!")
            return

        total = sum(exp.amount for exp in self.expenses)
        remaining = budget - total
        print(f"Budget: ${budget}")
        print(f"Spent: ${total}")
        print(f"Remaining: ${remaining}")

    def save_expenses(self):

        with open("expenses.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)

            writer.writerow(["Name", "Amount", "Category"])

            for exp in self.expenses:
                writer.writerow([exp.name, exp.amount, exp.category])
    
    def load_expenses(self):

        try:
            with open("expenses.csv","r", encoding="utf-8") as f:
                reader = csv.DictReader(f)

                for row in reader:
                    expense = Expense(
                        row["Name"],
                        float(row["Amount"]),
                        row["Category"]
                    )

                    self.expenses.append(expense)

        except FileNotFoundError:
            pass


    def delete_expenses(self):

        self.show_expenses()

        try:
            index = int(input("Enter the Expense Number : ")) - 1
            removed = self.expenses.pop(index)
            print(f"Deleted {removed}")
        except (ValueError,IndexError):
            print("Invalid selection")
            
