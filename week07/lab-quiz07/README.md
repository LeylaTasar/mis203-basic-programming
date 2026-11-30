# Week 07 - Lab Quiz: Inventory Desk

## Overview
`lab07_inventory_desk.py` is a modular command-line inventory management program written in Python. It stores product records in a nested dictionary keyed by product code (containing name, price, and stock quantity) and uses dedicated functions with a recursive menu flow to view stock, process sales, restock items, and generate an inventory summary report.

## Features & Commands
- `show`: Displays all registered products with their code, name, unit price, and current stock.
- `sell`: Prompts for a product code and quantity, validates stock availability, deducts sold units, and displays the transaction total.
- `restock`: Prompts for a product code and quantity to add new stock to an existing item.
- `report`: Prints a summary of total product types, total units in stock, total inventory value, and low-stock alerts.
- `exit`: Terminates the program cleanly.

## Test Run
- **Test Case:** Attempted to sell `15` units of product `P101` when the available stock was `10` units.
- **Expected & Actual Output:** The program blocked the transaction, displayed an `"Insufficient stock"` warning message showing the current available amount, and kept the stock unchanged at `10`.

## Change After Testing
- **Issue Found:** Entering product codes in lowercase (e.g., `p101`) or with trailing spaces caused `"Product not found"` errors even for valid products.
- **Fix Applied:** Added `.strip().upper()` to all product code inputs and `.strip().lower()` to menu commands so inputs are handled consistently regardless of casing or extra spaces.
