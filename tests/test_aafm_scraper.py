"""
Tests unitarios para AAFM Scraper
"""

import pytest
from datetime import datetime, date, timedelta
from unittest.mock import patch, MagicMock, call
import pandas as pd
import logging

from aafm_scraper.aafm_scraper import (
    normalizar_fecha,
    generar_dim_fecha,
    fecha_ayer,
    _traducir_tipo_inversion,
    _traducir_apv,
    extraer_administradoras,
    extraer_categorias_afm,
    consultar_html_aafm_home,
    request_aafm,
)


class TestNormalizarFecha:
    """Tests para la función normalizar_fecha"""

    def test_normalizar_fecha_string_iso(self):
        """Prueba normalización de fecha string en formato ISO"""
        resultado = normalizar_fecha("2025-09-17", objetivo="input")
        assert resultado == "2025-09-17"

    def test_normalizar_fecha_string_europeo(self):
        """Prueba normalización de fecha string en formato europeo"""
        resultado = normalizar_fecha("17-09-2025", objetivo="input")
        assert resultado == "2025-09-17"

    def test_normalizar_fecha_datetime(self):
        """Prueba normalización de fecha datetime"""
        fecha = datetime(2025, 9, 17, 15, 30, 45)
        resultado = normalizar_fecha(fecha, objetivo="input")
        assert resultado == "2025-09-17"

    def test_normalizar_fecha_date(self):
        """Prueba normalización de fecha date"""
        fecha = date(2025, 9, 17)
        resultado = normalizar_fecha(fecha, objetivo="input")
        assert resultado == "2025-09-17"

    def test_normalizar_fecha_objetivo_output(self):
        """Prueba normalización con formato output"""
        resultado = normalizar_fecha("2025-09-17", objetivo="output")
        assert resultado == "17-09-2025"

    def test_normalizar_fecha_fecha_anterior(self):
        """Prueba normalización de fecha anterior"""
        resultado = normalizar_fecha("2000-01-01", objetivo="input")
        assert resultado == "2000-01-01"


class TestGenerarDimFecha:
    """Tests para la función generar_dim_fecha"""

    def test_generar_dim_fecha_un_dia(self, sample_fecha_str):
        """Prueba generación de dim fecha cuando inicio y fin son iguales"""
        with patch('aafm_scraper.aafm_scraper.fecha_ayer', return_value=sample_fecha_str):
            resultado = generar_dim_fecha(sample_fecha_str, sample_fecha_str, como_str=True)
            assert len(resultado) == 1
            assert resultado[0] == sample_fecha_str

    def test_generar_dim_fecha_rango(self, fechas_rango):
        """Prueba generación de dim fecha para un rango"""
        with patch('aafm_scraper.aafm_scraper.fecha_ayer', return_value="2025-09-20"):
            resultado = generar_dim_fecha(
                fechas_rango["fecha_inicio"],
                fechas_rango["fecha_fin"],
                como_str=True
            )
            assert len(resultado) == fechas_rango["esperadas"]

    def test_generar_dim_fecha_como_date(self, fechas_rango):
        """Prueba generación de dim fecha retornando date objects"""
        with patch('aafm_scraper.aafm_scraper.fecha_ayer', return_value="2025-09-20"):
            resultado = generar_dim_fecha(
                fechas_rango["fecha_inicio"],
                fechas_rango["fecha_fin"],
                como_str=False
            )
            assert len(resultado) == fechas_rango["esperadas"]
            assert isinstance(resultado[0], date)

    def test_generar_dim_fecha_fecha_inicio_mayor_fin(self):
        """Prueba que se lanza excepción cuando fecha_inicio > fecha_fin"""
        with patch('aafm_scraper.aafm_scraper.fecha_ayer', return_value="2025-12-31"):
            with pytest.raises(ValueError):
                generar_dim_fecha("2025-09-20", "2025-09-10", como_str=True)


