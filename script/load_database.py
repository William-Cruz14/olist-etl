from decouple import config
from sqlalchemy import create_engine

from script.utils.logger import get_logger

logger = get_logger("load_database-script")

def load_dataframe(name_table: str, dataframe):
    schema = "db_online_store"
    engine = create_engine(config("BASEPOSTGRESQL_URL"))
    
    try:
        dataframe.to_sql(name_table, con=engine, schema=schema, if_exists="append", index=False)
        logger.info(f"Dataframe '{name_table}' carregado no banco de dados com sucesso.")
    except Exception as e:
        logger.error(f"Erro ao carregar dataframe '{name_table}': {e}")
        raise
    finally:
        engine.dispose()