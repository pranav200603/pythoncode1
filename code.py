# 💰 Expense Data Management System
# Works fully on Programiz (no file saving required)

# ------------------------------------
# In-memory expense list (temporary storage)
# ------------------------------------
expenses = []

# ------------------------------------
# Function: Add a new expense
# ------------------------------------
def add_expense():
    print("\n🧾 --- Add New Expense ---")

    date = input("Enter date (YYYY-MM-DD): ")

    # Validate amount input
    try:
        amount = float(input("Enter amount (₹): "))
    except ValueError:
        print("❌ Invalid amount! Please enter a number.")
        return

    # Expense categories
    categories = [
        "Food",
        "Transport",
        "Entertainment",
        "Bills",
        "Shopping",
        "Health",
        "Education",
        "Others"
    ]

    print("\nSelect Expense Category:")
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat}")

    try:
        cat_choice = int(input("Enter category number (1-8): "))
        if 1 <= cat_choice <= len(categories):
            category = categories[cat_choice - 1]
        else:
            print("⚠️ Invalid choice, using 'Others'.")
            category = "Others"
    except ValueError:
        print("⚠️ Invalid input, using 'Others'.")
        category = "Others"

    description = input("Enter short description: ")

    # Store expense
    expense = {
        "date": date,
        "amount": amount,
        "category": category,
        "description": description
    }
    expenses.append(expense)

    print("\n✅ Expense added successfully!")
    print("----------------------------------")
    print(f"Date       : {date}")
    print(f"Amount     : ₹{amount:.2f}")
    print(f"Category   : {category}")
    print(f"Description: {description}")
    print("----------------------------------")

# ------------------------------------
# Function: View Expense Summary
# ------------------------------------
def show_summary():
    if not expenses:
        print("\n📂 No expense data found!")
        return

    total = sum(item["amount"] for item in expenses)
    print("\n📊 --- Expense Summary ---")
    print(f"Total Expenses: ₹{total:.2f}")

    # Category-wise summary
    category_summary = {}
    for item in expenses:
        category_summary[item["category"]] = category_summary.get(item["category"], 0) + item["amount"]

    print("\nExpenses by Category:")
    for cat, amt in category_summary.items():
        print(f" - {cat}: ₹{amt:.2f}")

    print("\nDetailed Expense List:")
    print(f"{'Date':<12} {'Amount':<10} {'Category':<15} Description")
    print("-" * 60)
    for e in expenses:
        print(f"{e['date']:<12} ₹{e['amount']:<9.2f} {e['category']:<15} {e['description']}")

# ------------------------------------
# Function: User Interface Menu
# ------------------------------------
def main_menu():
    while True:
        print("\n==============================")
        print("💰 EXPENSE RECORDING SYSTEM")
        print("==============================")
        print("1. Add Expense")
        print("2. View Expense Summary")
        print("3. Exit")
        print("==============================")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_summary()
        elif choice == "3":
            print("\n👋 Exiting Expense Manager. Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please select 1, 2, or 3.")

# ------------------------------------
# Run Program
# ------------------------------------
if __name__ == "__main__":
    main_menu()
