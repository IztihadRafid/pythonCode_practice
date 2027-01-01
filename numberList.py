count = 0
try:
    num = list(map(float, (input("Enter numbers: ").split())))
    for i in num:
        count = count + 1
    print(count)
except ValueError:
    print("TEXT not acceptable")
