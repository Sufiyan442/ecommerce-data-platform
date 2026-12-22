BEGIN;

-- Customer Dimension
INSERT INTO ecommerce_dw.dim_customer
(customer_id, name, email, city, state, country, signup_date)
SELECT
    c.customer_id, c.name, c.email,
    c.city, c.state, c.country, c.signup_date
FROM ecommerce_platform.customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM ecommerce_dw.dim_customer d
    WHERE d.customer_id = c.customer_id
);

-- Product Dimension
INSERT INTO ecommerce_dw.dim_product
(product_id, product_name, category, brand, price, cost, rating)
SELECT
    p.product_id, p.product_name, p.category,
    p.brand, p.price, p.cost, p.rating
FROM ecommerce_platform.products p
WHERE NOT EXISTS (
    SELECT 1
    FROM ecommerce_dw.dim_product d
    WHERE d.product_id = p.product_id
);

-- Date Dimension
INSERT INTO ecommerce_dw.dim_date
(date_key, full_date, day, month, month_name,
 quarter, year, day_name)
SELECT
    TO_CHAR(dt, 'YYYYMMDD')::INTEGER,
    dt,
    EXTRACT(DAY FROM dt)::INTEGER,
    EXTRACT(MONTH FROM dt)::INTEGER,
    TO_CHAR(dt, 'FMMonth'),
    EXTRACT(QUARTER FROM dt)::INTEGER,
    EXTRACT(YEAR FROM dt)::INTEGER,
    TO_CHAR(dt, 'FMDay')
FROM (
    SELECT DISTINCT order_date::DATE AS dt
    FROM ecommerce_platform.orders
    WHERE order_date IS NOT NULL
) dates
WHERE NOT EXISTS (
    SELECT 1
    FROM ecommerce_dw.dim_date d
    WHERE d.full_date = dates.dt
);

COMMIT;
