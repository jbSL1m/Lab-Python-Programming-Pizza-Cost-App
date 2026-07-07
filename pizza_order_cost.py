print("Thanks for Choosing Johnny B's Pizza!")

# Ask the user for order details.
# input() always returns text, so we convert toppings to int and distance to float.
size = input("Enter pizza size (small or large): ")
toppings = int(input("Enter number of toppings: "))
distance = float(input("Enter delivery distance in miles: "))

# Set the base price using size.
# .lower() lets the user type SMALL, Small, or small.
if size.lower() == "small":
    base_price = 8.00
elif size.lower() == "large":
    base_price = 12.00
else:
    # If the size is invalid, show a message and use 0 as a fallback base price.
    print("Invalid pizza size entered.")
    base_price = 0

# Each topping adds $1.00.
topping_cost = toppings * 1.00

# Delivery is $2.00 for up to 5 miles.
# After 5 miles, add $1.00 for each extra mile.
if distance <= 5:
    delivery_cost = 2.00
else:
    delivery_cost = 2.00 + (distance - 5) * 1.00

# Add all parts to get the final total.
total_cost = base_price + topping_cost + delivery_cost

# Show the final cost with 2 decimal places (money format).
print(f"Your total pizza order cost is: ${total_cost:.2f}")
