import pandas as pd
import numpy as np
from faker import Faker
import random
fake = Faker()
NUM_CUSTOMERS = 50000
INDIAN_CITIES = {
    "Mumbai": "Maharashtra",
    "Pune": "Maharashtra",
    "Delhi": "Delhi",
    "Bengaluru": "Karnataka",
    "Hyderabad": "Telangana",
    "Chennai": "Tamil Nadu",
    "Kolkata": "West Bengal",
    "Ahmedabad": "Gujarat",
    "Jaipur": "Rajasthan",
    "Lucknow": "Uttar Pradesh"
}
customers = []
for i in range(NUM_CUSTOMERS):
    city = random.choice(list(INDIAN_CITIES.keys()))
    customer = {
        "customer_id" : i + 1,
        "name" : fake.name(),
        "email" : fake.email(),
        "city": city,
        "state": INDIAN_CITIES[city],
        "country": "India",
        "signup_date" : fake.date_between(start_date='-3y',end_date='today') 
    }
    customers.append(customer)

print("Total customers:",len(customers))
df = pd.DataFrame(customers)
print(df.head())
df.to_csv("data/raw/customers.csv", index = False)
print("Customer data saved successfully.")
print("Rows:",len(df))
print("Columns:",len(df.columns))
duplicate_ids = df["customer_id"].duplicated().sum()
print("Duplicate customer IDs:", duplicate_ids)
print("\nMissing values:")
print(df.isnull().sum())
print("\nData Type:")
print(df.dtypes)
duplicate_emails = df["email"].duplicated().sum()
print("Duplicate emails:", duplicate_emails)
duplicate_email_rows = df[df["email"].duplicated(keep=False)]

print("\nDuplicate email records:")
print(duplicate_email_rows.head(10))

unique_emails = df["email"].nunique()
print("Unique emails:",unique_emails)
invalid_cities = ~df["city"].isin(INDIAN_CITIES.keys())
print("Invalid cities:", invalid_cities.sum())
invalid_city_state = df.apply(
    lambda row : INDIAN_CITIES[row["city"]] != row["state"],
    axis=1
)
print("Invalid city-state combinations:", invalid_city_state.sum())

future_dates = pd.to_datetime(df["signup_date"]) > pd.Timestamp.today()
print("Future signup dates:", future_dates.sum())
expected_ids = set(range(1, NUM_CUSTOMERS + 1))
actual_ids = set(df["customer_id"])

missing_ids = expected_ids - actual_ids

print("Missing customer IDs:", len(missing_ids))


# ==========================================
# PRODUCTS DATA GENERATION
# ==========================================

NUM_PRODUCTS = 10000

PRODUCT_CATEGORIES = [
    "Electronics",
    "Computers",
    "Mobile Accessories",
    "Home Appliances",
    "Fashion",
    "Books",
    "Sports",
    "Beauty",
    "Grocery",
    "Furniture"
]

BRANDS = [
    "Samsung",
    "Apple",
    "Dell",
    "HP",
    "Lenovo",
    "Sony",
    "LG",
    "OnePlus",
    "Boat",
    "Nike",
    "Adidas",
    "Philips",
    "Whirlpool",
    "Prestige",
    "Generic"
]

products = []

for i in range(NUM_PRODUCTS):
    product = {
        "product_id": i + 1,
        "product_name": fake.catch_phrase(),
        "category": random.choice(PRODUCT_CATEGORIES),
        "brand": random.choice(BRANDS),
        "price": round(random.uniform(100, 100000), 2),
        "cost": round(random.uniform(50, 80000), 2),
        "stock_quantity": random.randint(0, 1000),
        "rating": round(random.uniform(1, 5), 1),
        "created_date": fake.date_between(
            start_date="-3y",
            end_date="today"
        )
    }

    products.append(product)

print("\nTotal products:", len(products))

products_df = pd.DataFrame(products)

print(products_df.head())

products_df.to_csv(
    "data/raw/products.csv",
    index=False
)

print("Product data saved successfully.")

print("Product rows:", len(products_df))
print("Product columns:", len(products_df.columns))

# ==========================================
# PRODUCTS VALIDATION
# ==========================================

duplicate_product_ids = products_df["product_id"].duplicated().sum()
print("Duplicate product IDs:", duplicate_product_ids)

print("\nProduct missing values:")
print(products_df.isnull().sum())

print("\nProduct data types:")
print(products_df.dtypes)

duplicate_product_names = products_df["product_name"].duplicated().sum()
print("Duplicate product names:", duplicate_product_names)

invalid_categories = ~products_df["category"].isin(
    PRODUCT_CATEGORIES
)
print("Invalid categories:", invalid_categories.sum())

invalid_brands = ~products_df["brand"].isin(BRANDS)
print("Invalid brands:", invalid_brands.sum())

invalid_prices = products_df["price"] <= 0
print("Invalid prices:", invalid_prices.sum())

invalid_costs = products_df["cost"] <= 0
print("Invalid costs:", invalid_costs.sum())

invalid_stock = products_df["stock_quantity"] < 0
print("Invalid stock quantities:", invalid_stock.sum())

invalid_ratings = (
    (products_df["rating"] < 1) |
    (products_df["rating"] > 5)
)
print("Invalid ratings:", invalid_ratings.sum())

future_product_dates = (
    pd.to_datetime(products_df["created_date"])
    > pd.Timestamp.today()
)
print("Future product dates:", future_product_dates.sum())

expected_product_ids = set(range(1, NUM_PRODUCTS + 1))
actual_product_ids = set(products_df["product_id"])

missing_product_ids = expected_product_ids - actual_product_ids
print("Missing product IDs:", len(missing_product_ids))

