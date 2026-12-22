import pandas as pd


# ==========================================
# FILE PATHS
# ==========================================

ORDERS_FILE = "data/raw/orders.csv"
OUTPUT_FILE = "data/processed/orders_bad.csv"


# ==========================================
# LOAD ORDERS
# ==========================================

print("Loading orders...")

orders = pd.read_csv(ORDERS_FILE)

print("Original orders:", len(orders))


# ==========================================
# 1. INVALID CUSTOMER ID
# ==========================================

orders.loc[0, "customer_id"] = 99999999

print("Added invalid customer ID")


# ==========================================
# 2. INVALID PRODUCT ID
# ==========================================

orders.loc[1, "product_id"] = 99999999

print("Added invalid product ID")


# ==========================================
# 3. INVALID QUANTITY
# ==========================================

orders.loc[2, "quantity"] = -5

print("Added invalid quantity")


# ==========================================
# 4. INVALID UNIT PRICE
# ==========================================

orders.loc[3, "unit_price"] = -100

print("Added invalid unit price")


# ==========================================
# 5. WRONG TOTAL AMOUNT
# ==========================================

orders.loc[4, "total_amount"] = 999999

print("Added wrong total amount")


# ==========================================
# 6. FUTURE ORDER DATE
# ==========================================

orders.loc[5, "order_date"] = "2035-01-01"

print("Added future order date")


# ==========================================
# 7. INVALID PAYMENT STATUS
# ==========================================

orders.loc[6, "payment_status"] = "Unknown"

print("Added invalid payment status")


# ==========================================
# 8. INVALID ORDER STATUS
# ==========================================

orders.loc[7, "order_status"] = "Unknown"

print("Added invalid order status")


# ==========================================
# 9. DUPLICATE ORDER
# ==========================================

duplicate_row = orders.iloc[[8]].copy()

orders = pd.concat(
    [orders, duplicate_row],
    ignore_index=True
)

print("Added duplicate order")


# ==========================================
# SAVE BAD DATA
# ==========================================

orders.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\n==========================================")
print("BAD DATA CREATED")
print("==========================================")

print("Original rows: 500000")
print("New rows:", len(orders))

print("\nSaved to:")
print(OUTPUT_FILE)