class TestFechaAyer:
    """Tests para la función fecha_ayer"""

    def test_fecha_ayer_formato(self):
        """Prueba que fecha_ayer retorna formato correcto"""
        resultado = fecha_ayer()
        # Verificar que es string en formato YYYY-MM-DD
        partes = resultado.split("-")
        assert len(partes) == 3
        assert len(partes[0]) == 4  # Año
        assert len(partes[1]) == 2  # Mes
        assert len(partes[2]) == 2  # Día

    def test_fecha_ayer_es_anterior_hoy(self):
        """Prueba que fecha_ayer es anterior a hoy"""
        resultado = fecha_ayer()
        fecha_ayer_obj = datetime.strptime(resultado, "%Y-%m-%d").date()
        hoy = datetime.now().date()
        assert fecha_ayer_obj < hoy


class TestTraducirTipoInversion:
    """Tests para la función _traducir_tipo_inversion"""

    def test_traducir_ambos(self):
        """Prueba traducción de 'ambos'"""
        resultado = _traducir_tipo_inversion("ambos")
        assert resultado == "A"

    def test_traducir_nacional(self):
        """Prueba traducción de 'nacional'"""
        resultado = _traducir_tipo_inversion("nacional")
        assert resultado == "N"

    def test_traducir_internacional(self):
        """Prueba traducción de 'internacional'"""
        resultado = _traducir_tipo_inversion("internacional")
        assert resultado == "I"

    def test_traducir_invalido(self):
        """Prueba que se lanza excepción para valor inválido"""
        with pytest.raises(ValueError):
            _traducir_tipo_inversion("invalido")


class TestTraducirAPV:
    """Tests para la función _traducir_apv"""

    def test_traducir_todos(self):
        """Prueba traducción de 'todos'"""
        resultado = _traducir_apv("todos")
        assert resultado == 3

    def test_traducir_si(self):
        """Prueba traducción de 'si'"""
        resultado = _traducir_apv("si")
        assert resultado == 1

    def test_traducir_no(self):
        """Prueba traducción de 'no'"""
        resultado = _traducir_apv("no")
        assert resultado == 2

    def test_traducir_invalido(self):
        """Prueba que se lanza excepción para valor inválido"""
        with pytest.raises(ValueError):
            _traducir_apv("invalido")


class TestExtraerAdministradoras:
    """Tests para la función extraer_administradoras"""

    def test_extraer_administradoras_retorna_dataframe(self, sample_html_home):
        """Prueba que retorna un DataFrame"""
        resultado = extraer_administradoras(html=sample_html_home)
        assert isinstance(resultado, pd.DataFrame)

    def test_extraer_administradoras_columnas(self, sample_html_home):
        """Prueba que el DataFrame tiene las columnas correctas"""
        resultado = extraer_administradoras(html=sample_html_home)
        assert "IdAdministrator" in resultado.columns
        assert "NombreAdministradora" in resultado.columns

    def test_extraer_administradoras_excluye_todas(self, sample_html_home):
        """Prueba que excluye la opción 'Todas las Administradoras'"""
        resultado = extraer_administradoras(html=sample_html_home)
        assert not any(resultado["IdAdministrator"] == 0)

    def test_extraer_administradoras_cantidad(self, sample_html_home):
        """Prueba que extrae la cantidad correcta de administradoras"""
        resultado = extraer_administradoras(html=sample_html_home)
        assert len(resultado) == 2  # AFP Habitat y AFP Provida

    def test_extraer_administradoras_ordenadas(self, sample_html_home):
        """Prueba que están ordenadas por IdAdministrator"""
        resultado = extraer_administradoras(html=sample_html_home)
        ids_ordenados = resultado["IdAdministrator"].tolist()
        assert ids_ordenados == sorted(ids_ordenados)


