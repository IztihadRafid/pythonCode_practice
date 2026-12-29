greetings = "Welcome to tech world!"
print(greetings)
name = input("Enter your name: ")
product_name = input("Enter the product name: ")
price = float(input("Enter the price of the product: "))
quantity = int(input("Enter the quantity of the product: "))
discount = float(input("Enter the discount percentage: "))
total_price = price * quantity
discount_amount = total_price * (discount / 100)
final_price = total_price - discount_amount
print(f"Hello {name}, the total price for {quantity} {product_name}(s) after a discount of {discount}% is: ${final_price:.2f}")