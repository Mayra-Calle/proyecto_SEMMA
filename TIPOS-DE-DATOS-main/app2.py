import streamlit as st
import pandas as pd

profiling_available = True
try:
    import ydata_profiling
    import streamlit_pandas_profiling
except Exception:
    profiling_available = False

# ==========================================
# CONFIGURACIÓN
# ==========================================

st.set_page_config(
    page_title="YData Profiling",
    layout="wide"
)

st.title("Análisis Automático de Datos")

st.write(
    "Carga un archivo y genera un reporte automático."
)

# ==========================================
# CARGAR ARCHIVO
# ==========================================

archivo = st.file_uploader(
    "Seleccione un archivo",
    type=["csv", "xlsx", "json"]
)

# ==========================================
# PROCESAR ARCHIVO
# ==========================================

if archivo is not None:

    try:

        nombre = archivo.name

        # ==========================================
        # LEER ARCHIVO
        # ==========================================

        if nombre.endswith(".csv"):

            df = pd.read_csv(archivo, delimiter=";")

        elif nombre.endswith(".xlsx"):

            df = pd.read_excel(archivo)

        elif nombre.endswith(".json"):

            df = pd.read_json(archivo)

        # ==========================================
        # MOSTRAR DATOS
        # ==========================================

        st.subheader("Vista de Datos")

        st.dataframe(df)

        # ==========================================
        # INFORMACIÓN GENERAL
        # ==========================================

        st.subheader("Información General")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Filas", df.shape[0])

        with col2:
            st.metric("Columnas", df.shape[1])

        with col3:
            st.metric(
                "Valores Nulos",
                df.isnull().sum().sum()
            )

        # ==========================================
        # GENERAR REPORTE
        # ==========================================

        st.subheader("Reporte Automático")

        if profiling_available:
            profile = ydata_profiling.ProfileReport(
                df,
                title="Reporte de Datos",
                explorative=True
            )
            streamlit_pandas_profiling.st_profile_report(profile)
        else:
            st.warning(
                "La generación de reportes automáticos requiere instalar "
                "ydata-profiling y streamlit-pandas-profiling. "
                "Instálalas con: pip install ydata-profiling streamlit-pandas-profiling"
            )

    except Exception as e:

        st.error(f"Error: {e}")