# ByteBites App Backend

This is the backend logic for the ByteBites app, managing customers, food items, menu, and transactions.

## Classes

- **Customer**: Manages customer name and purchase history for verification.
- **FoodItem**: Represents food items with name, price, category, and popularity rating.
- **Menu**: Collection of food items, allows adding items and filtering by category.
- **Transaction**: Groups selected items and computes the total cost.

## Usage

Run `python main.py` to see an example of creating a menu, customer, and transaction.

## Relationships

- A Customer has a list of Transactions (purchase history).
- A Menu has a list of FoodItems.
- A Transaction has a list of FoodItems and computes the total cost.