# ==========================================
# ORDERS DATA GENERATION
# ==========================================

NUM_ORDERS = 500000

# Possible values
PAYMENT_STATUSES = [
    "Paid",
    "Pending",
    "Failed",
    "Refunded"
]

ORDER_STATUSES = [
    "Delivered",
    "Shipped",
    "Processing",
    "Cancelled"
]

# Customer IDs and Product IDs
customer_ids = df["customer_id"].values
product_ids = products_df["product_id"].values

# Generate random customer IDs
order_customer_ids = np.random.choice(
    customer_ids,
    NUM_ORDERS
)

# Generate random product IDs
order_product_ids = np.random.choice(
    product_ids,
    NUM_ORDERS
)

# Generate quantity between 1 and 5
order_quantities = np.random.randint(
    1,
    6,
    NUM_ORDERS
)

# Create product price lookup
product_price_map = products_df.set_index(
    "product_id"
)["price"]

# Get price according to product_id
order_unit_prices = (
    pd.Series(order_product_ids)
    .map(product_price_map)
    .to_numpy()
)

# Calculate total amount
order_total_amounts = (
    order_quantities * order_unit_prices
)

# Generate order dates
random_days = np.random.randint(
    0,
    730,
    NUM_ORDERS
)

order_dates = (
    pd.Timestamp.today()
    - pd.to_timedelta(random_days, unit="D")
)

# Generate payment status
order_payment_statuses = np.random.choice(
    PAYMENT_STATUSES,
    NUM_ORDERS,
    p=[0.85, 0.08, 0.05, 0.02]
)

# Generate order status
order_statuses = np.random.choice(
    ORDER_STATUSES,
    NUM_ORDERS,
    p=[0.75, 0.10, 0.10, 0.05]
)

# Create Orders DataFrame
orders_df = pd.DataFrame({
    "order_id": np.arange(1, NUM_ORDERS + 1),
    "customer_id": order_customer_ids,
    "product_id": order_product_ids,
    "quantity": order_quantities,
    "order_date": order_dates,
    "unit_price": order_unit_prices,
    "total_amount": order_total_amounts,
    "payment_status": order_payment_statuses,
    "order_status": order_statuses
})

print("\n==========================================")
print("ORDERS DATA")
print("==========================================")

print("Total orders:", len(orders_df))

print("\nFirst 5 orders:")
print(orders_df.head())

# Save orders
orders_df.to_csv(
    "data/raw/orders.csv",
    index=False
)

print("\nOrders data saved successfully.")

print("Order rows:", len(orders_df))
print("Order columns:", len(orders_df.columns))


# ==========================================
# ORDERS VALIDATION
# ==========================================

print("\n==========================================")
print("ORDERS VALIDATION")
print("==========================================")


# 1. Duplicate Order IDs
duplicate_order_ids = (
    orders_df["order_id"]
    .duplicated()
    .sum()
)

print(
    "Duplicate order IDs:",
    duplicate_order_ids
)


# 2. Missing values
print("\nMissing values:")
print(orders_df.isnull().sum())


# 3. Data types
print("\nOrder data types:")
print(orders_df.dtypes)


# 4. Invalid Customer IDs
invalid_customer_ids = ~orders_df[
    "customer_id"
].isin(customer_ids)

print(
    "Invalid customer IDs:",
    invalid_customer_ids.sum()
)


# 5. Invalid Product IDs
invalid_product_ids = ~orders_df[
    "product_id"
].isin(product_ids)

print(
    "Invalid product IDs:",
    invalid_product_ids.sum()
)


# 6. Invalid quantity
invalid_quantities = (
    orders_df["quantity"] <= 0
)

print(
    "Invalid quantities:",
    invalid_quantities.sum()
)


# 7. Invalid unit price
invalid_unit_prices = (
    orders_df["unit_price"] <= 0
)

print(
    "Invalid unit prices:",
    invalid_unit_prices.sum()
)


# 8. Check total amount calculation
calculated_total = (
    orders_df["quantity"]
    * orders_df["unit_price"]
)

total_amount_errors = ~np.isclose(
    orders_df["total_amount"],
    calculated_total
)

print(
    "Total amount calculation errors:",
    total_amount_errors.sum()
)


# 9. Future order dates
future_order_dates = (
    pd.to_datetime(orders_df["order_date"])
    > pd.Timestamp.today()
)

print(
    "Future order dates:",
    future_order_dates.sum()
)


# 10. Missing Order IDs
expected_order_ids = set(
    range(1, NUM_ORDERS + 1)
)

actual_order_ids = set(
    orders_df["order_id"]
)

missing_order_ids = (
    expected_order_ids
    - actual_order_ids
)

print(
    "Missing order IDs:",
    len(missing_order_ids)
)


# 11. Invalid payment statuses
invalid_payment_statuses = ~orders_df[
    "payment_status"
].isin(PAYMENT_STATUSES)

print(
    "Invalid payment statuses:",
    invalid_payment_statuses.sum()
)


# 12. Invalid order statuses
invalid_order_statuses = ~orders_df[
    "order_status"
].isin(ORDER_STATUSES)

print(
    "Invalid order statuses:",
    invalid_order_statuses.sum()
)


# 13. Basic order statistics
print("\nOrder statistics:")

print(
    "Total revenue:",
    round(
        orders_df["total_amount"].sum(),
        2
    )
)

print(
    "Average order value:",
    round(
        orders_df["total_amount"].mean(),
        2
    )
)

print(
    "Maximum order value:",
    round(
        orders_df["total_amount"].max(),
        2
    )
)

print(
    "Minimum order value:",
    round(
        orders_df["total_amount"].min(),
        2
    )
)