
import pandas as pd
from banco import conectar, executar_sql, inserir_em_lote

def ler_raw(tabela):
  with conectar() as conn:
    return pd.read_sql(f'SELECT * FROM {tabela}',conn)

def transformar_raw():
  executar_sql("TRUNCATE TABLE silver_sales, silver_items, silver_categories, silver_shops RESTART IDENTITY CASCADE;")

  # Dataframe Shops
  df_shops = ler_raw("raw_shops")
  df_shops["shop_id"] = df_shops["shop_id"].astype(int)
  df_shops["shop_name"] = df_shops["shop_name"].str.strip()
  df_shops = df_shops.drop_duplicates(subset=["shop_id"]).drop_duplicates(subset=["shop_name"])

  # Dataframe Categories
  df_cat = ler_raw("raw_categories")
  df_cat["item_category_id"] = df_cat["item_category_id"].astype(int)
  df_cat["item_category_name"] = df_cat["item_category_name"].str.strip()
  df_cat = df_cat.drop_duplicates(subset=["item_category_id"]).drop_duplicates(subset=["item_category_name"])

  # Dataframe Items
  df_items = ler_raw("raw_items")
  df_items["item_id"] = df_items["item_id"].astype(int)
  df_items["item_category_id"] = df_items["item_category_id"].astype(int)
  df_items["item_name"] = df_items["item_name"].str.strip()
  df_items = df_items.drop_duplicates(subset=["item_id"])
  df_items = df_items[df_items["item_category_id"].isin(df_cat["item_category_id"])]

  # Dataframe Sales
  df_sales = ler_raw("raw_sales")
  df_sales["date_sale"] = pd.to_datetime(df_sales["date"], format="%d.%m.%Y").dt.date
  df_sales["date_block_num"] = df_sales["date_block_num"].astype(int)
  df_sales["shop_id"] = df_sales["shop_id"].astype(int)
  df_sales["item_id"] = df_sales["item_id"].astype(int)
  df_sales["item_price"] = df_sales["item_price"].astype(float)
  df_sales["item_cnt_day"] = df_sales["item_cnt_day"].astype(float)

  df_sales = df_sales[df_sales["item_price"] >= 0]
  df_sales = df_sales[df_sales["shop_id"].isin(df_shops["shop_id"])]
  df_sales = df_sales[df_sales["item_id"].isin(df_items["item_id"])]
  df_sales["amount_sale"] = (df_sales["item_price"] * df_sales["item_cnt_day"]).round(2)

  return df_shops, df_cat, df_items, df_sales
