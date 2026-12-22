import pandas as pd

# ==============================
# FILE PATHS
# ==============================

INPUT_FILE = "data/processed/orders_bad.csv"
CLEAN_FILE = "data/processed/orders_clean.csv"
REJECTED_FILE = "data/processed/orders_rejected.csv"

CUSTOMERS_FILE = "data/raw/customers.csv"
PRODUCTS_FILE = "data/raw/products.csv"


# ==============================
# LOAD DATA
# ==============================

print("Loading data...")

orders = pd.read_csv(INPUT_FILE)
customers = pd.read_csv(CUSTOMERS_FILE)
products = pd.read_csv(PRODUCTS_FILE)

print("Orders loaded:", len(orders))
print("Customers loaded:", len(customers))
print("Products loaded:", len(products))


# ==============================
# DATA TYPE CLEANING
# ==============================

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    format="mixed",
    errors="coerce"
)

orders["quantity"] = pd.to_numeric(
    orders["quantity"],
    errors="coerce"
)

orders["unit_price"] = pd.to_numeric(
    orders["unit_price"],
    errors="coerce"
)

orders["total_amount"] = pd.to_numeric(
    orders["total_amount"],
    errors="coerce"
)


# ==============================
# VALIDATION RULES
# ==============================

valid_customer_ids = set(customers["customer_id"])
valid_product_ids = set(products["product_id"])

invalid_customer = ~orders["customer_id"].isin(valid_customer_ids)
invalid_product = ~orders["product_id"].isin(valid_product_ids)

invalid_quantity = orders["quantity"] <= 0
invalid_price = orders["unit_price"] <= 0

calculated_total = (
    orders["quantity"] * orders["unit_price"]
).round(2)

invalid_total = (
    orders["total_amount"].round(2) != calculated_total
)

invalid_date = (
    orders["order_date"].isna()
    | (orders["order_date"] > pd.Timestamp.now())
)

valid_payment_statuses = {
    "Paid",
    "Pending",
    "Failed",
    "Refunded"
}

valid_order_statuses = {
    "Delivered",
    "Shipped",
    "Processing",
    "Cancelled"
}

invalid_payment = ~orders["payment_status"].isin(
    valid_payment_statuses
)

invalid_order_status = ~orders["order_status"].isin(
    valid_order_statuses
)

duplicate_order = orders["order_id"].duplicated(
    keep="first"
)


# ==============================
# COMBINE ALL INVALID RECORDS
# ==============================

invalid_records = (
    invalid_customer
    | invalid_product
    | invalid_quantity
    | invalid_price
    | invalid_total
    | invalid_date
    | invalid_payment
    | invalid_order_status
    | duplicate_order
)


# ==============================
# SEPARATE CLEAN & REJECTED DATA
# ==============================

rejected_orders = orders[invalid_records].copy()

clean_orders = orders[~invalid_records].copy()


# ==============================
# RECALCULATE TOTAL AMOUNT
# ==============================

clean_orders["total_amount"] = (
    clean_orders["quantity"]
    * clean_orders["unit_price"]
).round(2)


# ==============================
# SAVE FILES
# ==============================

clean_orders.to_csv(
    CLEAN_FILE,
    index=False
)

rejected_orders.to_csv(
    REJECTED_FILE,
    index=False
)


# ==============================
# FINAL REPORT
# ==============================

print("\n==========================================")
print("TRANSFORMATION COMPLETED")
print("==========================================")

print("Original orders:", len(orders))
print("Clean orders:", len(clean_orders))
print("Rejected orders:", len(rejected_orders))

print("\nClean data saved to:")
print(CLEAN_FILE)

print("\nRejected data saved to:")
print(REJECTED_FILE)