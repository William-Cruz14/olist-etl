from script.utils.logger import get_logger

logger = get_logger("transform_dataset-script")

def transform_data(dataframe, schema_dtype: dict):
    """
    Converte uma coluna de data em um formato datetime.
    Args:
        dataframe [pandas.DataFrame]: O DataFrame que contém a coluna de data.
        schema_dtype [dict]: Um dicionário com os nomes das colunas e seus tipos de dados.
        
    Returns:
        pandas.DataFrame: O DataFrame com as colunas de data convertidas.
    """
    
    try:
        logger.info("Convertendo colunas para os tipos de dados especificados.")
        dataframe = dataframe.astype(schema_dtype)
        logger.info("Conversão de tipos de dados concluída com sucesso.")
        return dataframe
    
    except Exception as e:
        logger.error(f"Erro ao converter coluna para datetime: {e}")
        raise