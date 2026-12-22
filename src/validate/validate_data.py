import pandas as pd
import numpy as np


# ==========================================
# FILE PATHS
# ==========================================

CUSTOMERS_FILE = "data/raw/customers.csv"
PRODUCTS_FILE = "data/raw/products.csv"
ORDERS_FILE = "data/processed/orders_bad.csv"

# ==========================================
# LOAD DATA
# ==========================================

def load_data():

    print("Loading data...")

    customers = pd.read_csv(CUSTOMERS_FILE)
    products = pd.read_csv(PRODUCTS_FILE)
    orders = pd.read_csv(ORDERS_FILE)

    print("Customers:", len(customers))
    print("Products:", len(products))
    print("Orders:", len(orders))

    return customers, products, orders


# ==========================================
# CUSTOMER VALIDATION
# ==========================================

def validate_customers(customers):

    print("\n==========================================")
    print("CUSTOMER VALIDATION")
    print("==========================================")

    # Duplicate IDs
    duplicate_ids = customers["customer_id"].duplicated().sum()

    print("Duplicate customer IDs:", duplicate_ids)

    # Missing values
    missing_values = customers.isnull().sum()

    print("\nMissing values:")
    print(missing_values)

    # Duplicate emails
    duplicate_emails = customers["email"].duplicated().sum()

    print("\nDuplicate emails:", duplicate_emails)

    # Invalid country
    invalid_country = (
        customers["country"] != "India"
    ).sum()

    print("Invalid countries:", invalid_country)

    # Future signup dates
    customers["signup_date"] = pd.to_datetime(
        customers["signup_date"]
    )

    future_dates = (
        customers["signup_date"]
        > pd.Timestamp.today()
    ).sum()

    print("Future signup dates:", future_dates)


# ==========================================
# PRODUCT VALIDATION
# ==========================================

def validate_products(products):

    print("\n==========================================")
    print("PRODUCT VALIDATION")
    print("==========================================")

    # Duplicate IDs
    duplicate_ids = products["product_id"].duplicated().sum()

    print("Duplicate product IDs:", duplicate_ids)

    # Missing values
    print("\nMissing values:")
    print(products.isnull().sum())

    # Invalid prices
    invalid_prices = (
        products["price"] <= 0
    ).sum()

    print("\nInvalid prices:", invalid_prices)

    # Invalid costs
    invalid_costs = (
        products["cost"] <= 0
    ).sum()

    print("Invalid costs:", invalid_costs)

    # Invalid stock
    invalid_stock = (
        products["stock_quantity"] < 0
    ).sum()

    print("Invalid stock quantities:", invalid_stock)

    # Invalid ratings
    invalid_ratings = (
        (products["rating"] < 1)
        |
        (products["rating"] > 5)
    ).sum()

    print("Invalid ratings:", invalid_ratings)

    # Future dates
    products["created_date"] = pd.to_datetime(
        products["created_date"]
    )

    future_dates = (
        products["created_date"]
        > pd.Timestamp.today()
    ).sum()

    print("Future product dates:", future_dates)


# ==========================================
# ORDER VALIDATION
# ==========================================

def validate_orders(
    orders,
    customers,
    products
):

    print("\n==========================================")
    print("ORDER VALIDATION")
    print("==========================================")

    # --------------------------------------
    # Duplicate order IDs
    # --------------------------------------

    duplicate_orders = (
        orders["order_id"]
        .duplicated()
        .sum()
    )

    print(
        "Duplicate order IDs:",
        duplicate_orders
    )


    # --------------------------------------
    # Missing values
    # --------------------------------------

    print("\nMissing values:")

    print(
        orders.isnull().sum()
    )


    # --------------------------------------
    # Invalid customer IDs
    # --------------------------------------

    valid_customer_ids = set(
        customers["customer_id"]
    )

    invalid_customer_ids = ~orders[
        "customer_id"
    ].isin(valid_customer_ids)

    print(
        "\nInvalid customer IDs:",
        invalid_customer_ids.sum()
    )


    # --------------------------------------
    # Invalid product IDs
    # --------------------------------------

    valid_product_ids = set(
        products["product_id"]
    )

    invalid_product_ids = ~orders[
        "product_id"
    ].isin(valid_product_ids)

    print(
        "Invalid product IDs:",
        invalid_product_ids.sum()
    )


    # --------------------------------------
    # Invalid quantity
    # --------------------------------------

    invalid_quantity = (
        orders["quantity"] <= 0
    )

    print(
        "Invalid quantities:",
        invalid_quantity.sum()
    )


    # --------------------------------------
    # Invalid unit price
    # --------------------------------------

    invalid_price = (
        orders["unit_price"] <= 0
    )

    print(
        "Invalid unit prices:",
        invalid_price.sum()
    )


    # --------------------------------------
    # Total amount validation
    # --------------------------------------

    calculated_total = (
        orders["quantity"]
        * orders["unit_price"]
    ).round(2)

    total_errors = (
        orders["total_amount"].round(2)
        != calculated_total
    )

    print(
        "Total amount errors:",
        total_errors.sum()
    )


    # --------------------------------------
    # Future order dates
    # --------------------------------------

    orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    format="mixed",
    errors="coerce"
    )
    future_dates = (
        orders["order_date"]
        > pd.Timestamp.today()
    ).sum()

    print(
        "Future order dates:",
        future_dates
    )


    # --------------------------------------
    # Invalid payment status
    # --------------------------------------

    valid_payment_statuses = {
        "Paid",
        "Pending",
        "Failed",
        "Refunded"
    }

    invalid_payment_status = ~orders[
        "payment_status"
    ].isin(valid_payment_statuses)

    print(
        "Invalid payment statuses:",
        invalid_payment_status.sum()
    )


    # --------------------------------------
    # Invalid order status
    # --------------------------------------

    valid_order_statuses = {
        "Delivered",
        "Shipped",
        "Processing",
        "Cancelled"
    }

    invalid_order_status = ~orders[
        "order_status"
    ].isin(valid_order_statuses)

    print(
        "Invalid order statuses:",
        invalid_order_status.sum()
    )


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    print("==========================================")
    print("STARTING DATA VALIDATION")
    print("==========================================")

    customers, products, orders = load_data()

    validate_customers(customers)

    validate_products(products)

    validate_orders(
        orders,
        customers,
        products
    )

    print("\n==========================================")
    print("DATA VALIDATION COMPLETED")
    print("==========================================")