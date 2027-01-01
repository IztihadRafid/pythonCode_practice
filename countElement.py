try:
    sizeOfArray = int(input("Enter Size of Array: "))
    arr = []
    for i in range(sizeOfArray):
        number = int(input(f"Enter Element {i}: "))
        # arr = [1, 2, 2, 3, 3, 3, 4, 6, 6]
        arr.append(number)

    element = int(input("Enter number to find frequency: "))
    count = 0
    for i in arr:
        if i == element:
            count += 1

    print("Array: ", arr)
    print("Frequency: ", count)

except ValueError:
    print("only number acceptable")
