def fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        next_number = a + b
        a = b
        b = next_number

    return a


n = int(input("enter n: "))
print(fibonacci(n))
