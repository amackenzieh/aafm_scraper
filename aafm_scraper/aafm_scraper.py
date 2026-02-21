# -*- coding: utf-8 -*-
"""
Created on Thu Sep 18 09:12:22 2025

@author: amackenzie
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from tqdm import tqdm
from datetime import datetime, timedelta, date
from dateutil import parser
from io import StringIO
import logging

# Configurar logging
logger = logging.getLogger(__name__)

URL_AAFM = "https://estadisticas2.aafm.cl/"


def consultar_html_aafm_home():
    """
    Realiza una solicitud GET a la URL_AAFM. Si se proporciona un payload (dict),
    lo incluye como parámetros en la URL.
    """

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
    }
    response = requests.get(URL_AAFM, headers=headers)

    if response.status_code == 200:
        logger.info(f"Se accedió a {URL_AAFM} exitosamente.")
        return response.text
    else:
        logger.error(f"Error {response.status_code} al acceder a la URL.")
        raise Exception(f"Error {response.status_code} al acceder a la URL.")


def request_aafm(payload, notificar=False):
    """
    Realiza una solicitud POST a la URL_AAFM. Se debe proporcionar un payload (dict) con los parámetros a consultar.
    """
    headers = {
        "Content-Type": "application/json"
    }

    response = requests.post(URL_AAFM, json=payload, headers=headers)

    if response.status_code == 200:
        if notificar:
            logger.info(f"Se accedió a {URL_AAFM} exitosamente.")
        return response.text
    else:
        logger.error(f"Error {response.status_code} al acceder a la URL.")
        raise Exception(f"Error {response.status_code} al acceder a la URL.")


def extraer_administradoras(html=consultar_html_aafm_home()):
    """
    Extrae los valores y nombres de administradoras desde el HTML <select id="IdAdministrator">.
    Retorna un DataFrame con columnas: 'IdAdministrator', 'NombreAdministradora'.
    """
    soup = BeautifulSoup(html, 'html.parser')
    select = soup.find('select', {'id': 'IdAdministrator'})

    if not select:
        raise ValueError(
            "No se encontró el elemento <select> con id='IdAdministrator'.")

    opciones = select.find_all('option')
    data = [
        {
            'IdAdministrator': option.get('value'),
            'NombreAdministradora': option.text.strip()
        }
        for option in opciones
        # Excluye 'Todas las Administradoras'
        if option.get('value') and option.get('value') != '0'
    ]

    data = pd.DataFrame(data)
    data["IdAdministrator"] = data["IdAdministrator"].astype(int)
    data.sort_values("IdAdministrator", inplace=True)

    return data


def get_administradoras():
    """
    Obtiene el DataFrame de administradoras. Utiliza caché automático.
    """
    if not hasattr(get_administradoras, 'cache'):
        get_administradoras.cache = extraer_administradoras()
    return get_administradoras.cache


def extraer_categorias_afm(html=consultar_html_aafm_home()):
    """
    Extrae los valores y nombres de administradoras desde el HTML <select id="IdAdministrator">.
    Retorna un DataFrame con columnas: 'IdAdministrator', 'NombreAdministradora'.
    """
    soup = BeautifulSoup(html, 'html.parser')
    select = soup.find('select', {'id': 'IdCategoryAafm'})

    if not select:
        raise ValueError(
            "No se encontró el elemento <select> con id='IdAdministrator'.")

    opciones = select.find_all('option')
    data = [
        {
            'idCategoriaAFM': option.get('value'),
            'nombreCategoriaAFM': option.text.strip()
        }
        for option in opciones
        # Excluye 'Todas las Categorias'
        if option.get('value') and option.get('value') != '0'
    ]

    data = pd.DataFrame(data)
    data["idCategoriaAFM"] = data["idCategoriaAFM"].astype(int)
    data.sort_values("idCategoriaAFM", inplace=True)

    return data


def get_categorias():
    """
    Obtiene el DataFrame de categorías AFM. Utiliza caché automático.
    """
    if not hasattr(get_categorias, 'cache'):
        get_categorias.cache = extraer_categorias_afm()
    return get_categorias.cache


def fecha_ayer():
    """
    Retorna la fecha de ayer en formato 'YYYY-MM-DD'.
    """
    ayer = datetime.now() - timedelta(days=1)
    return ayer.strftime('%Y-%m-%d')

# FIXME: Revisar fecha


def _traducir_tipo_inversion(tipo_inversion):
    """
    Traduce el tipo de inversión desde texto a ID numérico.
    """
    mapping = {
        "ambos": "A",
        "nacional": "N",
        "internacional": "I"
    }
    if tipo_inversion not in mapping:
        raise ValueError(f"tipo_inversion debe ser uno de {list(mapping.keys())}")
    return mapping[tipo_inversion]


def _traducir_apv(apv):
    """
    Traduce el parámetro APV desde texto a ID numérico.
    """
    mapping = {
        "todos": 3,
        "si": 1,
        "no": 2
    }
    if apv not in mapping:
        raise ValueError(f"apv debe ser uno de {list(mapping.keys())}")
    return mapping[apv]


def normalizar_fecha(fecha_input, objetivo="input"):
    """
    Convierte cualquier formato de fecha (str, datetime, date) al formato 'YYYY-MM-DD'.
    """
    if isinstance(fecha_input, (datetime, date)):
        fecha = fecha_input
    else:
        fecha = parser.parse(str(fecha_input), dayfirst=True)

    if objetivo == "input":
        return fecha.strftime('%Y-%m-%d')
    else:
        return fecha.strftime('%d-%m-%Y')


def depurar_valores_cuota(df_valores_cuota, representacion="decimal"):
    if representacion == "decimal":
        divisor = 1000000
    elif representacion == "porcentual":
        divisor = 10000

    decimal_columns = ["Diaria", "7 días",
                       "30 días", "3 meses", "12 meses", "YTD"]
    valores_cuota_columns = ['Valor Cuota (Peso Chileno)', 'Valor Cuota']

    # Para eliminar MultiIndex innecesario, quitando "Unnameds"
    def flatten_columns(columns):
        new_cols = []
        for col1, col2 in columns:
            if "Unnamed" in str(col2):
                new_cols.append(col1)
            else:
                new_cols.append(f"{col1} {col2}")
        return new_cols

    # Corregimos rentabilidades que vienen sin punto decimal
    def convertir_a_decimal(x):
        try:
            x_str = str(x).strip()
            x_str = x_str.replace('.', '').replace(',', '.')  # Formato europeo
            return float(x_str) / divisor
        except (ValueError, TypeError):
            return None  # o np.nan si prefieres

    df_valores_cuota.loc[:, decimal_columns] = df_valores_cuota.loc[:,
                                                                    decimal_columns].map(convertir_a_decimal)

    # Corregimos valores cuota que vienen en formato str y con formato europeo
    for col in valores_cuota_columns:
        df_valores_cuota.loc[:, col] = (
            df_valores_cuota.loc[:, [col]]
            .map(lambda x: float(str(x).replace('.', '').replace(',', '.')))
        )

    # Aplicar la transformación de columnas
    df_valores_cuota.columns = flatten_columns(df_valores_cuota.columns)

    # Renombrar columnas anómalas
    df_valores_cuota.rename(columns={
        'Unnamed: 20_level_0 Moneda Original': 'Moneda Original',
        'Valor Cuota (Peso Chileno) Valor Cuota (Peso Chileno)': 'Valor Cuota (Peso Chileno)'
    }, inplace=True)

    return df_valores_cuota


def extraer_valores_cuota_dia(fecha=fecha_ayer(),
                              id_categoria_afm=0,
                              id_administradora=0,
                              tipo_inversion="A",
                              apv=3,
                              depurar=True,
                              representacion="decimal"
                              ):

    payload = {
        "TypeRentability": 2,
        "DateToConsult": fecha,
        "ListIdCategoryAafm": id_categoria_afm,
        "ListIdAdministrator": id_administradora,
        "InversionType": tipo_inversion,
        "Apv": apv,
        "PeriodAll": True,
        "PeriodOneDay": True,
        "PeriodSevenDays": True,
        "PeriodThirtyDays": True,
        "PeriodThreeMonths": True,
        "PeriodYear": True,
        "PeriodYTD": True,
        "RentNomSelected": True,
        "RentRealSelected": True
    }

    html_dia = request_aafm(payload=payload)

    soup = BeautifulSoup(html_dia, "html.parser")

    # Buscar todas las tablas
    tables = soup.find_all("table")

    # Si hay tablas, convertir la primera en DataFrame
    if tables:
        html_str = str(tables[0])  # Asegúrate de que sea un string
        df = pd.read_html(StringIO(html_str))[0]
    else:
        logger.warning(
            f"No se encontraron valores cuota para {fecha}. Considera que la disponibilidad de datos puede estar limitada por feriados.")
        return None

    if depurar:
        df_depurado = depurar_valores_cuota(df, representacion=representacion)
        return df_depurado
    else:
        return df


def generar_dim_fecha(fecha_inicio, fecha_fin, formato="%Y-%m-%d", como_str=False):
    """
    Genera una lista de fechas diarias entre fecha_inicio y fecha_fin (inclusive).

    Parámetros:
    - fecha_inicio (str o datetime/date): Fecha inicial
    - fecha_fin (str o datetime/date): Fecha final
    - formato (str): Formato de entrada si las fechas son strings
    - como_str (bool): Si True, devuelve fechas como strings en el formato dado

    Retorna:
    - List[date] o List[str]
    """
    def parse_fecha(fecha):
        if isinstance(fecha, str):
            return datetime.strptime(fecha.strip(), formato).date()
        elif isinstance(fecha, datetime):
            return fecha.date()
        elif isinstance(fecha, datetime.date):
            return fecha
        else:
            raise TypeError(f"Tipo de fecha no soportado: {type(fecha)}")

    ayer = fecha_ayer()
    assert fecha_fin <= ayer, f"fecha_fin ({fecha_fin}) no puede ser posterior al día de ayer ({ayer})"

    fecha_inicio = parse_fecha(fecha_inicio)
    fecha_fin = parse_fecha(fecha_fin)

    if fecha_inicio > fecha_fin:
        raise ValueError("fecha_inicio debe ser anterior o igual a fecha_fin")

    dias = (fecha_fin - fecha_inicio).days + 1
    lista_fechas = [fecha_inicio + timedelta(days=i) for i in range(dias)]
    lista_fechas = [f.strftime(formato)
                    for f in lista_fechas] if como_str else lista_fechas

    return lista_fechas


def consultar_valores_cuota(fecha_inicio,
                            fecha_fin=None,
                            id_categoria_afm=0,
                            id_administradora=0,
                            tipo_inversion="ambos",
                            apv="todos",
                            depurar=True,
                            representacion="decimal"
                            ):
    """
    Descarga todos los valores cuota entre 'fecha_inicio' y 'fecha_fin' desde la Asociación Gremial de Fondos Mutos de Chile (w3.aafm.cl) y los consolida en un solo dataframe
    depurado y listo para su uso.

    Considera 7 segundos por cada día consultado.

    Parameters
    ----------
    fecha_inicio : str, datetime, datetime.date
        Obligatorio. Fecha inicial desde la cual consultar fechas, con ella inclusive.
    fecha_fin :  str, datetime, datetime.date, optional
        Opcional. Fecha final hasta la cual consultar fechas, con ella inclusive.
        En caso de no ingresar, se considerará el día de ayer.
    id_categoria_afm : int, optional
        Id de la categoría AAFM. Clasifica a los fondos de acuerdo a su política efectiva de inversión.
        Por defecto es 0 (descarga todas las categorías).
        Puedes consultar sus id con la función extraer_categorias_afm()
    id_administradora : int, optional
       Id de la administradora de fondos. Puedes consultar sus id con la función extraer_administradoras().
       Por defecto es 0 (descarga todas las administradoras).
    tipo_inversion : str
        Extrae fondos según donde invierten. Valores admitidos son: {'ambos', 'internacional', 'nacional'}
        Por defecto es 'ambos'.
    apv : str, optional
       Filtra los fondos de acuerdo a si califican para APV (Aporte Previsional Voluntario). Valores admitidos son: {'todos', 'si', 'no'}
       Por defecto es 'todos'. Si ingresas 'no', no se consultarán los fondos APV.
    depurar : bool, optional
        Se recomienda fuertemente dejar el valor por defecto (True). Realiza la labor de depurar la base bruta
        obtenida desde el código fuente del sitio web.
    representacion : str, optional
        Elige la representación de las rentabilidades de los fondos. 
        Si ingresas 'decimal', una rentabilidad de 6,24% se representará como 0.0624.
        Si ingresas 'porcentual', una rentabilidad de 6,24% se representará como 6.24.
        Por defecto es "decimal".

    Returns
    -------
    valores_cuota : pd.Dataframe
        Dataframe con los valores cuota con su fecha respectiva con las siguientes columnas: 
            ['Administradora', 'Run', 'Fondo', 'Serie', 'Categoría CMF',
               'Categoría AFM', 'APV', 'Valor Cuota (Peso Chileno)',
               'Valor Cuota (Moneda Original)', 'Diaria Nominal (%)',
               '7 días Nominal (%)', '7 días Real(UF) (%)', '30 días Nominal (%)',
               '30 días Real(UF) (%)', '3 meses Nominal (%)', '3 meses Real(UF) (%)',
               '12 meses Nominal (%)', '12 meses Real(UF) (%)', 'YTD Nominal (%)',
               'YTD Real(UF) (%)', 'Moneda Original', 'fecha']

    """

   # Traducimos el tipo de inversión desde palabras al id que va al payload

    if fecha_fin == None:
        fecha_fin = fecha_ayer()

    id_tipo_inversion = _traducir_tipo_inversion(tipo_inversion)
    id_apv = _traducir_apv(apv)

    fecha_inicio, fecha_fin = normalizar_fecha(
        fecha_inicio), normalizar_fecha(fecha_fin)

    lista_fechas = generar_dim_fecha(fecha_inicio, fecha_fin, como_str=True)

    valores_cuota = pd.DataFrame()
    dias_fallidos = []

    for dia in tqdm(lista_fechas):
        try:
            vc_dia = extraer_valores_cuota_dia(
                fecha=dia,
                id_categoria_afm=id_categoria_afm,
                tipo_inversion=id_tipo_inversion,
                apv=id_apv,
                representacion=representacion,
                depurar=False
            )
            vc_dia["fecha"] = dia
            valores_cuota = pd.concat([valores_cuota, vc_dia], axis=0)

        except Exception as e:
            dias_fallidos.append(dia)  # Guarda el día y el error
            continue

    valores_cuota = depurar_valores_cuota(
        valores_cuota, representacion=representacion)
    valores_cuota.rename(columns={"fecha ": "fecha"}, inplace=True)
    if dias_fallidos:
        logger.warning(
            f"Los siguientes días no pudieron extraerse debido a un error: {dias_fallidos}")

    return valores_cuota


def consultar_valores_cuota_fechas_especificas(lista_fechas,
                                               id_categoria_afm=0,
                                               id_administradora=0,
                                               tipo_inversion="ambos",
                                               apv="todos",
                                               depurar=True,
                                               representacion="decimal"
                                               ):
    """
    Descarga los valores cuota desde la Asociación Gremial de Fondos Mutos de Chile (w3.aafm.cl) desde una lista
    de fechas especificadas en 'lista_fechas'. Útil si es que no necesitas descargar un rango completo de fechas.

    Considera 7 segundos por cada día consultado.

    Parameters
    ----------
    lista_fechas : list, datetime, datetime.date
        Obligatorio. Fechas deben venir en formato str y en formato %Y-%m-%d.

    id_categoria_afm : int, optional
        Id de la categoría AAFM. Clasifica a los fondos de acuerdo a su política efectiva de inversión.
        Por defecto es 0 (descarga todas las categorías).
        Puedes consultar sus id con la función extraer_categorias_afm()
    id_administradora : int, optional
       Id de la administradora de fondos. Puedes consultar sus id con la función extraer_administradoras().
       Por defecto es 0 (descarga todas las administradoras).
    tipo_inversion : str
        Extrae fondos según donde invierten. Valores admitidos son: {'ambos', 'internacional', 'nacional'}
        Por defecto es 'ambos'.
    apv : str, optional
       Filtra los fondos de acuerdo a si califican para APV (Aporte Previsional Voluntario). Valores admitidos son: {'todos', 'si', 'no'}
       Por defecto es 'todos'. Si ingresas 'no', no se consultarán los fondos APV.
    depurar : bool, optional
        Se recomienda fuertemente dejar el valor por defecto (True). Realiza la labor de depurar la base bruta
        obtenida desde el código fuente del sitio web.
    representacion : str, optional
        Elige la representación de las rentabilidades de los fondos. 
        Si ingresas 'decimal', una rentabilidad de 6,24% se representará como 0.0624.
        Si ingresas 'porcentual', una rentabilidad de 6,24% se representará como 6.24.
        Por defecto es "decimal".

    Returns
    -------
    valores_cuota : pd.Dataframe
        Dataframe con los valores cuota con su fecha respectiva con las siguientes columnas: 
            ['Administradora', 'Run', 'Fondo', 'Serie', 'Categoría CMF',
               'Categoría AFM', 'APV', 'Valor Cuota (Peso Chileno)',
               'Valor Cuota (Moneda Original)', 'Diaria Nominal (%)',
               '7 días Nominal (%)', '7 días Real(UF) (%)', '30 días Nominal (%)',
               '30 días Real(UF) (%)', '3 meses Nominal (%)', '3 meses Real(UF) (%)',
               '12 meses Nominal (%)', '12 meses Real(UF) (%)', 'YTD Nominal (%)',
               'YTD Real(UF) (%)', 'Moneda Original', 'fecha']

    """

   # Traducimos el tipo de inversión desde palabras al id que va al payload

    id_tipo_inversion = _traducir_tipo_inversion(tipo_inversion)
    id_apv = _traducir_apv(apv)

    valores_cuota = pd.DataFrame()
    dias_fallidos = []

    for dia in tqdm(lista_fechas):
        # Utilizamos try-except para evitar que el script completo se rompa por culpa una fecha específica
        try:
            vc_dia = extraer_valores_cuota_dia(
                fecha=dia,
                id_categoria_afm=id_categoria_afm,
                tipo_inversion=id_tipo_inversion,
                apv=id_apv,
                representacion=representacion,
                depurar=False
            )
            vc_dia["fecha"] = dia
            valores_cuota = pd.concat([valores_cuota, vc_dia], axis=0)
        except Exception as e:
            dias_fallidos.append(dia)  # Guarda el día y el error
            continue

    valores_cuota = depurar_valores_cuota(
        valores_cuota, representacion=representacion)
    valores_cuota.rename(columns={"fecha ": "fecha"}, inplace=True)
    if dias_fallidos:
        logger.warning(
            f"Los siguientes días no pudieron extraerse debido a un error: {dias_fallidos}")
    return valores_cuota


if __name__ == "__main__":
    # Ejemplos de uso
    # asd = extraer_valores_cuota_dia(fecha="01-01-2025", representacion="decimal")
    # vcs = consultar_valores_cuota(fecha_inicio="17-09-2025")
    # asd = consultar_valores_cuota_fechas_especificas(
    #    ["2024-05-01", "2025-09-17", "2025-09-18", "2025-10-18", "2026-10-18"])
    pass
