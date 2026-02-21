# Testing Guide - AAFM Scraper

Guía completa para ejecutar y entender los tests del proyecto AAFM Scraper.

## Instalación de dependencias

### Instalar solo dependencias de producción
```bash
pip install -r requirements.txt
```

### Instalar dependencias de desarrollo (incluyendo testing)
```bash
pip install -r requirements-dev.txt
```

## Ejecutar tests

### Ejecutar todos los tests
```bash
pytest
```

### Ejecutar tests con verbose output
```bash
pytest -v
```

### Ejecutar un archivo de test específico
```bash
pytest tests/test_aafm_scraper.py
```

### Ejecutar una clase de tests
```bash
pytest tests/test_aafm_scraper.py::TestNormalizarFecha
```

### Ejecutar una función de test específica
```bash
pytest tests/test_aafm_scraper.py::TestNormalizarFecha::test_normalizar_fecha_string_iso
```

### Ejecutar tests con cobertura de código
```bash
pytest --cov=aafm_scraper --cov-report=html
```

Esto generará un reporte HTML en `htmlcov/index.html`

### Ejecutar tests y ver reporte de cobertura en terminal
```bash
pytest --cov=aafm_scraper --cov-report=term-missing
```

### Ejecutar solo tests rápidos (excluir tests lentos)
```bash
pytest -m "not slow"
```

### Ejecutar con más detalles de fallos
```bash
pytest -vv --tb=long
```

## Estructura de tests

```
tests/
├── __init__.py           # Hace la carpeta un paquete Python
├── conftest.py           # Fixtures compartidas entre tests
└── test_aafm_scraper.py  # Tests unitarios principales
```

## Fixtures disponibles

Los fixtures están definidos en `tests/conftest.py`:

- **sample_html_home**: HTML de ejemplo de la página home
- **sample_html_table**: HTML de ejemplo con tabla de datos
- **sample_fecha**: Objeto date de ejemplo
- **sample_fecha_str**: String de fecha de ejemplo
- **fechas_rango**: Diccionario con rango de fechas
- **mocked_requests_get**: Mock para requests.get
- **mocked_requests_post**: Mock para requests.post

## Cobertura de tests

Las clases de tests y lo que cubren:

### TestNormalizarFecha
- Normalización de fechas en diferentes formatos
- Conversión entre formatos ISO y europeo
- Validación de tipos de entrada (str, datetime, date)

### TestGenerarDimFecha
- Generación de dimensión de fechas (rango)
- Validación de excepciones para rangos inválidos
- Retorno en formato string o date

### TestFechaAyer
- Formato correcto de fecha retornada
- Verificación que es anterior a hoy

### TestTraducirTipoInversion
- Traducción de valores válidos (ambos, nacional, internacional)
- Manejo de valores inválidos (lanza ValueError)

### TestTraducirAPV
- Traducción de valores válidos (todos, si, no)
- Manejo de valores inválidos (lanza ValueError)

### TestExtraerAdministradoras
- Extracción de DataFrame con administradoras
- Validación de columnas correctas
- Exclusión de "Todas las Administradoras"
- Orden ascendente por ID

### TestExtraerCategorias
- Extracción de DataFrame con categorías
- Validación de columnas correctas
- Exclusión de "Todas las Categorías"

### TestConsultarHtmlAafmHome
- GET exitoso a URL
- Manejo de errores HTTP (404, 500)

### TestRequestAafm
- POST exitoso
- Notificación mediante logging
- Manejo de errores HTTP

### TestLogging
- Verificación que logger está configurado
- Captura de logs en tests

## Escritura de nuevos tests

### Template básico
```python
def test_nueva_funcionalidad():
    """Descripción de qué prueba este test"""
    # Arrange: preparar datos
    datos = {"key": "value"}
    
    # Act: ejecutar función
    resultado = funcion_a_probar(datos)
    
    # Assert: verificar resultado
    assert resultado == esperado
```

### Con fixtures
```python
def test_con_fixture(mocked_requests_get):
    """Test que usa un fixture"""
    resultado = funcion_que_usa_requests()
    assert resultado is not None
    mocked_requests_get.assert_called_once()
```

### Con excepciones
```python
def test_exception():
    """Test que verifica una excepción"""
    with pytest.raises(ValueError):
        funcion_que_lanza_error("valor_inválido")
```

### Con logging
```python
def test_con_logging(caplog):
    """Test que verifica logs"""
    with caplog.at_level(logging.WARNING):
        funcion_que_hace_logging()
    
    assert any("mensaje esperado" in record.message for record in caplog.records)
```

## Markers personalizados

```bash
# Ejecutar solo tests marcados como "unit"
pytest -m unit

# Ejecutar solo tests de integración
pytest -m integration

# Excluir tests lentos
pytest -m "not slow"
```

Para marcar un test:
```python
@pytest.mark.slow
def test_lento():
    """Este test es lento"""
    pass
```

## CI/CD con GitHub Actions (Recomendado)

Crear archivo `.github/workflows/tests.yml`:
```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.8, 3.9, 3.10, 3.11]
    
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: ${{ matrix.python-version }}
    - name: Install dependencies
      run: |
        pip install -r requirements-dev.txt
    - name: Run tests
      run: |
        pytest --cov=aafm_scraper --cov-report=xml
```

## Troubleshooting

### Error: "No module named 'aafm_scraper'"
- Asegúrate de estar en la carpeta raíz del proyecto
- Instala el paquete en modo desarrollo: `pip install -e .`

### Tests fallan con mocks
- Verifica que los paths de los mocks sean correctos
- Usa `unittest.mock` para crear mocks

### Cobertura baja
- Agrega tests para funciones no cubiertas
- Revisa `htmlcov/index.html` para ver cobertura detailed

## Buenas prácticas

1. **Nombres descriptivos**: Los nombres de tests deben describir qué prueban
2. **Un assert por test**: Prefiere un assertion por test (o varios relacionados)
3. **Tests independientes**: No dependan de otros tests
4. **Usa fixtures**: Reutiliza código común con fixtures
5. **Documenta**: Usa docstrings en tests complejos
6. **Mantén tests rápidos**: Usa mocks para operaciones lentas
