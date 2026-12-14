
import psycopg2
from psycopg2.extras import execute_values
from config import DB_CONFIG

def conectar():
  return psycopg2.connect(**DB_CONFIG)

def executar_sql(query, params=None):
  with conectar() as conn:
    with conn.cursor() as cur:
      cur.execute(query, params)
    conn.commit()

def inserir_em_lote(tabela, colunas, dados):
  if not dados:
    return
  colunas_format = ", ".join(colunas)
  query = f'INSERT INTO {tabela} ({colunas_format}) VALUES %s'
  with conectar() as conn:
    with conn.cursor() as cur:
      execute_values(cur,query, dados)
    conn.commit()
