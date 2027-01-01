products = {"laptop": 5, "mouse": 20, "keyboard": 10, "monitor": 5, "speaker": 7}
# print(products)
# output :{'laptop': 5, 'mouse': 20, 'keyboard': 10, 'monitor': 5, 'speaker': 7}

# print(products["mouse"])
# output: 20

# for product in products:
#     print(product, products[product])
"""laptop 5
mouse 20
keyboard 10
monitor 5
speaker 7"""
# students = {101: "john", 102: "doe", 103: "mellisa", 104: "dania"}
# print(103 in students)
# output: True

# del students[103]
# print(students)
"""{101: 'john', 102: 'doe', 104: 'dania'}"""

# print(products.keys())
# print(products.values())
# print(products.items())
getProduct = input("Enter product name: ")
print(products.get(getProduct, f"requested  {getProduct} not available"))
