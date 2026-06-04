import streamlit as st
import pandas as pd
import sweetviz as sv
import streamlit.components.v1 as components

# --------------------------------------------------
# CONFIGURACIÓN DE LA PÁGINA
# --------------------------------------------------

st.set_page_config(
    page_title="Práctica Unidad I - Streamlit & EDA",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("Información")

st.sidebar.info("""
**Nombre:** Mayra Calle

**Curso:** M2A Big Data

**Instituto Tecnológico del Azuay

Práctica Unidad I:
Gestión de Tipos de Datos y
Análisis Exploratorio (EDA)
""")

# --------------------------------------------------
# TÍTULO
# --------------------------------------------------

st.title("📊 Aplicación Web de Análisis Exploratorio de Datos")

st.markdown("""


### Instrucciones

1. Cargue un archivo Excel.
2. Revise la información general del dataset.
3. Explore los gráficos y estadísticas.
4. Genere el reporte EDA interactivo.
""")

# --------------------------------------------------
# CARGA DE ARCHIVO
# --------------------------------------------------

archivo = st.file_uploader(
    "📂 Seleccione un archivo Excel",
    type=["xlsx", "xls"]
)

# --------------------------------------------------
# FUNCIÓN CACHEADA
# --------------------------------------------------

@st.cache_data
def cargar_datos(file):
    return pd.read_excel(file)

# --------------------------------------------------
# VALIDACIÓN
# --------------------------------------------------

if archivo is not None:

    df = cargar_datos(archivo)

    st.success("Archivo cargado correctamente.")

    # ----------------------------------------------
    # INFORMACIÓN GENERAL
    # ----------------------------------------------

    st.header("📋 Información General")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Filas", df.shape[0])

    with col2:
        st.metric("Columnas", df.shape[1])

    with col3:
        st.metric("Valores Nulos", int(df.isnull().sum().sum()))

    # ----------------------------------------------
    # VISTA PREVIA
    # ----------------------------------------------

    st.subheader("Vista previa")

    st.dataframe(df.head())

    # ----------------------------------------------
    # TIPOS DE DATOS
    # ----------------------------------------------

    st.header("🔎 Tipos de Datos")

    tipos = pd.DataFrame({
        "Variable": df.columns,
        "Tipo": df.dtypes.astype(str)
    })

    st.dataframe(tipos)

    # ----------------------------------------------
    # ESTADÍSTICAS
    # ----------------------------------------------

    st.header("📈 Estadísticas Descriptivas")

    st.dataframe(df.describe(include="all"))

    # ----------------------------------------------
    # FILTRO DINÁMICO
    # ----------------------------------------------

    st.header("🎛️ Exploración de Variables")

    columna = st.selectbox(
        "Seleccione una columna",
        df.columns
    )

    st.write("Valores únicos:")

    st.dataframe(
        pd.DataFrame(
            df[columna].astype(str).value_counts()
        )
    )

    # ----------------------------------------------
    # VARIABLES NUMÉRICAS
    # ----------------------------------------------

    numericas = df.select_dtypes(
        include=["int64", "float64"]
    ).columns

    if len(numericas) > 0:

        st.header("📊 Gráficos")

        variable = st.selectbox(
            "Seleccione una variable numérica",
            numericas
        )

        st.bar_chart(df[variable])

        st.line_chart(df[variable])

    # ----------------------------------------------
    # MATRIZ DE CORRELACIÓN
    # ----------------------------------------------

    if len(numericas) > 1:

        st.header("📌 Correlación")

        correlacion = df[numericas].corr()

        st.dataframe(correlacion)

    # ----------------------------------------------
    # VALORES NULOS
    # ----------------------------------------------

    st.header("⚠️ Valores Nulos")

    nulos = pd.DataFrame(
        df.isnull().sum(),
        columns=["Cantidad"]
    )

    st.dataframe(nulos)

    # ----------------------------------------------
    # SWEETVIZ
    # ----------------------------------------------

    st.header("🤖 Reporte Automático EDA")

    st.info(
        "Presione el botón para generar el análisis exploratorio automático."
    )

    if st.button("Generar Reporte Sweetviz"):

        with st.spinner("Generando reporte..."):

            reporte = sv.analyze(df)

            reporte.show_html(
                "reporte_eda.html",
                open_browser=False
            )

            with open(
                "reporte_eda.html",
                "r",
                encoding="utf-8"
            ) as f:

                html = f.read()

            components.html(
                html,
                height=1200,
                scrolling=True
            )

else:

    st.warning(
        "Por favor cargue un archivo Excel para iniciar el análisis."
    )