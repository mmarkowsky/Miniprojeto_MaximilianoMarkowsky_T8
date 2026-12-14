# Pipeline de vendas do Kaggle com PostgreSQL

## Problema de negócio e objetivo

O projeto organiza os dados de vendas de uma varejista para identificar lojas, produtos, categorias e períodos de maior desempenho, além de observar devoluções. O pipeline prepara os dados para responder perguntas de negócio; ele não treina um modelo de previsão.

## Fonte e escopo

- **Fonte:** competição [Kaggle Predict Future Sales](https://www.kaggle.com/competitions/competitive-data-science-predict-future-sales).
- **Escopo:** `date_block_num` de 0 a 11, correspondentes aos 12 primeiros meses do conjunto.

## Arquitetura

- **Raw:** arquivos originais do Kaggle e tabelas de estágio com valores textuais.
- **Silver:** dados tipados e tratados, com lojas, categorias, itens e vendas.
- **Gold:** agregações de desempenho por loja e categoria, usadas nas consultas e gráficos do notebook.

```text
                 ARQUIVOS CSV DO KAGGLE
                           |
                           v
       RAW: raw_shops, raw_categories, raw_items, raw_sales
                           |
                    limpeza e tipagem
                           v
                         SILVER
   silver_categories (1) ---> (N) silver_items
   silver_shops      (1) ------------> (N) silver_sales
   silver_items      (1) ------------> (N) silver_sales
                           |
                       agregações
                           v
                         GOLD
   gold_desempenho_lojas + vw_gold_categorias
                           |
                           v
               Notebook: análises e gráficos
```

As setas com `1` e `N` representam relações um-para-muitos. A camada Gold é criada no notebook a partir da Silver.

## Configuração

Pré-requisitos: Python 3, PostgreSQL e acesso à competição no Kaggle (aceite as regras da competição na página do Kaggle).

Na raiz desta pasta, crie e ative um ambiente virtual e instale as dependências:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz do projeto:

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=vendas_varejo
DB_USER=postgres
DB_PASSWORD=sua_senha
KAGGLE_API_TOKEN=seu_token_kaggle
```

Gere um token de API nas configurações da sua conta Kaggle e mantenha-o em segredo. O `.env` é ignorado pelo Git; não publique suas credenciais. O `python-dotenv` carrega as variáveis para os scripts.

Crie o banco PostgreSQL `vendas_varejo` (por exemplo, com `createdb -h localhost -p 5432 -U postgres vendas_varejo`) e ajuste os valores do `.env` se usar outra configuração.

## Execução

Execute os comandos a partir da raiz de `projeto-postgresql-kaggle`, com o ambiente virtual ativado.

1. Criar as tabelas Raw. No projeto, o arquivo correspondente ao `0_criar_banco.sql` citado é `sql/0_criar_banco_raw.sql`:

   ```bash
   psql -h localhost -p 5432 -U postgres -d vendas_varejo -f sql/0_criar_banco_raw.sql
   ```

2. Baixar os dados da competição e carregá-los nas tabelas Raw:

   ```bash
   python src/1_extrair.py
   ```

3. Criar as tabelas Silver:

   ```bash
   psql -h localhost -p 5432 -U postgres -d vendas_varejo -f sql/3_criar_banco_silver.sql
   ```

4. `src/2_transformar.py` contém a função que converte e limpa os dados Raw. Ela é chamada por `src/4_inserir_silver.py`; executá-la isoladamente não persiste dados. Transformar e carregar a Silver:

   ```bash
   python src/4_inserir_silver.py
   ```

5. Abrir o notebook de análise. O arquivo real é `notebook/Modulo_1_Semana_13_MaximilianoMarkowsky_T8.ipynb` (não há um arquivo chamado `3_analise.ipynb`):

   ```bash
   PYTHONPATH=src jupyter lab notebook/Modulo_1_Semana_13_MaximilianoMarkowsky_T8.ipynb
   ```

   Com as tabelas Silver carregadas, execute a célula SQL que cria `gold_desempenho_lojas` e `vw_gold_categorias` e, em seguida, as células de perguntas e gráficos. As células iniciais de instalação/autenticação do Colab e as células `%%writefile` são específicas daquele ambiente; não são necessárias para executar o pipeline localmente.

> Os scripts e o notebook devem ser executados a partir da raiz do projeto, pois usam caminhos relativos.

## Perguntas respondidas e principais insights

O notebook responde:

1. **Quais lojas tiveram maior receita líquida?** As cinco primeiras incluem três lojas de Moscou e uma de Khimki; a loja Москва ТЦ "Семеновский" lidera, com aproximadamente 87,8 milhões.
2. **Quais itens tiveram maior quantidade líquida vendida?** A sacola promocional da loja lidera com 63.748 unidades; os outros nove itens do top 10 são jogos.
3. **Qual mês teve maior receita líquida?** Dezembro de 2013 (bloco 11), com aproximadamente 207,6 milhões.
4. **Quais categorias tiveram maior receita?** Jogos de PS3 lideram, seguidos por jogos de PC e Xbox 360.
5. **Qual loja vendeu mais itens distintos?** Химки ТЦ "Мега", com 10.428 itens distintos.
6. **Quais categorias tiveram mais devoluções?** Jogos de PC lideram (442 unidades), seguidos por jogos de PS3 (388) e filmes Blu-ray (372).

Em conjunto, os resultados apontam concentração de receita em grandes lojas urbanas, forte desempenho de jogos e aumento expressivo das vendas em dezembro. As devoluções também se concentram em categorias de jogos e filmes.

## Limitações e melhorias futuras

- O recorte cobre somente os blocos 0 a 11; os resultados não descrevem todo o histórico da competição.
- A camada Gold é criada dentro do notebook, não por um script SQL ou etapa independente do pipeline.
- O pipeline não inclui testes automatizados, orquestração, validação abrangente dos dados nem um modelo preditivo.
- Como próximos passos, pode-se externalizar a criação da Gold, adicionar testes e registros de qualidade, automatizar a execução e ampliar o período analisado.