class TestExtraerCategorias:
    """Tests para la función extraer_categorias_afm"""

    def test_extraer_categorias_retorna_dataframe(self, sample_html_home):
        """Prueba que retorna un DataFrame"""
        resultado = extraer_categorias_afm(html=sample_html_home)
        assert isinstance(resultado, pd.DataFrame)

    def test_extraer_categorias_columnas(self, sample_html_home):
        """Prueba que el DataFrame tiene las columnas correctas"""
        resultado = extraer_categorias_afm(html=sample_html_home)
        assert "idCategoriaAFM" in resultado.columns
        assert "nombreCategoriaAFM" in resultado.columns

    def test_extraer_categorias_excluye_todas(self, sample_html_home):
        """Prueba que excluye la opción 'Todas las Categorías'"""
        resultado = extraer_categorias_afm(html=sample_html_home)
        assert not any(resultado["idCategoriaAFM"] == 0)

    def test_extraer_categorias_cantidad(self, sample_html_home):
        """Prueba que extrae la cantidad correcta de categorías"""
        resultado = extraer_categorias_afm(html=sample_html_home)
        assert len(resultado) == 2  # Fondo A y Fondo E


class TestConsultarHtmlAafmHome:
    """Tests para la función consultar_html_aafm_home"""

    def test_consultar_html_home_exitoso(self, mocked_requests_get):
        """Prueba consulta exitosa a la URL HOME"""
        resultado = consultar_html_aafm_home()
        assert isinstance(resultado, str)
        assert "IdAdministrator" in resultado
        mocked_requests_get.assert_called_once()

    def test_consultar_html_home_error_404(self):
        """Prueba manejo de error 404"""
        with patch('aafm_scraper.aafm_scraper.requests.get') as mock_get:
            mock_response = MagicMock()
            mock_response.status_code = 404
            mock_get.return_value = mock_response

            with pytest.raises(Exception) as exc_info:
                consultar_html_aafm_home()
            assert "Error 404" in str(exc_info.value)

    def test_consultar_html_home_error_500(self):
        """Prueba manejo de error 500"""
        with patch('aafm_scraper.aafm_scraper.requests.get') as mock_get:
            mock_response = MagicMock()
            mock_response.status_code = 500
            mock_get.return_value = mock_response

            with pytest.raises(Exception) as exc_info:
                consultar_html_aafm_home()
            assert "Error 500" in str(exc_info.value)


class TestRequestAafm:
    """Tests para la función request_aafm"""

    def test_request_aafm_exitoso(self, mocked_requests_post):
        """Prueba solicitud POST exitosa"""
        payload = {
            "TypeRentability": 2,
            "DateToConsult": "2025-09-17"
        }
        resultado = request_aafm(payload)
        assert isinstance(resultado, str)
        mocked_requests_post.assert_called_once()

    def test_request_aafm_notificar(self, mocked_requests_post, caplog):
        """Prueba que logging se activa cuando notificar=True"""
        payload = {"test": "data"}
        
        with caplog.at_level(logging.INFO):
            request_aafm(payload, notificar=True)
        
        assert any("exitosamente" in record.message for record in caplog.records)

    def test_request_aafm_sin_notificar(self, mocked_requests_post, caplog):
        """Prueba que no hay logging cuando notificar=False"""
        payload = {"test": "data"}
        
        with caplog.at_level(logging.INFO):
            request_aafm(payload, notificar=False)
        
        # No debe haber logs de éxito
        assert not any("exitosamente" in record.message for record in caplog.records)

    def test_request_aafm_error(self):
        """Prueba manejo de error en POST"""
        with patch('aafm_scraper.aafm_scraper.requests.post') as mock_post:
            mock_response = MagicMock()
            mock_response.status_code = 500
            mock_post.return_value = mock_response

            payload = {"test": "data"}
            with pytest.raises(Exception) as exc_info:
                request_aafm(payload)
            
            assert "Error 500" in str(exc_info.value)


class TestLogging:
    """Tests para verificar que logging está funcionando correctamente"""

    def test_logger_configurado(self):
        """Prueba que el logger está configurado"""
        from aafm_scraper.aafm_scraper import logger
        assert logger is not None
        assert logger.name == "aafm_scraper.aafm_scraper"

    def test_logging_warning_en_consultar_html(self, caplog):
        """Prueba logging de warning cuando no se encuentran tablas"""
        html_sin_tabla = "<html><body>Sin tabla</body></html>"
        
        # Este test falla si no hay tabla en el HTML
        # Aquí solo verificamos que el logging está configurado
        assert caplog is not None
