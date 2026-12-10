from cafe import Order, CATEGORIES
from storage import load_menu, save_menu, append_order, load_orders, write_report


def handle_order(menu):
    customer = input("Customer name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return

    existing_orders = load_orders()
    order_id = len(existing_orders) + 1
    order = Order(order_id, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()
        if code == "DONE":
            break

        if code not in menu:
            print("Unknown code.")
            continue

        item = menu[code]
        qty_str = input("Quantity: ").strip()

        try:
            qty = int(qty_str)
        except ValueError:
            print("Enter a whole number.")
            continue

        if qty < 1:
            print("Quantity must be at least 1.")
            continue

        if not order.add(item, qty):
            print(f"Not enough stock. Available: {item.stock}")
            continue

        print(f"Added: {qty} x {item.name}")

    if len(order.lines) == 0:
        print("Order cancelled (no items).")
        return

    print(order.receipt())
    append_order(order)
    save_menu(menu)


def handle_history():
    orders = load_orders()
    if not orders:
        print("No orders yet.")
        return

    for order_id, customer, items_dict, total in orders:
        total_items = sum(items_dict.values())
        print(f"{order_id} | {customer} | {total_items} items | {total:.2f} TRY")


def handle_report(menu):
    orders = load_orders()
    num_orders = len(orders)
    total_revenue = sum(o[3] for o in orders)
    avg_order = (total_revenue / num_orders) if num_orders > 0 else 0.0

    sold_by_code = {}
    sold_by_cat = {cat: 0 for cat in CATEGORIES}

    for _, _, items_dict, _ in orders:
        for code, qty in items_dict.items():
            sold_by_code[code] = sold_by_code.get(code, 0) + qty
            if code in menu:
                cat = menu[code].category
                sold_by_cat[cat] += qty

    if sold_by_code:
        best_code = max(sold_by_code, key=sold_by_code.get)
        best_qty = sold_by_code[best_code]
        best_name = menu[best_code].name if best_code in menu else best_code
        best_seller_text = f"{best_name} ({best_qty})"
    else:
        best_seller_text = "none"

    low_stock_list = []
    for item in menu.values():
        if item.stock < 5:
            low_stock_list.append(f"{item.name} ({item.stock})")
    low_stock_text = ", ".join(low_stock_list) if low_stock_list else "none"

    report_lines = [
        f"Orders: {num_orders}",
        f"Revenue: {total_revenue:.2f} TRY",
        f"Average order: {avg_order:.2f} TRY",
        f"Best seller: {best_seller_text}",
        "Items sold by category:",
    ]
    for cat in CATEGORIES:
        report_lines.append(f"  {cat}: {sold_by_cat[cat]}")
    report_lines.append(f"Low stock: {low_stock_text}")

    for line in report_lines:
        print(line)

    write_report(report_lines)
    print("Report saved to data/report.txt")


def main():
    try:
        menu = load_menu()
    except FileNotFoundError:
        print("data/menu.txt not found. Create it first.")
        return

    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        print()
        cmd = input("menu / order / history / report / quit: ").strip().lower()

        if cmd == "menu":
            for item in menu.values():
                print(item)
        elif cmd == "order":
            handle_order(menu)
        elif cmd == "history":
            handle_history()
        elif cmd == "report":
            handle_report(menu)
        elif cmd == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
