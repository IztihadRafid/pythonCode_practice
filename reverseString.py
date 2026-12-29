s=input("type text: ")

def reverseString(s):
    result = ""
    for c in s:
        result= c + result
    return result

print(reverseString(s))
