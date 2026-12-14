
DROP TABLE IF EXISTS silver_sales, silver_items, silver_categories, silver_shops CASCADE;

CREATE TABLE silver_shops (
    shop_id INTEGER PRIMARY KEY NOT NULL,
    shop_name VARCHAR(255) NOT NULL UNIQUE
);

CREATE TABLE silver_categories (
    item_category_id INTEGER PRIMARY KEY NOT NULL,
    item_category_name VARCHAR(255) NOT NULL UNIQUE
);

CREATE TABLE silver_items (
    item_id INTEGER PRIMARY KEY NOT NULL,
    item_name VARCHAR(255) NOT NULL,
    item_category_id INTEGER NOT NULL REFERENCES silver_categories(item_category_id)
);

CREATE TABLE silver_sales (
    id_sale BIGSERIAL PRIMARY KEY,
    date_sale DATE NOT NULL,
    date_block_num INTEGER NOT NULL CHECK (date_block_num BETWEEN 0 AND 11),
    shop_id INTEGER NOT NULL REFERENCES silver_shops(shop_id),
    item_id INTEGER NOT NULL REFERENCES silver_items(item_id),
    item_price NUMERIC(12,2) NOT NULL CHECK (item_price >= 0),
    item_cnt_day NUMERIC(10,3) NOT NULL,
    amount_sale NUMERIC(14,2) NOT NULL
);
