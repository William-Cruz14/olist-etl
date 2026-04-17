from unidecode import unidecode
from script.utils.logger import get_logger

logger = get_logger("standardizing_name_city-script")

def standard_names(dataframe, columns: list):
    """
    Normaliza uma coluna removendo acentos e espaços desnecessários
    Args:
        dataframe [pandas.DataFrame]: O DataFrame que contém a coluna com os dados a ser formatados
        columns [list]: A lista das colunas que será normalizada.
    Returns:
        pandas.DataFrame: o DataFrame com a coluna de nomes normalizados. 
    """
    
    try:
        
        for column in columns:
            if column not in dataframe.columns:
                logger.error(f"A coluna '{column}' não existe no DataFrame.")
                raise
            
            logger.info(f"Normalizando a coluna '{column}' removendo acentos e espaços desnecessários.")

            dataframe[column] = dataframe[column].apply(
                lambda x: unidecode(x).strip() if isinstance(x, str) else x
            )
        
        return dataframe
    except Exception as e:
        logger.error(f"Erro ao normalizar nomes: {e}")
        raise