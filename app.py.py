from pathlib import Path
import streamlit as st
import pandas as pd
import requests
import io
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# URL pública CSV de Google Sheets
GOOGLE_SHEET_CSV_URL = os.getenv(
    "GOOGLE_SHEET_CSV_URL",
    "https://docs.google.com/spreadsheets/d/ID_DE_TU_SHEET/export?format=csv&gid=0"
)

st.set_page_config(page_title="Refugio - Adopciones", layout="wide")

# Función para cargar datos
@st.cache_data(ttl=300)
def load_data(csv_url: str):
    try:
        resp = requests.get(csv_url)
        resp.raise_for_status()
        df = pd.read_csv(io.StringIO(resp.text))
        return df
    except Exception as e:
        st.error("No se pudo cargar la hoja de datos. Revisa la URL o la conexión.")
        st.exception(e)
        return pd.DataFrame()

# Normalizar columnas mínimas
def normalize_df(df: pd.DataFrame) -> pd.DataFrame:
    lower = {c.lower(): c for c in df.columns}
    mapping = {
        'id': lower.get('id'), 'nombre': lower.get('nombre'), 'sexo': lower.get('sexo'),
        'edad': lower.get('edad'), 'tamaño': lower.get('tamaño'), 'tamano': lower.get('tamano'),
        'estado': lower.get('estado'), 'descripcion': lower.get('descripcion'),
        'compatibilidad': lower.get('compatibilidad'), 'energia': lower.get('energia'),
