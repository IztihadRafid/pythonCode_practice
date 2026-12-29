num= int(input("enter: "))

# for i in range(1,num+1):
#     print("*", end=" ")
#     for j in range(1, num):
#         print("*",end=" ")
#     print()

def pt(num):
        rows= []
        for i in range(1,num+1):
            row= ""
            for j in range(1,num+1):
                row += "*"
            rows.append(row)
        return "\n".join(rows)


print(pt(num))                 