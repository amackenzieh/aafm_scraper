# Guía de Desarrollo - AAFM Scraper

Esta guía está diseñada para desarrolladores que quieran contribuir al proyecto AAFM Scraper.

## Configuración del Ambiente de Desarrollo

### 1. Requisitos previos

- Python 3.7 o superior
- Git
- pip o conda

### 2. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/aafm_scraper.git
cd aafm_scraper
```

### 3. Crear un ambiente virtual

#### Con venv (recomendado)
```bash
python -m venv venv

# En Windows
venv\Scripts\activate

# En macOS/Linux
source venv/bin/activate
```

#### Con conda
```bash
conda create -n aafm_scraper python=3.11
conda activate aafm_scraper
```

### 4. Instalar dependencias de desarrollo

```bash
pip install -r requirements-dev.txt
```

### 5. Instalar el paquete en modo editable

```bash
# Esto permite que cualquier cambio en el código se refleje inmediatamente
pip install -e .
```

## Estructura del Proyecto

```
aafm_scraper/
├── aafm_scraper/              # Paquete principal
│   ├── __init__.py            # Inicializador del paquete
│   ├── aafm_scraper.py        # Código principal
│   └── logging_config.py       # Configuración de logging
├── tests/                      # Tests unitarios
│   ├── __init__.py
│   ├── conftest.py            # Fixtures de pytest
│   └── test_aafm_scraper.py   # Tests principales
├── examples.py                # Ejemplos de uso
├── setup.py                   # Configuración de instalación
├── pytest.ini                 # Configuración de pytest
├── tox.ini                    # Configuración de tox
├── requirements.txt           # Dependencias de producción
├── requirements-dev.txt       # Dependencias de desarrollo
├── README.md                  # Documentación principal
├── TESTING.md                 # Guía de testing
├── DEVELOPMENT.md             # Esta guía
└── LICENSE                    # Licencia MIT
```

## Workflow de desarrollo

### 1. Crear una rama para tu feature

```bash
git checkout -b feature/nombre-de-tu-feature
```

### 2. Hacer cambios

- Modifica el código
- Agrega o actualiza tests
- Verifica que los tests pasen

### 3. Ejecutar tests localmente

```bash
# Tests rápidos
pytest

# Con cobertura
pytest --cov=aafm_scraper

# Tests específicos
pytest tests/test_aafm_scraper.py::TestNormalizarFecha
```

### 4. Verificar calidad del código

```bash
# Lint con pylint
pylint aafm_scraper

# Formato con black
black aafm_scraper tests

# Verificar estilo con flake8
flake8 aafm_scraper tests

# Ordenar imports con isort
isort aafm_scraper tests
```

O ejecutar todo junto:
```bash
tox
```

### 5. Hacer commit y push

```bash
git add .
git commit -m "Descripción clara del cambio"
git push origin feature/nombre-de-tu-feature
```

### 6. Crear Pull Request

- Ve a GitHub
- Abre un PR de tu rama a `main`
- Describe los cambios realizado

## Guía de Código

### Style Guide

Seguimos PEP 8 con las siguientes convenciones adicionales:

- **Indentación**: 4 espacios
- **Línea máxima**: 88 caracteres (regla black)
- **Imports**: Ordenados alfabéticamente con isort

### Docstrings

Todos los módulos, clases y funciones deben tener docstrings:

```python
def extraer_valores_cuota_dia(fecha, id_categoria_afm=0):
    """
    Corta descripción de una línea.
    
    Descripción más larga si es necesaria. Explica parámetros, 
    valores retornados, excepciones.

    Parameters
    ----------
    fecha : str
        Fecha de consulta en formato YYYY-MM-DD
    id_categoria_afm : int, optional
        ID de la categoría AFM (default: 0)

    Returns
    -------
    pd.DataFrame
        DataFrame con valores cuota

    Raises
    ------
    ValueError
        Si fecha está en formato inválido
    """
    pass
```

### Type Hints

Usa type hints donde sea apropiado:

```python
from typing import List, Dict, Optional
import pandas as pd
from datetime import date

def generar_dim_fecha(
    fecha_inicio: str,
    fecha_fin: Optional[str] = None,
    como_str: bool = True
) -> List[str]:
    """Genera lista de fechas."""
    pass
```

### Logging

Usa logging en lugar de print:

```python
import logging

logger = logging.getLogger(__name__)

logger.debug("Mensaje de debug detallado")
logger.info("Información importante")
logger.warning("Se encontró una situación inusual")
logger.error("Error que no detiene el programa")
logger.critical("Error crítico del programa")
```

### Testing

Toda funcionalidad nueva debe incluir tests:

```python
import pytest

class TestNuevaFuncion:
    """Tests para la nueva función"""
    
    def test_caso_exitoso(self):
        """Prueba el caso exitoso"""
        resultado = nueva_funcion("input")
        assert resultado == "expected"
    
    def test_manejo_excepciones(self):
        """Prueba que se lanza excepción esperada"""
        with pytest.raises(ValueError):
            nueva_funcion("input_inválido")
    
    @pytest.mark.slow
    def test_operacion_lenta(self):
        """Prueba de operación que toma tiempo"""
        pass
```

## Buenas prácticas

### Commits

- Usa mensajes descriptivos
- Un cambio lógico por commit
- Usa imperativo: "Agrega feature" en lugar de "Agregué feature"

Ejemplos:
```bash
git commit -m "Agrega función para validar fechas"
git commit -m "Corrige bug en extraer_administradoras"
git commit -m "Mejora logging en request_aafm"
```

### Ramas

- `main`: Rama principal (solo PRs)
- `develop`: Rama de desarrollo (si existe)
- `feature/*`: Nuevas características
- `fix/*`: Corrección de bugs
- `docs/*`: Cambios a documentación

### Pull Requests

- Describe qué cambios hace
- Referencia issues relacionados (#123)
- Mantén PRs pequeños y enfocados
- Asegúrate que pases todos los tests

## Troubleshooting

### Error: ImportError
```bash
# Reinstala el paquete en modo editable
pip install -e .
```

### Tests fallan después de cambios
```bash
# Reinstala dependencias
pip install -r requirements-dev.txt
```

### tox no funciona
```bash
# Instala tox
pip install tox

# Crea ambientes
tox -e py311

# Lista ambientes
tox -l
```

### Black y otros formatters tienen conflictos
```bash
# Dale prioridad a black
pip install -e . --force-reinstall --no-deps
```

## Recursos útiles

- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [pytest Documentation](https://docs.pytest.org/)
- [Black Code Formatter](https://black.readthedocs.io/)
- [Python Logging](https://docs.python.org/3/library/logging.html)

## Contacto

Si tienes preguntas, abre un issue o contacta a los mantenedores.
