import pandas as pd
from pathlib import Path
from script.utils.logger import get_logger

logger = get_logger("load_dataset-script")

def load_dataset(dataset_path: str, dtype: dict = None):
    """
    Carrega um dataset no formato CSV a partir do caminho especificado.
    
    Args:
        dataset_path [str]: O caminho para o arquivo do dataset.
        dtype [dict]: Um dicionário com os tipos de dados para as colunas do dataset.

    Returns:
        pd.DataFrame: O dataset carregado.
    """
    
    try:
        if not Path(dataset_path).is_file():
            logger.error(f"O arquivo {dataset_path} não foi encontrado.")   
            raise
        
        logger.info(f"Carregando o dataset a partir do caminho: {dataset_path}")
        if dtype:
            dataset = pd.read_csv(dataset_path, dtype=dtype)
        else:
            dataset = pd.read_csv(dataset_path)
        return dataset
    
    except Exception as e:
        logger.error(f"Erro ao carregar o dataset: {e}")
        raise