import logging

def get_logger(name: str):
    """
    Configura o logger para registrar mensagens de log em um arquivo.
    O logger é configurado para registrar mensagens de nível INFO e superior.
    O formato das mensagens de log inclui a data, hora, nível de log e mensagem.
    """
    
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        handler = logging.FileHandler('etl_process.log', encoding='utf-8')
        
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    
    return logger