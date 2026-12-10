from pathlib import Path
from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"


def load_menu():
    menu_file = DATA / "menu.txt"
    menu = {}

    with open(menu_file, "r", encoding="utf-8") as f:
        for line_num, raw_line in enumerate(f, start=1):
            line = raw_line.strip()
            if not line:
                continue

            parts = line.split("|")
            if len(parts) != 5:
                print(f"Skipped line {line_num}: {line}")
                continue

            code, name, category, price_str, stock_str = parts
            code = code.strip().upper()
            name = name.strip()
            category = category.strip().lower()

            if category not in CATEGORIES:
                print(f"Skipped line {line_num}: {line}")
                continue

            try:
                price = float(price_str)
                stock = int(stock_str)
            except ValueError:
                print(f"Skipped line {line_num}: {line}")
                continue

            menu[code] = MenuItem(code, name, category, price, stock)

    return menu


def save_menu(menu):
    menu_file = DATA / "menu.txt"
    with open(menu_file, "w", encoding="utf-8") as f:
        for item in menu.values():
            f.write(item.to_line() + "\n")


def append_order(order):
    orders_file = DATA / "orders.txt"
    with open(orders_file, "a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")


def load_orders():
    orders_file = DATA / "orders.txt"
    if not orders_file.exists():
        return []

    orders = []
    with open(orders_file, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue

            parts = line.split("|")
            if len(parts) != 4:
                continue

            order_id = int(parts[0])
            customer = parts[1]
            items_part = parts[2]
            total = float(parts[3])

            items_dict = {}
            if items_part:
                for pair in items_part.split(","):
                    code, qty_str = pair.split(":")
                    items_dict[code] = items_dict.get(code, 0) + int(qty_str)

            orders.append((order_id, customer, items_dict, total))

    return orders


def write_report(lines):
    report_file = DATA / "report.txt"
    with open(report_file, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
