# Projeto ETL Python - Olist Dataset

Este projeto executa um pipeline ETL simples especificamente para o dataset Olist. Os dados são extraídos de arquivos CSV do Olist, limpos e transformados com `pandas`, e podem ser salvos como arquivos limpos e/ou carregados em um banco PostgreSQL.

## Estrutura principal

- `etl_visual.ipynb` — notebook com o fluxo ETL completo: extração, transformação e carga
- `data/input/` — dados brutos de entrada em CSV
- `data/output/` — dados limpos gerados pelo pipeline
- `script/` — módulos de suporte da aplicação
  - `load_dataset.py` — carrega CSVs em DataFrames
  - `transform_dataset.py` — aplica tipagem de colunas com `astype`
  - `format_date.py` — converte colunas de data para `datetime`
  - `standardizing_name_city.py` — normaliza texto de cidades com `unidecode`
  - `rename_columns.py` — renomeia colunas com mapeamento
  - `load_database.py` — grava DataFrames em PostgreSQL usando SQLAlchemy
  - `utils/logger.py` — configura logger para `etl_process.log`

## Dependências

As dependências estão listadas em `requirements.txt`. As principais são:

- pandas
- SQLAlchemy
- python-decouple
- unidecode

## Como usar

1. Ative o ambiente Python e instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Abra `etl_visual.ipynb` e execute as células na ordem:
   - carregar datasets
   - transformar e limpar dados
   - salvar arquivos em `data/output/`
   - carregar no banco

## Banco de dados

O módulo `script/load_database.py` usa a variável de ambiente:

- `BASEPOSTGRESQL_URL`

Exemplo de `.env`:

```dotenv
BASEPOSTGRESQL_URL=postgresql+psycopg2://user:senha@localhost:PORT/database
```

Ele grava os dados no schema `db_online_store` usando `DataFrame.to_sql(..., if_exists="append")`.

## Docker

O `Dockerfile` atual está configurado para rodar:

```dockerfile
CMD ["python", "script_etl.py"]
```

Mas não há nenhum arquivo `script_etl.py` no repositório. Para usar Docker corretamente, é necessário:

- criar um script de execução principal (por exemplo `script_etl.py` ou `etl.py`), ou
- atualizar o `CMD` para um script existente

## Observações

- `etl_process.log` armazena os registros de execução
- `data/output/` contém os dados derivados e não precisa ser versionado
- `.env` deve ser mantido local e não comitado, pois contém configurações sensíveis
