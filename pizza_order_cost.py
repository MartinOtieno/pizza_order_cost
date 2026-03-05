print("Welcome to pizza delivery company")

# pizza size
pizza_size = input("Enter pizaa size (Small or Large): ")

# number of toppings
toppings = int(input("Enter number of toppings: "))

# delivery distance
distance = int(input("Enter delivery in Miles: "))

# base pizza cost using conditional statements
if pizza_size == "Small":
    base_price = 8
elif pizza_size == "large":
    base_price = 12
else:
    print("Invalid pizza Size Selected")
    base_price = 0
    
# calculating topping cost
topping_cost = toppings * 1

# Calculating delivery fee
if distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5)
    
# Calculating the total cost
total_cost = base_price + topping_cost + delivery_fee

#Displaying the total cots
print(f"\nPizaza Order Display")
print(f"Pizza Size: {pizza_size}")
print(f"Toppings : {toppings}")
print(f"Deliver Distance: {distance} miles")
print(f"Total Cost: ${total_cost}")

print("Thanks for shopping with us!")