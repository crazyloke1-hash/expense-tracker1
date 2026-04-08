import os

expenses = []

# Load expenses from file on startup
def load_expenses():
    global expenses
    if os.path.exists("data.txt"):
        with open("data.txt", "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    name, amount = line.split(",")
                    expenses.append((name, float(amount)))

# Save expenses to file
def save_expense(name, amount):
    with open("data.txt", "a") as f:
        f.write(name + "," + str(amount) + "\n")

# Load expenses on startup
load_expenses()

while True:
    print("\n1.Add 2.View 3.Total 4.Delete 5.Exit")
    ch = input("Enter choice: ")

    if ch == '1':
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        expenses.append((name, amount))
        save_expense(name, amount)
        print("✓ Added successfully!")

    elif ch == '2':
        if expenses:
            print("\nExpenses List:")
            for i, e in enumerate(expenses, 1):
                print(f"{i}. {e[0]} : ${e[1]:.2f}")
        else:
            print("No expenses recorded yet!")

    elif ch == '3':
        if expenses:
            total = sum(x[1] for x in expenses)
            print(f"Total = ${total:.2f}")
        else:
            print("No expenses to calculate!")

    elif ch == '4':
        if expenses:
            for i, e in enumerate(expenses, 1):
                print(f"{i}. {e[0]} : ${e[1]:.2f}")
            idx = int(input("Enter expense number to delete: ")) - 1
            if 0 <= idx < len(expenses):
                removed = expenses.pop(idx)
                # Rewrite file without deleted expense
                with open("data.txt", "w") as f:
                    for e in expenses:
                        f.write(e[0] + "," + str(e[1]) + "\n")
                print(f"✓ Deleted: {removed[0]}")
            else:
                print("Invalid selection!")
        else:
            print("No expenses to delete!")

    elif ch == '5':
        print("Exiting...")
        break

    else:
        print("Invalid choice")
