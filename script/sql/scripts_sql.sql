CREATE DATABASE db_online_store;

CREATE SCHEMA IF NOT EXISTS db_online_store;

CREATE TABLE IF NOT EXISTS "db_online_store"."categories" (
    "product_category_name" VARCHAR(100) PRIMARY KEY,
    "product_category_name_english" VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS "db_online_store"."geolocations" (
    "geolocation_zip_code_prefix" VARCHAR(20) NOT NULL,
    "geolocation_lat" NUMERIC(10, 8),
    "geolocation_lng" NUMERIC(11, 8),
    "geolocation_city" VARCHAR(100),
    "geolocation_state" CHAR(4)
);

CREATE TABLE IF NOT EXISTS "db_online_store"."products" (
    "product_id" CHAR(32) PRIMARY KEY,
    "product_category_name" VARCHAR(100),
    "product_name_length" INT,
    "product_description_length" INT,
    "product_photos_qty" INT,
    "product_weight_g" DECIMAL(10, 2),
    "product_length_cm" DECIMAL(10, 2),
    "product_height_cm" DECIMAL(10, 2),
    "product_width_cm" DECIMAL(10, 2)
);

CREATE TABLE IF NOT EXISTS "db_online_store"."sellers" (
    "seller_id" CHAR(32) PRIMARY KEY,
    "seller_zip_code_prefix" VARCHAR(20),
    "seller_city" VARCHAR(100),
    "seller_state" CHAR(4)
);

CREATE TABLE IF NOT EXISTS "db_online_store"."customers" (
    "customer_id" CHAR(32) PRIMARY KEY,
    "customer_unique_id" CHAR(32) NOT NULL,
    "customer_zip_code_prefix" VARCHAR(20),
    "customer_city" VARCHAR(100),
    "customer_state" VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS "db_online_store"."orders" (
    "order_id" CHAR(32) PRIMARY KEY,
    "customer_id" CHAR(32) NOT NULL,
    "order_status" VARCHAR(20),
    "order_purchase_timestamp" TIMESTAMP,
    "order_approved_at" TIMESTAMP,
    "order_delivered_carrier_date" TIMESTAMP,
    "order_delivered_customer_date" TIMESTAMP,
    "order_estimated_delivery_date" TIMESTAMP,
    FOREIGN KEY ("customer_id") REFERENCES "db_online_store"."customers"("customer_id")
);

CREATE TABLE IF NOT EXISTS "db_online_store"."order_reviews" (
    "review_id" CHAR(32) PRIMARY KEY,
    "order_id" CHAR(32) NOT NULL,
    "review_score" INT,
    "review_comment_title" VARCHAR(255),
    "review_comment_message" TEXT,
    "review_creation_date" TIMESTAMP,
    "review_answer_timestamp" TIMESTAMP,
    FOREIGN KEY ("order_id") REFERENCES "db_online_store"."orders"("order_id")
);

CREATE TABLE IF NOT EXISTS "db_online_store"."order_payments" (
    "order_id" CHAR(32) PRIMARY KEY NOT NULL,
    "payment_sequential" INT,
    "payment_type" VARCHAR(50),
    "payment_installments" INT,
    "payment_value" DECIMAL(10, 2),
    FOREIGN KEY ("order_id") REFERENCES "db_online_store"."orders"("order_id")
);

CREATE TABLE IF NOT EXISTS "db_online_store"."order_items" (
    "order_item_id" VARCHAR(255) NOT NULL,
    "order_id" CHAR(32) NOT NULL,
    "product_id" CHAR(32) NOT NULL,
    "seller_id" CHAR(32) NOT NULL,
    "shipping_limit_date" TIMESTAMP,
    "price" DECIMAL(10, 2),
    "freight_value" DECIMAL(10, 2),
    FOREIGN KEY ("product_id") REFERENCES "db_online_store"."products"("product_id"),
    FOREIGN KEY ("seller_id") REFERENCES "db_online_store"."sellers"("seller_id")
);

