import os
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "ecommerce_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.environ["DB_PASSWORD"]
DB_PORT = int(os.getenv("DB_PORT", "5432"))

SCHEMA_NAME = "ecommerce_platform"


# ==========================================
# FILE PATHS
# ==========================================

CUSTOMERS_FILE = "data/raw/customers.csv"
PRODUCTS_FILE = "data/raw/products.csv"
ORDERS_FILE = "data/processed/orders_clean.csv"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def create_connection():

    print("Connecting to PostgreSQL...")

    connection = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )
    print("PostgreSQL connection successful.")
    print("Database:", connection.get_dsn_parameters()["dbname"])

    return connection


# ==========================================
# CREATE SCHEMA AND TABLES
# ==========================================

def create_tables(connection):

    cursor = connection.cursor()

    print("\nCreating schema...")

    cursor.execute(
        f"CREATE SCHEMA IF NOT EXISTS {SCHEMA_NAME};"
    )

    print("Schema ready.")

    print("\nCreating tables...")

    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {SCHEMA_NAME}.customers (
            customer_id INTEGER PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(150),
            city VARCHAR(100),
            state VARCHAR(100),
            country VARCHAR(50),
            signup_date DATE
        );
    """)

    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {SCHEMA_NAME}.products (
            product_id INTEGER PRIMARY KEY,
            product_name VARCHAR(200),
            category VARCHAR(100),
            brand VARCHAR(100),
            price NUMERIC(12,2),
            cost NUMERIC(12,2),
            stock_quantity INTEGER,
            rating NUMERIC(3,2),
            created_date DATE
        );
    """)

    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {SCHEMA_NAME}.orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            order_date TIMESTAMP,
            unit_price NUMERIC(12,2),
            total_amount NUMERIC(14,2),
            payment_status VARCHAR(50),
            order_status VARCHAR(50),

            CONSTRAINT fk_customer
                FOREIGN KEY (customer_id)
                REFERENCES {SCHEMA_NAME}.customers(customer_id),

            CONSTRAINT fk_product
                FOREIGN KEY (product_id)
                REFERENCES {SCHEMA_NAME}.products(product_id)
        );
    """)

    connection.commit()

    cursor.close()

    print("Tables created successfully.")


# ==========================================
# LOAD CUSTOMERS
# ==========================================

def load_customers(connection):

    print("\nLoading customers...")

    df = pd.read_csv(CUSTOMERS_FILE)

    cursor = connection.cursor()

    query = f"""
        INSERT INTO {SCHEMA_NAME}.customers (
            customer_id,
            name,
            email,
            city,
            state,
            country,
            signup_date
        )
        VALUES %s
        ON CONFLICT (customer_id) DO NOTHING
    """

    data = [
        tuple(row)
        for row in df.itertuples(index=False, name=None)
    ]

    execute_values(cursor, query, data)

    connection.commit()

    cursor.close()

    print("Customers loaded:", len(data))


# ==========================================
# LOAD PRODUCTS
# ==========================================

def load_products(connection):

    print("\nLoading products...")

    df = pd.read_csv(PRODUCTS_FILE)

    cursor = connection.cursor()

    query = f"""
        INSERT INTO {SCHEMA_NAME}.products (
            product_id,
            product_name,
            category,
            brand,
            price,
            cost,
            stock_quantity,
            rating,
            created_date
        )
        VALUES %s
        ON CONFLICT (product_id) DO NOTHING
    """

    data = [
        tuple(row)
        for row in df.itertuples(index=False, name=None)
    ]

    execute_values(cursor, query, data)

    connection.commit()

    cursor.close()

    print("Products loaded:", len(data))


# ==========================================
# LOAD ORDERS
# ==========================================

def load_orders(connection):

    print("\nLoading orders...")

    df = pd.read_csv(ORDERS_FILE)

    cursor = connection.cursor()

    query = f"""
        INSERT INTO {SCHEMA_NAME}.orders (
            order_id,
            customer_id,
            product_id,
            quantity,
            order_date,
            unit_price,
            total_amount,
            payment_status,
            order_status
        )
        VALUES %s
        ON CONFLICT (order_id) DO NOTHING
    """

    data = [
        tuple(row)
        for row in df.itertuples(index=False, name=None)
    ]

    execute_values(cursor, query, data)

    connection.commit()

    cursor.close()

    print("Orders loaded:", len(data))


# ==========================================
# MAIN PIPELINE
# ==========================================

def main():

    print("==========================================")
    print("STARTING DATABASE LOAD")
    print("==========================================")

    connection = create_connection()

    try:

        create_tables(connection)

        load_customers(connection)

        load_products(connection)

        load_orders(connection)

        print("\n==========================================")
        print("DATABASE LOAD COMPLETED")
        print("==========================================")

    except Exception as error:

        connection.rollback()

        print("\nERROR:", error)

    finally:

        connection.close()

        print("\nPostgreSQL connection closed.")


# ==========================================
# RUN
# ==========================================

if __name__ == "__main__":
    main()
