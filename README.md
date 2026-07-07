# Pizza Order Cost App

This Python program calculates the total cost of a pizza delivery order.

## What the program asks for

The user enters:
- Pizza size: `small` or `large`
- Number of toppings
- Delivery distance in miles

## Pricing Rules

- Small pizza: `$8.00`
- Large pizza: `$12.00`
- Each topping: `$1.00`
- Delivery fee:
  - `$2.00` for the first 5 miles
  - `$1.00` for each additional mile after 5 miles

## How the total is calculated

The program adds together:
- Base pizza price
- Topping cost
- Delivery cost

## How to run the program

From the project folder, run:

```bash
python3 pizza_order_cost.py
```

## How to run the tests

From the project folder, run:

```bash
python3 -m unittest test_pizza_order_cost.py
```

The tests check:
- Small pizza total for a delivery within 5 miles
- Large pizza total for a delivery beyond 5 miles
- Base price for a large pizza
- Delivery cost after 5 miles
- Invalid pizza size handling

## Example

```text
Thanks for Choosing Johnny B's Pizza!
Enter pizza size (small or large): large
Enter number of toppings: 3
Enter delivery distance in miles: 8
Your total pizza order cost is: $20.00
```

## File in this project

- `pizza_order_cost.py` - main Python script for the pizza cost calculator
- `test_pizza_order_cost.py` - unit tests for the pizza cost calculator
