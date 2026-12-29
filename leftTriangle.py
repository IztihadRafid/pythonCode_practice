def left_triangle(n):
    rows=[]
    row= ""
    for j in range(1,n+1):
            row= row+"*"
            rows.append(row)
    return "\n".join(rows)
n = int(input("enter number: "))

def right_triangle(n):
    rows = []
    row = ""
    for j in range(1, n + 1):
        row = row + "*"
        space = " " * (n - j)
        rows.append(space + row)
    return "\n".join(rows)

print(right_triangle(n))
# def left_triangle(n):
#     return "\n".join("*" * i for i in range(1, n + 1))

print(left_triangle(n))