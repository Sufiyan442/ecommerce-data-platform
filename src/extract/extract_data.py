import pandas as pd


# ==========================================
# FILE PATHS
# ==========================================

CUSTOMERS_FILE = "data/raw/customers.csv"
PRODUCTS_FILE = "data/raw/products.csv"
ORDERS_FILE = "data/raw/orders.csv"


# ==========================================
# EXTRACT CUSTOMERS
# ==========================================

def extract_customers():

    print("Extracting customers...")

    customers_df = pd.read_csv(CUSTOMERS_FILE)

    print("Customers extracted:", len(customers_df))

    return customers_df


# ==========================================
# EXTRACT PRODUCTS
# ==========================================

def extract_products():

    print("Extracting products...")

    products_df = pd.read_csv(PRODUCTS_FILE)

    print("Products extracted:", len(products_df))

    return products_df


# ==========================================
# EXTRACT ORDERS
# ==========================================

def extract_orders():

    print("Extracting orders...")

    orders_df = pd.read_csv(ORDERS_FILE)

    print("Orders extracted:", len(orders_df))

    return orders_df


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    print("==========================================")
    print("STARTING EXTRACTION")
    print("==========================================")

    customers = extract_customers()
    products = extract_products()
    orders = extract_orders()

    print("\n==========================================")
    print("EXTRACTION COMPLETED")
    print("==========================================")

    print("\nCustomers:")
    print(customers.head())

    print("\nProducts:")
    print(products.head())

    print("\nOrders:")
    print(orders.head())


    