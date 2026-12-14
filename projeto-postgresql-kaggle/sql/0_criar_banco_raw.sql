
DROP TABLE IF EXISTS raw_sales, raw_items, raw_categories, raw_shops CASCADE;

CREATE TABLE raw_shops (
    shop_name TEXT,
    shop_id TEXT
);

CREATE TABLE raw_categories (
    item_category_name TEXT,
    item_category_id TEXT
);

CREATE TABLE raw_items (
    item_name TEXT,
    item_id TEXT,
    item_category_id TEXT
);

CREATE TABLE raw_sales (
    date TEXT,
    date_block_num TEXT,
    shop_id TEXT,
    item_id TEXT,
    item_price TEXT,
    item_cnt_day TEXT
);
