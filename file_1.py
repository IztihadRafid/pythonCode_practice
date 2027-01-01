expenses = []
amount = input("Enter expenses: ")
file = open("expenses.txt", "a")
file.write(amount + "\n")
file.close()
