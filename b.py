# minture to seconds
def second_to_minute(seconds):
    minutes = seconds / 60
    return minutes

seconds = int(input("Enter seconds: "))
print(second_to_minute(seconds))