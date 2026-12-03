# Expense Tracker System

class ExpenseTracker:
    def __init__(self):
        self.expenses = {}  # Dictionary to store expense information categorized by their category
        self.predefined_categories = ['Food', 'Utilities', 'Transportation', 'Entertainment', 'Healthcare']

    # {"Healthcare": [20,30,40], "Food": [10,15], ...}  represents the structure of expenses categorized by their category.
    def add_expense(self, amount, category):
        if category not in self.predefined_categories:
            print(f"Invalid category. Please choose from: {', '.join(self.predefined_categories)}")
            return
        if amount <= 0:
            print("Amount must be greater than 0.")
            return
        if category in self.expenses:
            self.expenses[category].append(amount)
        else:
            self.expenses[category] = [amount]

    def list_expenses(self):
        print("Listing all expenses:")
        for category, amounts in self.expenses.items():
            for amount in amounts:
                print(f"Amount: ${amount}, Category: {category}")
        if not self.expenses:
            print("No expenses recorded.")
            
    def list_expenses_by_category(self, category):
        print(f"Listing expenses for category: {category}")
        if category in self.expenses:
            for amount in self.expenses[category]:
                print(f"Amount: ${amount}, Category: {category}")
        else:
            print("No expenses recorded for this category.")

    def total_expenses_per_category(self, category):
        total = sum(self.expenses.get(category, []))
        print(f"Total expenses for category '{category}': ${total}") 
        
    def avg_expenses_per_category(self, category):
        filtered_expenses = self.expenses.get(category, [])
        if filtered_expenses:
            avg = sum(filtered_expenses) / len(filtered_expenses)
            print(f"Average expenses for category '{category}': ${avg}")
        else:
            print(f"No expenses recorded for category '{category}'.")
            
expense_tracker = ExpenseTracker()
print("Welcome to the Expense Tracker!")
print("""
    Please input a valid category (Food, Utilities, Transportation, Entertainment, Healthcare) and a corresponding amount (e.g., 'Food 10')
    You can view the total and avg for a category by typing 'total <category>' or 'avg <category>'
    You can view total and avg amounts for all categories by typing 'total all' or 'avg all'
                   """)
while True:
    user_input = input("\nEnter your command or expense: ")

    if user_input.startswith("total "):
        _, category = user_input.split()
        if category == "all":
            for cat in expense_tracker.predefined_categories:
                expense_tracker.total_expenses_per_category(cat)
        else:
            expense_tracker.total_expenses_per_category(category)
    elif user_input.startswith("avg "):
        _, category = user_input.split()
        if category == "all":
            for cat in expense_tracker.predefined_categories:
                expense_tracker.avg_expenses_per_category(cat)
        else:
            expense_tracker.avg_expenses_per_category(category)
    elif any(user_input.startswith(cat) for cat in expense_tracker.predefined_categories):
        category, amount = user_input.split()
        amount = float(amount)
        expense_tracker.add_expense(amount, category)
        #expense_tracker.list_expenses_by_category(category)
    else:
        print("Invalid input. Please follow the instructions.")
    
