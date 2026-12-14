"""
Smart Sales & Inventory Analyzer
A beginner-friendly Python CLI project.

Run:
    python main.py

The application stores products and sales in CSV files inside data/.
"""

import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt


# ============================================================
# PART 1 — PROJECT SETUP
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

PRODUCTS_FILE = os.path.join(DATA_DIR, "products.csv")
SALES_FILE = os.path.join(DATA_DIR, "sales.csv")

DEFAULT_LOW_STOCK_LIMIT = 5

PRODUCT_FIELDS = [
    "product_id",
    "name",
    "price",
    "quantity",
    "low_stock_limit",
]

SALE_FIELDS = [
    "sale_id",
    "product_id",
    "product_name",
    "quantity",
    "unit_price",
    "total",
    "date",
]


def initialize_files():
    """Create the data directory and CSV files with headers if needed."""
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(PRODUCTS_FILE):
        with open(PRODUCTS_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=PRODUCT_FIELDS)
            writer.writeheader()

    if not os.path.exists(SALES_FILE):
        with open(SALES_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=SALE_FIELDS)
            writer.writeheader()


# ============================================================
# PART 2 — PRODUCT MANAGEMENT
# ============================================================

def load_products():
    """Load products from CSV and convert numeric fields to numbers."""
    products = {}

    with open(PRODUCTS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if not row.get("product_id"):
                continue

            products[row["product_id"]] = {
                "name": row["name"],
                "price": float(row["price"]),
                "quantity": int(row["quantity"]),
                "low_stock_limit": int(row["low_stock_limit"]),
            }

    return products


def save_products(products):
    """Save all products to CSV."""
    with open(PRODUCTS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=PRODUCT_FIELDS)
        writer.writeheader()

        for product_id, details in products.items():
            writer.writerow({
                "product_id": product_id,
                "name": details["name"],
                "price": details["price"],
                "quantity": details["quantity"],
                "low_stock_limit": details["low_stock_limit"],
            })


def add_product(products):
    """Ask the user for product details and add a new product."""
    print("\n--- Add New Product ---")

    product_id = input("Enter product ID: ").strip().upper()
    if not product_id:
        print("Product ID cannot be empty.")
        return

    if product_id in products:
        print("This product ID already exists.")
        return

    name = input("Enter product name: ").strip()
    if not name:
        print("Product name cannot be empty.")
        return

    try:
        price = float(input("Enter product price: "))
        quantity = int(input("Enter available quantity: "))

        if price <= 0:
            print("Price must be greater than zero.")
            return

        if quantity < 0:
            print("Quantity cannot be negative.")
            return

        products[product_id] = {
            "name": name,
            "price": price,
            "quantity": quantity,
            "low_stock_limit": DEFAULT_LOW_STOCK_LIMIT,
        }

        save_products(products)
        print(f"Product '{name}' added successfully.")

    except ValueError:
        print("Invalid input. Price must be a number and quantity must be an integer.")


def display_products(products):
    """Display all products in the inventory."""
    print("\n--- Product Inventory ---")

    if not products:
        print("No products found.")
        return

    print("-" * 75)
    print(f"{'ID':<12}{'PRODUCT':<22}{'PRICE':>12}{'QUANTITY':>12}{'LOW LIMIT':>14}")
    print("-" * 75)

    for product_id, details in products.items():
        print(
            f"{product_id:<12}"
            f"{details['name'][:20]:<22}"
            f"${details['price']:>10.2f}"
            f"{details['quantity']:>12}"
            f"{details['low_stock_limit']:>14}"
        )

    print("-" * 75)


# ============================================================
# PART 3 — SALES TRACKING
# ============================================================

def load_sales():
    """Load sales records from CSV."""
    sales = []

    with open(SALES_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if not row.get("sale_id"):
                continue

            sales.append({
                "sale_id": row["sale_id"],
                "product_id": row["product_id"],
                "product_name": row["product_name"],
                "quantity": int(row["quantity"]),
                "unit_price": float(row["unit_price"]),
                "total": float(row["total"]),
                "date": row["date"],
            })

    return sales


def save_sales(sales):
    """Save all sales records to CSV."""
    with open(SALES_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=SALE_FIELDS)
        writer.writeheader()
        writer.writerows(sales)


def get_next_sale_id(sales):
    """Generate a unique sequential sale ID, even after old records exist."""
    existing_ids = []

    for sale in sales:
        try:
            existing_ids.append(int(sale["sale_id"]))
        except (ValueError, TypeError):
            continue

    return str(max(existing_ids, default=0) + 1)


def record_sale(products, sales):
    """Record a sale and update the available product quantity."""
    print("\n--- Record New Sale ---")

    if not products:
        print("There are no products. Add a product first.")
        return

    product_id = input("Enter product ID: ").strip().upper()

    if product_id not in products:
        print("Product not found.")
        return

    try:
        quantity = int(input("Enter quantity sold: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        product = products[product_id]

        if quantity > product["quantity"]:
            print(f"Not enough stock. Available quantity: {product['quantity']}")
            return

        unit_price = product["price"]
        total = unit_price * quantity

        sale = {
            "sale_id": get_next_sale_id(sales),
            "product_id": product_id,
            "product_name": product["name"],
            "quantity": quantity,
            "unit_price": unit_price,
            "total": round(total, 2),
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

        # Update in-memory data, then persist both files.
        sales.append(sale)
        product["quantity"] -= quantity

        save_sales(sales)
        save_products(products)

        print("\nSale recorded successfully.")
        print(f"Sale ID: {sale['sale_id']}")
        print(f"Product: {product['name']}")
        print(f"Quantity sold: {quantity}")
        print(f"Total amount: ${total:.2f}")
        print(f"Remaining stock: {product['quantity']}")

    except ValueError:
        print("Please enter a valid whole number for quantity.")


def display_sales(sales):
    """Display the recorded sales history."""
    print("\n--- Sales History ---")

    if not sales:
        print("No sales recorded yet.")
        return

    for sale in sales:
        print(
            f"\nSale #{sale['sale_id']} | {sale['date']}\n"
            f"Product: {sale['product_name']} ({sale['product_id']})\n"
            f"Quantity: {sale['quantity']} | "
            f"Unit price: ${sale['unit_price']:.2f} | "
            f"Total: ${sale['total']:.2f}"
        )


# ============================================================
# PART 4 — DATA STORAGE
# ============================================================

# Data persistence is implemented through:
# - initialize_files()
# - load_products() / save_products()
# - load_sales() / save_sales()
#
# These functions keep the data available after the application closes.


# ============================================================
# PART 5 — SALES ANALYSIS
# ============================================================

def analyze_sales(sales):
    """Calculate key sales performance metrics."""
    print("\n--- Sales Analysis ---")

    if not sales:
        print("No sales data available.")
        return

    total_revenue = sum(sale["total"] for sale in sales)
    total_units = sum(sale["quantity"] for sale in sales)
    total_transactions = len(sales)
    average_sale = total_revenue / total_transactions

    product_sales = {}

    for sale in sales:
        product_name = sale["product_name"]
        product_sales[product_name] = (
            product_sales.get(product_name, 0) + sale["quantity"]
        )

    best_selling_product = max(product_sales, key=product_sales.get)

    print(f"Total revenue: ${total_revenue:.2f}")
    print(f"Total units sold: {total_units}")
    print(f"Total transactions: {total_transactions}")
    print(f"Average transaction value: ${average_sale:.2f}")
    print(
        f"Best-selling product: {best_selling_product} "
        f"({product_sales[best_selling_product]} units)"
    )


# ============================================================
# PART 6 — INVENTORY ANALYSIS & VISUALIZATION
# ============================================================

def analyze_inventory(products):
    """Calculate inventory metrics and identify low-stock products."""
    print("\n--- Inventory Analysis ---")

    if not products:
        print("No products available.")
        return

    total_products = len(products)
    total_stock = sum(product["quantity"] for product in products.values())
    inventory_value = sum(
        product["price"] * product["quantity"]
        for product in products.values()
    )

    low_stock_products = []

    for product_id, product in products.items():
        if product["quantity"] <= product["low_stock_limit"]:
            low_stock_products.append(
                (product_id, product["name"], product["quantity"])
            )

    print(f"Total product types: {total_products}")
    print(f"Total units in stock: {total_stock}")
    print(f"Current inventory value: ${inventory_value:.2f}")

    print("\nLow-stock alerts:")

    if low_stock_products:
        for product_id, name, quantity in low_stock_products:
            print(f"- {name} (ID: {product_id}) — {quantity} units remaining")
    else:
        print("All products have sufficient stock.")


def show_sales_chart(sales):
    """Display a bar chart of units sold by product."""
    if not sales:
        print("No sales data available for the chart.")
        return

    product_sales = {}

    for sale in sales:
        name = sale["product_name"]
        product_sales[name] = product_sales.get(name, 0) + sale["quantity"]

    names = list(product_sales.keys())
    quantities = list(product_sales.values())

    plt.figure(figsize=(10, 5))
    plt.bar(names, quantities)
    plt.title("Sales by Product")
    plt.xlabel("Products")
    plt.ylabel("Units Sold")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()


def show_inventory_chart(products):
    """Display a bar chart of current inventory quantities."""
    if not products:
        print("No products available for the chart.")
        return

    names = [product["name"] for product in products.values()]
    quantities = [product["quantity"] for product in products.values()]

    plt.figure(figsize=(10, 5))
    plt.bar(names, quantities)
    plt.title("Current Inventory Levels")
    plt.xlabel("Products")
    plt.ylabel("Available Quantity")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()


# ============================================================
# PART 7 — MAIN PROGRAM & MENU
# ============================================================

def main():
    """Start the application and handle user menu choices."""
    initialize_files()

    products = load_products()
    sales = load_sales()

    while True:
        print("\n" + "=" * 42)
        print(" SMART SALES & INVENTORY ANALYZER")
        print("=" * 42)
        print("1. Add New Product")
        print("2. Display Products")
        print("3. Record New Sale")
        print("4. Display Sales History")
        print("5. Analyze Sales")
        print("6. Analyze Inventory")
        print("7. Show Sales Chart")
        print("8. Show Inventory Chart")
        print("0. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_product(products)
        elif choice == "2":
            display_products(products)
        elif choice == "3":
            record_sale(products, sales)
        elif choice == "4":
            display_sales(sales)
        elif choice == "5":
            analyze_sales(sales)
        elif choice == "6":
            analyze_inventory(products)
        elif choice == "7":
            show_sales_chart(sales)
        elif choice == "8":
            show_inventory_chart(products)
        elif choice == "0":
            print("\nThank you for using Smart Sales & Inventory Analyzer.")
            break
        else:
            print("Invalid choice. Please select an option from the menu.")


if __name__ == "__main__":
    main()
