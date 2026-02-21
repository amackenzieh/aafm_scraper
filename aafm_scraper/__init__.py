"""
AAFM Scraper - Descargador de valores cuota desde AAFM
"""

from .logging_config import setup_logging, get_logger
from .aafm_scraper import (
    consultar_valores_cuota,
    consultar_valores_cuota_fechas_especificas,
    extraer_administradoras,
    extraer_categorias_afm,
    extraer_valores_cuota_dia,
    generar_dim_fecha,
    normalizar_fecha,
    get_administradoras,
    get_categorias,
)

__version__ = "1.0.0"
__author__ = "Alexander Mackenzie"
__description__ = "Scraper para descargar valores cuota de fondos mutuos desde AAFM"

# Configurar logging
setup_logging()

__all__ = [
    "consultar_valores_cuota",
    "consultar_valores_cuota_fechas_especificas",
    "extraer_administradoras",
    "extraer_categorias_afm",
    "extraer_valores_cuota_dia",
    "generar_dim_fecha",
    "normalizar_fecha",
    "get_administradoras",
    "get_categorias",
    "setup_logging",
    "get_logger",
]

