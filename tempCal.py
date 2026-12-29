print("Temperature calculator")
celsius = float(input("Enter temperature in Celsius: "))
def celsius_to_fernheit(celsius):
    fernheit = (celsius * 9/5) + 32
    return fernheit

fahrenheit = celsius_to_fernheit(celsius)
print(f"{celsius}°C is equal to {fahrenheit}°F")
