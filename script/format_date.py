import pandas as pd
from script.utils.logger import get_logger

logger = get_logger("format_date-script")

def format_datetime(df, columns: list):
    """
    Converte uma coluna de data em um formato datetime.
    Args:
        df [pandas.DataFrame]: O DataFrame que contém a coluna de data.
        columns [list]: Uma lista com os nomes das colunas de data a serem convertidas.
        
    Returns:
        pandas.DataFrame: O DataFrame com as colunas de data convertidas.
    """
    
    try:
        for column in columns:
            if column not in df.columns:
                logger.error(f"Coluna '{column}' não encontrada no DataFrame.")
                raise
            
            
            logger.info(f"Convertendo a coluna '{column}' para o formato datetime.")
            
            df[column] = pd.to_datetime(df[column], utc=True)
            
            logger.info(f"Coluna '{column}' convertida com sucesso.")
       
        return df
    
    except Exception as e:
        logger.error(f"Erro ao converter coluna para datetime: {e}")
        raise