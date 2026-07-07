def get_base_price(size):
    # Use lowercase so the user can type the size in any letter case.
    normalized_size = size.lower()

    if normalized_size == "small":
        return 8.00
    if normalized_size == "large":
        return 12.00

    raise ValueError("Invalid pizza size entered.")


def get_delivery_cost(distance):
    # Delivery is $2.00 for the first 5 miles.
    if distance <= 5:
        return 2.00

    # After 5 miles, each extra mile costs $1.00 more.
    return 2.00 + (distance - 5) * 1.00


def calculate_total_cost(size, toppings, distance):
    # The base price depends on whether the pizza is small or large.
    base_price = get_base_price(size)

    # Each topping adds $1.00 to the order.
    topping_cost = toppings * 1.00

    # Delivery cost depends on how far away the order is going.
    delivery_cost = get_delivery_cost(distance)

    # Add all costs together to get the final price.
    return base_price + topping_cost + delivery_cost


def main():
    print("Thanks for Choosing Johnny B's Pizza!")

    # Ask the user for order details.
    # input() always returns text, so we convert toppings to int and distance to float.
    size = input("Enter pizza size (small or large): ")
    toppings = int(input("Enter number of toppings: "))
    distance = float(input("Enter delivery distance in miles: "))

    try:
        total_cost = calculate_total_cost(size, toppings, distance)
    except ValueError as error:
        print(error)
        return

    # Show the final cost with 2 decimal places (money format).
    print(f"Your total pizza order cost is: ${total_cost:.2f}")


if __name__ == "__main__":
    main()
