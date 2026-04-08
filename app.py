expenses = []

while True:
    print("\n1.Add 2.View 3.Total 4.Exit")
    ch = input("Enter choice: ")

    if ch == '1':
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        expenses.append((name, amount))
        with open("data.txt", "a") as f:
            f.write(name + "," + str(amount) + "\n")
        print("Added successfully!")

    elif ch == '2':
        print("Expenses List:")
        for e in expenses:
            print(e[0], ":", e[1])

    elif ch == '3':
        total = sum(x[1] for x in expenses)
        print("Total =", total)

    elif ch == '4':
        print("Exiting...")
        break

    else:
        print("Invalid choice")