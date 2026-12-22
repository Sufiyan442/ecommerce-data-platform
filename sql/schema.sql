--
-- PostgreSQL database dump
--

\restrict 7ppcC5rpUBxZAbRxTqd2ub4KzolJLnB18CFHi8BPy1oNW8WcRDjBMzDtJU4wL80

-- Dumped from database version 18.7 (Ubuntu 18.7-0ubuntu0.26.04.1)
-- Dumped by pg_dump version 18.7 (Ubuntu 18.7-0ubuntu0.26.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: ecommerce_dw; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA ecommerce_dw;


--
-- Name: ecommerce_platform; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA ecommerce_platform;


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: dim_customer; Type: TABLE; Schema: ecommerce_dw; Owner: -
--

CREATE TABLE ecommerce_dw.dim_customer (
    customer_key integer NOT NULL,
    customer_id integer NOT NULL,
    name character varying(100),
    email character varying(150),
    city character varying(100),
    state character varying(100),
    country character varying(100),
    signup_date date
);


--
-- Name: dim_customer_customer_key_seq; Type: SEQUENCE; Schema: ecommerce_dw; Owner: -
--

CREATE SEQUENCE ecommerce_dw.dim_customer_customer_key_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: dim_customer_customer_key_seq; Type: SEQUENCE OWNED BY; Schema: ecommerce_dw; Owner: -
--

ALTER SEQUENCE ecommerce_dw.dim_customer_customer_key_seq OWNED BY ecommerce_dw.dim_customer.customer_key;


--
-- Name: dim_date; Type: TABLE; Schema: ecommerce_dw; Owner: -
--

CREATE TABLE ecommerce_dw.dim_date (
    date_key integer NOT NULL,
    full_date date NOT NULL,
    day integer,
    month integer,
    month_name character varying(20),
    quarter integer,
    year integer,
    day_name character varying(20)
);


--
-- Name: dim_product; Type: TABLE; Schema: ecommerce_dw; Owner: -
--

CREATE TABLE ecommerce_dw.dim_product (
    product_key integer NOT NULL,
    product_id integer NOT NULL,
    product_name character varying(150),
    category character varying(100),
    brand character varying(100),
    price numeric(12,2),
    cost numeric(12,2),
    rating numeric(3,2)
);


--
-- Name: dim_product_product_key_seq; Type: SEQUENCE; Schema: ecommerce_dw; Owner: -
--

CREATE SEQUENCE ecommerce_dw.dim_product_product_key_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: dim_product_product_key_seq; Type: SEQUENCE OWNED BY; Schema: ecommerce_dw; Owner: -
--

ALTER SEQUENCE ecommerce_dw.dim_product_product_key_seq OWNED BY ecommerce_dw.dim_product.product_key;


--
-- Name: fact_orders; Type: TABLE; Schema: ecommerce_dw; Owner: -
--

CREATE TABLE ecommerce_dw.fact_orders (
    order_id character varying(50) NOT NULL,
    customer_key integer NOT NULL,
    product_key integer NOT NULL,
    date_key integer NOT NULL,
    quantity integer,
    unit_price numeric(12,2),
    total_amount numeric(14,2)
);


--
-- Name: pipeline_control; Type: TABLE; Schema: ecommerce_dw; Owner: -
--

CREATE TABLE ecommerce_dw.pipeline_control (
    pipeline_name character varying(100) NOT NULL,
    last_processed_date date
);


--
-- Name: customers; Type: TABLE; Schema: ecommerce_platform; Owner: -
--

CREATE TABLE ecommerce_platform.customers (
    customer_id integer NOT NULL,
    name character varying(100),
    email character varying(150),
    city character varying(100),
    state character varying(100),
    country character varying(50),
    signup_date date
);


--
-- Name: orders; Type: TABLE; Schema: ecommerce_platform; Owner: -
--

CREATE TABLE ecommerce_platform.orders (
    order_id integer NOT NULL,
    customer_id integer,
    product_id integer,
    quantity integer,
    order_date timestamp without time zone,
    unit_price numeric(12,2),
    total_amount numeric(14,2),
    payment_status character varying(50),
    order_status character varying(50)
);


--
-- Name: products; Type: TABLE; Schema: ecommerce_platform; Owner: -
--

CREATE TABLE ecommerce_platform.products (
    product_id integer NOT NULL,
    product_name character varying(200),
    category character varying(100),
    brand character varying(100),
    price numeric(12,2),
    cost numeric(12,2),
    stock_quantity integer,
    rating numeric(3,2),
    created_date date
);


--
-- Name: dim_customer customer_key; Type: DEFAULT; Schema: ecommerce_dw; Owner: -
--

ALTER TABLE ONLY ecommerce_dw.dim_customer ALTER COLUMN customer_key SET DEFAULT nextval('ecommerce_dw.dim_customer_customer_key_seq'::regclass);


--
-- Name: dim_product product_key; Type: DEFAULT; Schema: ecommerce_dw; Owner: -
--

ALTER TABLE ONLY ecommerce_dw.dim_product ALTER COLUMN product_key SET DEFAULT nextval('ecommerce_dw.dim_product_product_key_seq'::regclass);


--
-- Name: dim_customer dim_customer_pkey; Type: CONSTRAINT; Schema: ecommerce_dw; Owner: -
--

ALTER TABLE ONLY ecommerce_dw.dim_customer
    ADD CONSTRAINT dim_customer_pkey PRIMARY KEY (customer_key);


--
-- Name: dim_date dim_date_pkey; Type: CONSTRAINT; Schema: ecommerce_dw; Owner: -
--

ALTER TABLE ONLY ecommerce_dw.dim_date
    ADD CONSTRAINT dim_date_pkey PRIMARY KEY (date_key);


--
-- Name: dim_product dim_product_pkey; Type: CONSTRAINT; Schema: ecommerce_dw; Owner: -
--

ALTER TABLE ONLY ecommerce_dw.dim_product
    ADD CONSTRAINT dim_product_pkey PRIMARY KEY (product_key);


--
-- Name: fact_orders fact_orders_pkey; Type: CONSTRAINT; Schema: ecommerce_dw; Owner: -
--

ALTER TABLE ONLY ecommerce_dw.fact_orders
    ADD CONSTRAINT fact_orders_pkey PRIMARY KEY (order_id);


--
-- Name: pipeline_control pipeline_control_pkey; Type: CONSTRAINT; Schema: ecommerce_dw; Owner: -
--

ALTER TABLE ONLY ecommerce_dw.pipeline_control
    ADD CONSTRAINT pipeline_control_pkey PRIMARY KEY (pipeline_name);


--
-- Name: customers customers_pkey; Type: CONSTRAINT; Schema: ecommerce_platform; Owner: -
--

ALTER TABLE ONLY ecommerce_platform.customers
    ADD CONSTRAINT customers_pkey PRIMARY KEY (customer_id);


--
-- Name: orders orders_pkey; Type: CONSTRAINT; Schema: ecommerce_platform; Owner: -
--

ALTER TABLE ONLY ecommerce_platform.orders
    ADD CONSTRAINT orders_pkey PRIMARY KEY (order_id);


--
-- Name: products products_pkey; Type: CONSTRAINT; Schema: ecommerce_platform; Owner: -
--

ALTER TABLE ONLY ecommerce_platform.products
    ADD CONSTRAINT products_pkey PRIMARY KEY (product_id);


--
-- Name: fact_orders fk_customer; Type: FK CONSTRAINT; Schema: ecommerce_dw; Owner: -
--

ALTER TABLE ONLY ecommerce_dw.fact_orders
    ADD CONSTRAINT fk_customer FOREIGN KEY (customer_key) REFERENCES ecommerce_dw.dim_customer(customer_key);


--
-- Name: fact_orders fk_date; Type: FK CONSTRAINT; Schema: ecommerce_dw; Owner: -
--

ALTER TABLE ONLY ecommerce_dw.fact_orders
    ADD CONSTRAINT fk_date FOREIGN KEY (date_key) REFERENCES ecommerce_dw.dim_date(date_key);


--
-- Name: fact_orders fk_product; Type: FK CONSTRAINT; Schema: ecommerce_dw; Owner: -
--

ALTER TABLE ONLY ecommerce_dw.fact_orders
    ADD CONSTRAINT fk_product FOREIGN KEY (product_key) REFERENCES ecommerce_dw.dim_product(product_key);


--
-- Name: orders fk_customer; Type: FK CONSTRAINT; Schema: ecommerce_platform; Owner: -
--

ALTER TABLE ONLY ecommerce_platform.orders
    ADD CONSTRAINT fk_customer FOREIGN KEY (customer_id) REFERENCES ecommerce_platform.customers(customer_id);


--
-- Name: orders fk_product; Type: FK CONSTRAINT; Schema: ecommerce_platform; Owner: -
--

ALTER TABLE ONLY ecommerce_platform.orders
    ADD CONSTRAINT fk_product FOREIGN KEY (product_id) REFERENCES ecommerce_platform.products(product_id);


--
-- PostgreSQL database dump complete
--

\unrestrict 7ppcC5rpUBxZAbRxTqd2ub4KzolJLnB18CFHi8BPy1oNW8WcRDjBMzDtJU4wL80

