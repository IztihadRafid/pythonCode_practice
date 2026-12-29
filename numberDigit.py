n = int(input("Number: "))
count = 0
n = abs(n)

while n > 0:
    n = n // 10   # drop last digit
    count += 1

print(count or 1)  # 0 has 1 digit