import streamlit as st
import pandas as pd
import sweetviz as sv

st.title("Análisis Automático de Datos con Sweetviz")

archivo = st.file_uploader(
    "Suba un archivo",
    type=["csv", "xlsx"]
)

if archivo is not None:

    try:
        # Leer archivo
        if archivo.name.endswith(".xlsx"):
            df = pd.read_excel(archivo)
        else:
            df = pd.read_csv(archivo, delimiter=";")

        st.subheader("Vista previa de los datos")
        st.dataframe(df)

        # Corregir columnas con tipos mixtos
        for col in df.columns:
            tipos = df[col].dropna().apply(type).nunique()

            if tipos > 1:
                st.warning(
                    f"La columna '{col}' contiene tipos mixtos. "
                    f"Se convertirá a texto."
                )
                df[col] = df[col].astype(str)

        # Generar reporte
        reporte = sv.analyze(df)

        reporte.show_html(
            "reporte.html",
            open_browser=False
        )

        with open("reporte.html", "r", encoding="utf-8") as f:
            html = f.read()

        st.components.v1.html(
            html,
            width=1000,
            height=1000,
            scrolling=True
        )

    except Exception as e:
        st.error(f"Error al procesar el archivo: {e}")