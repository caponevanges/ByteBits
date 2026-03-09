import pytest
from customer import Customer
from fooditem import FoodItem
from menu import Menu
from transaction import Transaction

def test_order_totals():
    burger = FoodItem("Spicy Burger", 10.99, "Main", 5)
    soda = FoodItem("Large Soda", 2.99, "Drinks", 4)
    transaction = Transaction([burger, soda])
    assert transaction.totalCost == 13.98

def test_empty_totals():
    transaction = Transaction([])
    assert transaction.totalCost == 0

def test_filter_menu_by_category():
    menu = Menu()
    burger = FoodItem("Spicy Burger", 10.99, "Main", 5)
    soda = FoodItem("Large Soda", 2.99, "Drinks", 4)
    fries = FoodItem("Fries", 4.99, "Sides", 3)
    menu.addItem(burger)
    menu.addItem(soda)
    menu.addItem(fries)
    drinks = menu.filterByCategory("Drinks")
    assert len(drinks) == 1
    assert drinks[0].name == "Large Soda"