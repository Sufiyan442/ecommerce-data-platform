import os
import psycopg2


DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "database": os.getenv("DB_NAME", "ecommerce_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.environ["DB_PASSWORD"],
    "port": int(os.getenv("DB_PORT", "5432"))
}


def main():
    print("==========================================")
    print("WAREHOUSE DATA QUALITY CHECK")
    print("==========================================")

    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    # 1. Source order count
    cursor.execute("""
        SELECT COUNT(*)
        FROM ecommerce_platform.orders;
    """)
    source_orders = cursor.fetchone()[0]

    # 2. Warehouse order count
    cursor.execute("""
        SELECT COUNT(*)
        FROM ecommerce_dw.fact_orders;
    """)
    warehouse_orders = cursor.fetchone()[0]

    print("Source orders:", source_orders)
    print("Warehouse orders:", warehouse_orders)

    # 3. Orders missing from warehouse
    cursor.execute("""
        SELECT COUNT(*)
        FROM ecommerce_platform.orders o
        LEFT JOIN ecommerce_dw.fact_orders f
            ON o.order_id::varchar = f.order_id
        WHERE f.order_id IS NULL;
    """)
    missing_orders = cursor.fetchone()[0]

    print("Orders missing from warehouse:", missing_orders)

    # 4. Orders with invalid customer references
    cursor.execute("""
        SELECT COUNT(*)
        FROM ecommerce_dw.fact_orders f
        LEFT JOIN ecommerce_dw.dim_customer c
            ON f.customer_key = c.customer_key
        WHERE c.customer_key IS NULL;
    """)
    invalid_customers = cursor.fetchone()[0]

    print("Invalid customer references:", invalid_customers)

    # 5. Orders with invalid product references
    cursor.execute("""
        SELECT COUNT(*)
        FROM ecommerce_dw.fact_orders f
        LEFT JOIN ecommerce_dw.dim_product p
            ON f.product_key = p.product_key
        WHERE p.product_key IS NULL;
    """)
    invalid_products = cursor.fetchone()[0]

    print("Invalid product references:", invalid_products)

    # 6. Orders with invalid date references
    cursor.execute("""
        SELECT COUNT(*)
        FROM ecommerce_dw.fact_orders f
        LEFT JOIN ecommerce_dw.dim_date d
            ON f.date_key = d.date_key
        WHERE d.date_key IS NULL;
    """)
    invalid_dates = cursor.fetchone()[0]

    print("Invalid date references:", invalid_dates)

    print("\n==========================================")

    if (
        source_orders == warehouse_orders
        and missing_orders == 0
        and invalid_customers == 0
        and invalid_products == 0
        and invalid_dates == 0
    ):
        print("DATA QUALITY CHECK PASSED")
        print("==========================================")
    else:
        print("DATA QUALITY CHECK FAILED")
        print("==========================================")
        raise Exception("Warehouse data quality check failed.")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    main()
