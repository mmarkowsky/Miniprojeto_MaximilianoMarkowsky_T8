
import importlib
from banco import inserir_em_lote

#Criação de essa variavel para conseguir utilizar o metodo trasnformar_raw
transformar_mod = importlib.import_module("2_transformar")
transformar_raw = transformar_mod.transformar_raw

def inserir_silver():
    df_shops, df_cat, df_items, df_sales = transformar_raw()

    # Silver Shops
    inserir_em_lote("silver_shops", ["shop_id", "shop_name"], list(df_shops[["shop_id", "shop_name"]].itertuples(index=False, name=None)))
    print(f"silver_shops: {len(df_shops)} registros carregados.")

    # Silver Categories
    inserir_em_lote("silver_categories", ["item_category_id", "item_category_name"], list(df_cat[["item_category_id", "item_category_name"]].itertuples(index=False, name=None)))
    print(f"silver_categories: {len(df_cat)} registros carregados..")

    # Silver Items
    inserir_em_lote("silver_items", ["item_id", "item_name", "item_category_id"], list(df_items[["item_id", "item_name", "item_category_id"]].itertuples(index=False, name=None)))
    print(f"silver_items: {len(df_items)} registros carregados..")

    # Silver Sales
    cols_sales = ["date_sale", "date_block_num", "shop_id", "item_id", "item_price", "item_cnt_day", "amount_sale"]
    dados_sales = list(df_sales[cols_sales].itertuples(index=False, name=None))

    for i in range(0, len(dados_sales), 50000):
        inserir_em_lote("silver_sales", cols_sales, dados_sales[i:i+50000])

    print(f"silver_sales: {len(df_sales)} registros carregados.")

if __name__ == "__main__":
  inserir_silver()
