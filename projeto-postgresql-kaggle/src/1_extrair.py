
import os
import pandas as pd
import kagglehub
from config import DATE_BLOCK_MAX,RAW_DATA_DIR,TAMANHO_BLOCO
from banco import executar_sql,inserir_em_lote

def baixar_dados():
  print('Baixando arquivo do kaggle')
  caminho = kagglehub.competition_download(
     "competitive-data-science-predict-future-sales",
     output_dir=RAW_DATA_DIR
  )
  return caminho

def carregar_csv_em_lote(caminho_csv, tabela, colunas, filtro_negocio=None):
    executar_sql(f"TRUNCATE TABLE {tabela};")
    total_inserido = 0

    for bloco in pd.read_csv(caminho_csv, dtype=str, chunksize=TAMANHO_BLOCO):
        if filtro_negocio:
            bloco = filtro_negocio(bloco)

        if not bloco.empty:
            dados = list(bloco[colunas].itertuples(index=False, name=None))
            inserir_em_lote(tabela, colunas, dados)
            total_inserido += len(dados)

    print(f"Carregados {total_inserido} registros em {tabela}.")

if __name__ == "__main__":
    pasta = baixar_dados()

    carregar_csv_em_lote(
        os.path.join(pasta, "shops.csv"),
        "raw_shops",
        ["shop_name", "shop_id"]
    )
    carregar_csv_em_lote(
        os.path.join(pasta, "item_categories.csv"),
        "raw_categories",
        ["item_category_name", "item_category_id"]
    )
    carregar_csv_em_lote(
        os.path.join(pasta, "items.csv"),
        "raw_items",
        ["item_name", "item_id", "item_category_id"]
    )

    filtro_vendas = lambda df: df[df["date_block_num"].astype(int) <= DATE_BLOCK_MAX]
    carregar_csv_em_lote(
        os.path.join(pasta, "sales_train.csv"),
        "raw_sales",
        ["date", "date_block_num", "shop_id", "item_id", "item_price", "item_cnt_day"],
        filtro_negocio=filtro_vendas
    )
