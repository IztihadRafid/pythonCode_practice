num = int(input("number: "))
count = 0 
for i in range(1,num+1):
    if(i%2==0):
        count = count + i


print(count)