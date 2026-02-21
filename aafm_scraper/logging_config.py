"""
Configuración centralizada de logging para AAFM Scraper
"""

import logging
import logging.config
from pathlib import Path

# Crear directorio de logs si no existe
LOG_DIR = Path(__file__).parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Configuración de logging
LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S"
        },
        "detailed": {
            "format": "%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S"
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "INFO",
            "formatter": "standard",
            "stream": "ext://sys.stdout"
        },
        "file": {
            "class": "logging.handlers.RotatingFileHandler",
            "level": "DEBUG",
            "formatter": "detailed",
            "filename": str(LOG_DIR / "aafm_scraper.log"),
            "maxBytes": 10485760,  # 10MB
            "backupCount": 5
        },
        "error_file": {
            "class": "logging.handlers.RotatingFileHandler",
            "level": "ERROR",
            "formatter": "detailed",
            "filename": str(LOG_DIR / "aafm_scraper_errors.log"),
            "maxBytes": 10485760,  # 10MB
            "backupCount": 5
        }
    },
    "loggers": {
        "aafm_scraper": {
            "level": "DEBUG",
            "handlers": ["console", "file", "error_file"]
        },
        "aafm_scraper.aafm_scraper": {
            "level": "DEBUG",
            "handlers": ["console", "file", "error_file"],
            "propagate": False
        }
    },
    "root": {
        "level": "INFO",
        "handlers": ["console"]
    }
}


def setup_logging(config=None):
    """
    Configura logging para la aplicación.
    
    Parameters
    ----------
    config : dict, optional
        Configuración personalizada de logging. Si no se proporciona,
        se usa LOGGING_CONFIG.
    
    Returns
    -------
    logger : logging.Logger
        Logger configurado para el módulo aafm_scraper
    """
    if config is None:
        config = LOGGING_CONFIG
    
    logging.config.dictConfig(config)
    return logging.getLogger("aafm_scraper")


def get_logger(name):
    """
    Obtiene un logger para un módulo específico.
    
    Parameters
    ----------
    name : str
        Nombre del logger (generalmente __name__)
    
    Returns
    -------
    logger : logging.Logger
        Logger configurado
    """
    return logging.getLogger(name)
