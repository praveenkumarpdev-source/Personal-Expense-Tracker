import json
import os


expenses = []


def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=2)


def load_expenses():
    if os.path.exists("expenses.json"):
        with open("expenses.json", "r") as file:
            return json.load(file)
    return []


def save_budget(budget):
    # Write the budget amount to a JSON file
    with open("budget.json", "w") as file:
        json.dump({"monthly_budget": budget}, file, indent=2)


def load_budget():
    # Read the budget from file, or return 0 if no budget is set
    if os.path.exists("budget.json"):
        with open("budget.json", "r") as file:
            data = json.load(file)
            return data.get("monthly_budget", 0)
    return 0

def set_budget():
    # Ask the user for a monthly budget amount
    while True:
        try:
            budget = float(input("Enter your monthly budget: $"))
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")

    save_budget(budget)
    print(f"\nMonthly budget set to ${budget:.2f}")

def check_budget():
    # Load the budget and compare total spending against it
    budget = load_budget()
    if budget == 0:
        return

    # Calculate total spending across all expenses
    total = sum(expense["amount"] for expense in expenses)
    percentage = (total / budget) * 100

    # Show different messages based on spending level
    if percentage > 100:
        print(f"\nALERT: OVER BUDGET! You've spent ${total:.2f} of your ${budget:.2f} budget ({percentage:.1f}%)")
    elif percentage >= 80:
        print(f"\nWARNING: You've spent ${total:.2f} of your ${budget:.2f} budget ({percentage:.1f}%)")


def add_expense():
    global expenses
    category = input("Enter category (e.g., Food, Transport, Entertainment): ")
    description = input("Enter description: ")

    while True:
        try:
            amount = float(input("Enter amount: "))
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")

    expense = {
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses()
    print(f"\nExpense added: {description} - ${amount:.2f} [{category}]")
    check_budget()


def view_expenses():
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    print(f"{'No.':<5}{'Category':<15}{'Description':<20}{'Amount':<10}")
    print("-" * 50)

    for i, expense in enumerate(expenses, 1):
        print(f"{i:<5}{expense['category']:<15}{expense['description']:<20}${expense['amount']:<9.2f}")

    total = sum(expense["amount"] for expense in expenses)
    print("-" * 50)
    print(f"{'Total:':<40}${total:.2f}")


def category_summary():
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    summary = {}
    for expense in expenses:
        category = expense["category"]
        if category in summary:
            summary[category] += expense["amount"]
        else:
            summary[category] = expense["amount"]

    print("\n--- Spending by Category ---")
    print(f"{'Category':<20}{'Total':<10}")
    print("-" * 30)

    for category, total in summary.items():
        print(f"{category:<20}${total:.2f}")

    grand_total = sum(summary.values())
    print("-" * 30)
    print(f"{'Grand Total:':<20}${grand_total:.2f}")


def main():
    global expenses
    expenses = load_expenses()

    print("=" * 40)
    print("Personal Expense Tracker")
    print("=" * 40)

    while True:
        print("\n--- Menu ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Category Summary")
        print("4.Set Monthly Budget")
        print("5. Exit")

        choice = input("\nChoose an option (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            set_budget()
        elif choice == "5":
            print("\nGoodbye! Your expenses have been saved.")
            break
        else:
            print("\nInvalid choice. Please enter 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()