# Inventory Manager

# Store:
# Product Name
# Price
# Quantity

# Print:
# Most Expensive Product
# Cheapest Product
# Total Inventory Value

inventory_manager = {
    "Laptop": {
        "price": 50000,
        "quantity": 5
    },
    "Mouse": {
        "price": 800,
        "quantity": 10
    },
    "Keyboard": {
        "price": 1500,
        "quantity": 8
    }
}

highest_price = 0
highest_product = ""

lowest_price = float("inf")
lowest_product = ""

total_value = 0

for product, details in inventory_manager.items():
    
    if details["price"] > highest_price:
        highest_price = details["price"]
        highest_product = product

    if details["price"] < lowest_price:
            lowest_price = details["price"]
            lowest_product = product

    total_value += details["price"] * details["quantity"]

print(f"Most expensive product is: {highest_product} : {highest_price}")
print(f"Cheapest product is: {lowest_product} : {lowest_price}")
print(f"Total Inventory Value is: {total_value}")

    

