import os
import psycopg2


DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "database": os.getenv("DB_NAME", "ecommerce_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.environ["DB_PASSWORD"],
    "port": int(os.getenv("DB_PORT", "5432"))
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def incremental_load():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO ecommerce_dw.fact_orders
    (
        order_id,
        customer_key,
        product_key,
        date_key,
        quantity,
        unit_price,
        total_amount
    )
    SELECT
        o.order_id,
        c.customer_key,
        p.product_key,
        d.date_key,
        o.quantity,
        o.unit_price,
        o.total_amount
    FROM ecommerce_platform.orders o
    JOIN ecommerce_dw.dim_customer c
        ON o.customer_id = c.customer_id
    JOIN ecommerce_dw.dim_product p
        ON o.product_id = p.product_id
    JOIN ecommerce_dw.dim_date d
        ON o.order_date::DATE = d.full_date
    WHERE NOT EXISTS (
        SELECT 1
        FROM ecommerce_dw.fact_orders f
        WHERE f.order_id = o.order_id::VARCHAR
    );
    """

    cursor.execute(query)

    inserted_rows = cursor.rowcount

    conn.commit()

    print(f"Incremental load completed.")
    print(f"New rows inserted: {inserted_rows}")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    incremental_load()
