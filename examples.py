"""
Ejemplos de uso del AAFM Scraper
"""

import logging
from aafm_scraper import (
    consultar_valores_cuota,
    consultar_valores_cuota_fechas_especificas,
    extraer_administradoras,
    extraer_categorias_afm,
    setup_logging,
    get_logger,
)

# Configurar logging (opcional - se configura automáticamente)
setup_logging()
logger = get_logger(__name__)

logger.info("Iniciando ejemplos de AAFM Scraper")

# Ejemplo 1: Obtener listado de administradoras
print("=" * 50)
print("EJEMPLO 1: Obtener listado de administradoras")
print("=" * 50)
try:
    administradoras = extraer_administradoras()
    print(administradoras)
    logger.info(f"Se extrajeron {len(administradoras)} administradoras")
except Exception as e:
    logger.error(f"Error al extraer administradoras: {e}")
print()

# Ejemplo 2: Obtener listado de categorías
print("=" * 50)
print("EJEMPLO 2: Obtener listado de categorías AFM")
print("=" * 50)
try:
    categorias = extraer_categorias_afm()
    print(categorias)
    logger.info(f"Se extrajeron {len(categorias)} categorías")
except Exception as e:
    logger.error(f"Error al extraer categorías: {e}")
print()

# Ejemplo 3: Descargar valores cuota para un rango de fechas
print("=" * 50)
print("EJEMPLO 3: Descargar valores cuota (rango de fechas)")
print("=" * 50)
print("Descomenta el código para ejecutar (considera que toma tiempo)")
# df = consultar_valores_cuota(
#     fecha_inicio="2025-09-15",
#     fecha_fin="2025-09-20"
# )
# print(df.head())
print()

# Ejemplo 4: Descargar para fechas específicas
print("=" * 50)
print("EJEMPLO 4: Descargar para fechas específicas")
print("=" * 50)
print("Descomenta el código para ejecutar")
# df = consultar_valores_cuota_fechas_especificas(
#     lista_fechas=["2025-09-17", "2025-09-18"]
# )
# print(df.head())
print()

# Ejemplo 5: Usando logging personalizado
print("=" * 50)
print("EJEMPLO 5: Configurar logging personalizado")
print("=" * 50)
logger.debug("Mensaje de debug")
logger.info("Información importante")
logger.warning("Advertencia")
logger.critical("Error crítico")
print("Logs guardados en: logs/aafm_scraper.log")

logger.info("Ejemplos completados")

