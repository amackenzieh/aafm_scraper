"""
Configuración y fixtures para tests de AAFM Scraper
"""

import pytest
from datetime import datetime, date, timedelta
from unittest.mock import patch, MagicMock
import logging

# Configurar logging para tests
logging.basicConfig(level=logging.DEBUG)


@pytest.fixture
def sample_html_home():
    """
    HTML de ejemplo para la página home de AAFM.
    """
    return """
    <html>
        <select id="IdAdministrator">
            <option value="0">Todas las Administradoras</option>
            <option value="1">AFP Habitat</option>
            <option value="2">AFP Provida</option>
        </select>
        <select id="IdCategoryAafm">
            <option value="0">Todas las Categorías</option>
            <option value="1">Fondo A (Acciones)</option>
            <option value="5">Fondo E (Estable)</option>
        </select>
    </html>
    """


@pytest.fixture
def sample_html_table():
    """
    HTML de ejemplo con tabla de valores cuota.
    """
    return """
    <html>
        <table>
            <tr>
                <th>Administradora</th>
                <th>Fondo</th>
                <th>Valor Cuota (Peso Chileno)</th>
                <th>Diaria</th>
            </tr>
            <tr>
                <td>AFP Habitat</td>
                <td>Fondo A</td>
                <td>25000.50</td>
                <td>0.52</td>
            </tr>
            <tr>
                <td>AFP Provida</td>
                <td>Fondo E</td>
                <td>15000.25</td>
                <td>0.10</td>
            </tr>
        </table>
    </html>
    """


@pytest.fixture
def sample_fecha():
    """
    Fecha de ejemplo para tests.
    """
    return datetime(2025, 9, 17).date()


@pytest.fixture
def sample_fecha_str():
    """
    Fecha en formato string para tests.
    """
    return "2025-09-17"


@pytest.fixture
def fechas_rango():
    """
    Rango de fechas para tests.
    """
    return {
        "fecha_inicio": "2025-09-15",
        "fecha_fin": "2025-09-17",
        "esperadas": 3  # 15, 16, 17
    }


@pytest.fixture
def mocked_requests_get(sample_html_home):
    """
    Mock para requests.get
    """
    with patch('aafm_scraper.aafm_scraper.requests.get') as mock_get:
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = sample_html_home
        mock_get.return_value = mock_response
        yield mock_get


@pytest.fixture
def mocked_requests_post(sample_html_table):
    """
    Mock para requests.post
    """
    with patch('aafm_scraper.aafm_scraper.requests.post') as mock_post:
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = sample_html_table
        mock_post.return_value = mock_response
        yield mock_post
