from script.utils.logger import get_logger

logger = get_logger("rename_columns-script")

def renamed_columns(dataframe, columns_map: dict):
    """"
    Renomeia as colunas de um DataFrame de acordo com o dicionário de mapeamento fornecido.
    Args:
        dataframe [pd.DataFrame]: O DataFrame cujas colunas serão renomeadas.
        columns_map [dict]: Um dicionário onde as chaves são os nomes originais das colunas e os valores são os novos nomes.
    """
    
    try:
        if not isinstance(columns_map, dict):
            logger.error("O parâmetro columns_map deve ser um dicionário.")
            raise
        
        dataframe = dataframe.rename(columns=columns_map)
        logger.info("Colunas renomeadas com sucesso.")
        
        return dataframe
    
    except Exception as e:
        logger.error(f"Erro ao renomear colunas: {e}")
        raise