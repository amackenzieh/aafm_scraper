# AAFM Scraper

Un scraper Python para descargar valores cuota desde la Asociación Gremial de Fondos Mutuos de Chile (AAFM).

## Descripción

AAFM Scraper es una herramienta que permite descargar automáticamente los valores cuota de fondos mutuos clasificados por la AAFM, incluyendo datos de rentabilidad nominal y real en distintos períodos.

## Características

- ✅ Descarga valores cuota de múltiples fondos mutuos
- ✅ Soporta rango de fechas o fechas específicas
- ✅ Filtrado por administradora de fondos
- ✅ Filtrado por categoría AFM
- ✅ Filtrado por tipo de inversión (nacional, internacional, ambos)
- ✅ Filtrado por fondos APV
- ✅ Limpieza y normalización automática de datos
- ✅ Representación flexible de rentabilidades (decimal o porcentual)

## Instalación

### Requisitos previos

- Python 3.7 o superior
- pip

### Pasos de instalación

1. Clona el repositorio:
```bash
git clone https://github.com/tu-usuario/aafm_scraper.git
cd aafm_scraper
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

### Importar el módulo

```python
from aafm_scraper import (
    consultar_valores_cuota,
    consultar_valores_cuota_fechas_especificas,
    extraer_administradoras,
    extraer_categorias_afm
)
```

### Ejemplo 1: Descargar valores cuota para un rango de fechas

```python
# Descargar valores cuota desde el 1 de enero de 2025 hasta el 31 de marzo de 2025
df = consultar_valores_cuota(
    fecha_inicio="2025-01-01",
    fecha_fin="2025-03-31",
    representacion="decimal"
)
```

### Ejemplo 2: Descargar para fechas específicas

```python
# Descargar valores cuota solo para fechas específicas
df = consultar_valores_cuota_fechas_especificas(
    lista_fechas=["2025-01-15", "2025-02-15", "2025-03-15"]
)
```

### Ejemplo 3: Filtrar por administradora

```python
# Primero, obtén las administradoras disponibles
administradoras = extraer_administradoras()
print(administradoras)

# Descarga solo los fondos de una administradora específica (ej: id=1)
df = consultar_valores_cuota(
    fecha_inicio="2025-01-01",
    id_administradora=1
)
```

### Ejemplo 4: Filtrar por categoría AFM

```python
# Obtén las categorías disponibles
categorias = extraer_categorias_afm()
print(categorias)

# Descarga solo fondos de una categoría específica
df = consultar_valores_cuota(
    fecha_inicio="2025-01-01",
    id_categoria_afm=5
)
```

### Parámetros principales

- **fecha_inicio** (str, datetime, date): Fecha inicial (obligatorio)
- **fecha_fin** (str, datetime, date): Fecha final (default: día anterior a hoy)
- **id_administradora** (int): ID de administradora (default: 0 = todas)
- **id_categoria_afm** (int): ID de categoría (default: 0 = todas)
- **tipo_inversion** (str): 'ambos', 'nacional' o 'internacional' (default: 'ambos')
- **apv** (str): 'todos', 'si' o 'no' (default: 'todos')
- **representacion** (str): 'decimal' o 'porcentual' (default: 'decimal')

## Estructura de datos retornados

El DataFrame retornado contiene las siguientes columnas:

- `Administradora`: Nombre de la administradora de fondos
- `Run`: RUT del fondo
- `Fondo`: Nombre del fondo
- `Serie`: Serie del fondo
- `Categoría CMF`: Clasificación CMF
- `Categoría AFM`: Clasificación AFM
- `APV`: Si aplica para APV (Aporte Previsional Voluntario)
- `Valor Cuota (Peso Chileno)`: Valor de la cuota en pesos chilenos
- `Valor Cuota (Moneda Original)`: Valor en moneda de inversión
- `Diaria`: Rentabilidad diaria
- `7 días`: Rentabilidad a 7 días
- `30 días`: Rentabilidad a 30 días
- `3 meses`: Rentabilidad a 3 meses
- `12 meses`: Rentabilidad a 12 meses
- `YTD`: Rentabilidad año hasta la fecha
- `Moneda Original`: Moneda de inversión
- `fecha`: Fecha de consulta

## Notas sobre el rendimiento

- El script considera aproximadamente 7 segundos por cada día consultado
- Para rangos grandes de fechas, la descarga puede tomar un tiempo considerable
- Se incluye una barra de progreso (tqdm) para monitorear el avance

## Manejo de errores

El script captura errores de descarga por fecha individual y continúa con las demás fechas. Un resumen de fechas fallidas se muestra al final de la ejecución.

## Logging

El paquete incluye un sistema de logging configurado automáticamente. Los logs se guardan en:

- **Console**: Nivel INFO y superior
- **Archivo**: `logs/aafm_scraper.log` - Todos los niveles (DEBUG+)
- **Errores**: `logs/aafm_scraper_errors.log` - Solo errores

### Personalizar logging

```python
from aafm_scraper import setup_logging, get_logger

# Configurar logging con defaults
setup_logging()

# Obtener logger para tu módulo
logger = get_logger(__name__)
logger.debug("Mensaje de debug")
logger.info("Mensaje informativo")
logger.warning("Advertencia")
logger.error("Error")
```

## Testing

### Instalar dependencias de prueba

```bash
pip install -r requirements-dev.txt
```

### Ejecutar tests

```bash
# Todos los tests
pytest

# Con reporte de cobertura
pytest --cov=aafm_scraper --cov-report=html

# Solo tests rápidos
pytest -m "not slow"

# Test específico
pytest tests/test_aafm_scraper.py::TestNormalizarFecha
```

Ver [TESTING.md](TESTING.md) para documentación completa de testing.

## Contribuir

Las contribuciones son bienvenidas. Para cambios significativos, abre primero un issue para discutir los cambios propuestos.

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Aviso Legal

Este scraper se proporciona solo con fines educativos. El usuario es responsable de cumplir con los términos de servicio del sitio web de AAFM.

## Autor

Alexander Mackenzie - 2026

## Support

Para reportar issues o sugerencias, abre un issue en el repositorio.
