# ByteBites UML Class Diagram

```mermaid
classDiagram
    class Customer {
        +name: str
        +purchaseHistory: list[Transaction]
        +addTransaction(transaction: Transaction): void
        +verify(): bool
    }
    class FoodItem {
        +name: str
        +price: float
        +category: str
        +popularityRating: int
    }
    class Menu {
        +items: list[FoodItem]
        +addItem(item: FoodItem): void
        +filterByCategory(category: str): list[FoodItem]
    }
    class Transaction {
        +items: list[FoodItem]
        +totalCost: float
        +computeTotal(): float
    }
    Customer --> Transaction : purchaseHistory
    Menu --> FoodItem : items
    Transaction --> FoodItem : items
```