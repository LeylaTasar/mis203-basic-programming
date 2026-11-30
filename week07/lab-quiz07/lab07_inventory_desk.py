inventory = {
    "P101": {"name": "Notebook", "price": 45.0, "stock": 10},
    "P102": {"name": "Pen", "price": 12.5, "stock": 25},
    "P103": {"name": "Folder", "price": 30.0, "stock": 4}
}


def show_stock():
    print("\n--- Current Stock ---")
    for code, info in inventory.items():
        print(f"{code} | {info['name']} | Price: {info['price']:.2f} TRY | Stock: {info['stock']}")
    print()


def sell_item():
    code = input("Enter product code to sell: ").strip().upper()
    if code not in inventory:
        print("Product not found.\n")
        return

    qty_input = input("Enter quantity to sell: ").strip()
    if not qty_input.isdigit() or int(qty_input) <= 0:
        print("Invalid quantity. Please enter a positive whole number.\n")
        return

    qty = int(qty_input)
    if qty > inventory[code]["stock"]:
        print(f"Insufficient stock. Available: {inventory[code]['stock']}\n")
        return

    inventory[code]["stock"] -= qty
    total_price = qty * inventory[code]["price"]
    print(f"Sold {qty} x {inventory[code]['name']} for {total_price:.2f} TRY.\n")


def restock_item():
    code = input("Enter product code to restock: ").strip().upper()
    if code not in inventory:
        print("Product not found.\n")
        return

    qty_input = input("Enter quantity to add: ").strip()
    if not qty_input.isdigit() or int(qty_input) <= 0:
        print("Invalid quantity. Please enter a positive whole number.\n")
        return

    qty = int(qty_input)
    inventory[code]["stock"] += qty
    print(f"Restocked {inventory[code]['name']}. New stock: {inventory[code]['stock']}\n")


def print_report():
    print("\n--- Inventory Report ---")
    total_types = len(inventory)
    total_units = 0
    total_value = 0.0

    for code, info in inventory.items():
        total_units += info["stock"]
        total_value += info["price"] * info["stock"]
        if info["stock"] < 5:
            print(f"[LOW STOCK] {code} - {info['name']}: only {info['stock']} left")

    print(f"Total Product Types: {total_types}")
    print(f"Total Units in Stock: {total_units}")
    print(f"Total Inventory Value: {total_value:.2f} TRY\n")


def main_menu():
    command = input("Enter command (show / sell / restock / report / exit): ").strip().lower()

    if command == "show":
        show_stock()
    elif command == "sell":
        sell_item()
    elif command == "restock":
        restock_item()
    elif command == "report":
        print_report()
    elif command == "exit":
        print("Exiting Inventory Desk. Goodbye!")
        return
    else:
        print("Invalid command. Please try again.\n")

    main_menu()


main_menu()
