n= int(input("enter n: "))
def sumOfDigits(n):
    # Write code here
    n=str(n)
    result = 0
    for sum in n:
        sum = int(sum)
        result = sum+result
    return result

print( sumOfDigits(n))