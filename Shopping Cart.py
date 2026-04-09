# TO SHOW THE USER WHAT ITEMS THAT ARE AVAILABLE
print("Item Available: water,banana, apple , hair gel")
print("Water = RM 1.00")
print("Apple = RM 2.50")
print("Banana = RM 2.50")
print("Hair Gel = RM 6.50")

# TO PROMPT USER TO CHOOSE WHAT ITEM TO BUY AND THE QUANTITY WANTED
item = input("Which item would you like?: ")
quantity = int(input("How many items would you like to buy?: "))

# TO CALCULATED THE TOTAL PRICES BASED ON THE ITEM CHOSE AND QUANTITY
# CAN ONLY CHOOSE ONE ITEM
if item == "Water" or item == "water":
    price = 1.00 * quantity
elif item == "Apple" or item == "apple":
    price = 2.50 * quantity
elif item == "Banana" or item == "banana":
    price = 2.50 * quantity
elif item == "Hair Gel" or item == "hair gel":
    price = 6.50 * quantity
else:
    print("item not available")
    price = 0

# TO PRINT OUT THE TOTAL PRICES
print(f"Total price is RM{price}")
