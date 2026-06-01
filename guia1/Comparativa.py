import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.cluster import KMeans
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# =========================================================
# CONFIGURACIÓN
# =========================================================

st.set_page_config(
    page_title="Metodologías de Minería de Datos",
    page_icon="📊",
    layout="wide"
)

# =========================================================
# ENCABEZADO INSTITUCIONAL
# =========================================================
# st.image("logo.png", width=400)  # Descomentar si existe el logo

st.markdown("""
<div style='text-align: center;'>

<h1 style='color:#0B5394;'>
Metodologías para el Proceso de Minería de Datos
</h1>

<h3>
Proyecto Comparativo
</h3>

<hr style='border:1px solid #D3D3D3;'>

<h4>
Instituto Superior Tecnológico del Azuay
</h4>

<h4>
Periodo Académico 31-2026-1P
</h4>

<h4>
Carrera de Tecnología Superior en Big Data
</h4>

</div>
""", unsafe_allow_html=True)

# =========================================================
# INFORMACIÓN ACADÉMICA
# =========================================================

col1, col2 = st.columns(2)

with col1:
    st.info("""
    ### Docente
    
    Ing. Verónica Chimbo
    """)

with col2:
    st.info("""
    ### Asignatura
    
    Minería de Datos I
    """)

# =========================================================
# DATOS DE ESTUDIANTES
# =========================================================

st.markdown("## 👨‍🎓 Datos del estudiante")
st.write("""
**Nombre:*Mayra Estefania*     
**Apellido:*Calle Cuesta*    
**Correo electrónico:**
""")
st.divider()

# =========================================================
# INTRODUCCIÓN
# =========================================================

st.markdown("""
## Introducción

En este proyecto se analizarán diferentes metodologías
de minería de datos y ciencia de datos.

Los estudiantes deberán completar la información correspondiente
a cada metodología y desarrollar una pequeña aplicación práctica
utilizando datos reales.
""")

st.divider()

# =========================================================
# MENÚ LATERAL
# =========================================================

st.sidebar.title("📚 Menú")

opcion = st.sidebar.radio(
    "Seleccione una metodología",
    [
        "Inicio",
        "KDD",
        "CRISP-DM",
        "SEMMA",
        "TDSP",
        "Comparativa"
    ]
)

# =========================================================
# FUNCIÓN AUXILIAR: CARGA Y UNIÓN DE DATOS (reutilizable)
# =========================================================

def cargar_datos():
    """Permite subir uno o dos archivos Excel y devuelve un DataFrame unificado."""
    archivo1 = st.file_uploader(
        "📂 Subir archivo Excel 1 (requerido)",
        type=["xls", "xlsx"],
        key="upload1"
    )
    archivo2 = st.file_uploader(
        "📂 Subir archivo Excel 2 (opcional)",
        type=["xls", "xlsx"],
        key="upload2"
    )

    df = None

    if archivo1:
        df1 = pd.read_excel(archivo1)
        if archivo2:
            df2 = pd.read_excel(archivo2)
            df = pd.concat([df1, df2], ignore_index=True)
            st.success(f"✅ Dos archivos cargados: {len(df)} registros en total.")
        else:
            df = df1
            st.success(f"✅ Archivo cargado: {len(df)} registros.")

        st.subheader("Vista previa de los datos")
        st.dataframe(df.head())

    return df


# =========================================================
# INICIO
# =========================================================

if opcion == "Inicio":

    st.header("Bienvenido")

    st.markdown("""
    ## Objetivo

    Analizar y comparar metodologías utilizadas
    en proyectos de minería de datos.

    ## Actividades

    ✅ Completar descripción  
    ✅ Investigar fases  
    ✅ Identificar ventajas  
    ✅ Identificar desventajas  
    ✅ Investigar empresas  
    ✅ Desarrollar aplicación práctica
    """)


# =========================================================
# KDD
# =========================================================

elif opcion == "KDD":

    st.header("Metodología KDD")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Descripción",
        "Fases",
        "Ventajas",
        "Desventajas",
        "Empresas",
        "Aplicación"
    ])

    # --------------------------------------------------
    with tab1:
        st.subheader("Descripción")
        st.write("""
        KDD (Knowledge Discovery in Databases) es el proceso formal de
        identificar patrones válidos, novedosos, potencialmente útiles y
        comprensibles a partir de grandes volúmenes de datos. Fue propuesto
        por Fayyad, Piatetsky-Shapiro y Smyth en 1996 y constituye uno de
        los marcos más influyentes en el campo de la minería de datos.

        KDD pone énfasis en el proceso completo —desde los datos en bruto
        hasta el conocimiento accionable—, destacando que la minería de datos
        (data mining) es sólo una de sus etapas. El resultado final es
        conocimiento interpretable que puede apoyar la toma de decisiones.
        """)

    # --------------------------------------------------
    with tab2:
        st.subheader("Fases")
        fases = pd.DataFrame({
            "Fase": [
                "1. Selección",
                "2. Preprocesamiento",
                "3. Transformación",
                "4. Minería de Datos",
                "5. Interpretación / Evaluación"
            ],
            "Descripción": [
                "Se identifican y seleccionan los conjuntos de datos relevantes para el objetivo del análisis.",
                "Se limpian los datos eliminando ruido, valores nulos, duplicados e inconsistencias.",
                "Se reducen dimensiones, se normalizan variables y se crean nuevas características útiles.",
                "Se aplican algoritmos (clasificación, clustering, regresión, asociación) para descubrir patrones.",
                "Se interpretan los patrones encontrados, se evalúa su utilidad y se genera conocimiento accionable."
            ]
        })
        st.dataframe(fases, use_container_width=True)

    # --------------------------------------------------
    with tab3:
        st.subheader("Ventajas")
        st.write("""
        ✔ Proceso bien definido con pasos claros y documentados.
        
        ✔ Abarca todo el ciclo de vida del conocimiento, no solo la minería.
        
        ✔ Flexible para aplicarse en distintos dominios (salud, finanzas, educación).
                 
        ✔ Enfatiza la interpretación y utilidad del conocimiento descubierto.
        
        """)

    # --------------------------------------------------
    with tab4:
        st.subheader("Desventajas")
        st.write("""
        ✘ No incluye una fase explícita de despliegue del modelo en producción.
        
        ✘ Proceso largo que puede ser costoso en tiempo y recursos.
        
        ✘ Requiere expertos tanto en datos como en el dominio de negocio.
        
        ✘ Menos adoptado por equipos modernos frente a metodologías más ágiles como CRISP-DM.
        """)

    # --------------------------------------------------
    with tab5:
        st.subheader("Empresas")
        empresas = pd.DataFrame({
            "Empresa": ["IBM", "NASA", "Amazon"],
            "Uso": [
                "Análisis de grandes volúmenes de datos corporativos con herramientas KDD.",
                "Descubrimiento de patrones en datos de telemetría y misiones espaciales.",
                "Minería de datos de comportamiento de clientes para sistemas de recomendación."
            ]
        })
        st.table(empresas)

    # --------------------------------------------------
    with tab6:
        st.subheader("Aplicación Práctica — KDD")

        st.write("""
        **Objetivo:** Aplicar las 5 fases de KDD sobre datos de estudiantes
        para descubrir patrones relacionados con el tipo de estudiante
        (nuevo, antiguo, reingreso) usando un árbol de decisión.
        """)

        st.markdown("### FASE 1 — Selección de Datos")
        df_kdd = cargar_datos()

        if df_kdd is not None:

            st.markdown("### FASE 2 — Preprocesamiento")
            st.write("Valores nulos antes de la limpieza:")
            st.write(df_kdd.isnull().sum())
            df_kdd = df_kdd.fillna("Desconocido")
            st.write("Valores nulos después de la limpieza:")
            st.write(df_kdd.isnull().sum())

            st.markdown("### FASE 3 — Transformación")
            columnas_cat = ["sexo", "tipo_colegio", "etnia",
                            "provincia_residencia", "tipo_estudiante"]
            datos_kdd = df_kdd.copy()
            le = LabelEncoder()
            for col in columnas_cat:
                if col in datos_kdd.columns:
                    datos_kdd[col] = le.fit_transform(datos_kdd[col].astype(str))

            st.write("Datos codificados (primeras filas):")
            st.dataframe(datos_kdd.head())

            st.markdown("### FASE 4 — Minería de Datos (Árbol de Decisión)")
            cols_disponibles = [c for c in ["sexo", "tipo_colegio", "etnia", "provincia_residencia"]
                                if c in datos_kdd.columns]
            if "tipo_estudiante" in datos_kdd.columns and cols_disponibles:
                X = datos_kdd[cols_disponibles]
                y = datos_kdd["tipo_estudiante"]
                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=0.3, random_state=42
                )
                arbol = DecisionTreeClassifier(max_depth=4, random_state=42)
                arbol.fit(X_train, y_train)
                pred = arbol.predict(X_test)

                st.markdown("### FASE 5 — Interpretación y Evaluación")
                acc = accuracy_score(y_test, pred)
                st.metric("Exactitud (Accuracy)", f"{round(acc * 100, 2)} %")

                fig, ax = plt.subplots()
                importancias = pd.Series(arbol.feature_importances_, index=cols_disponibles)
                importancias.sort_values().plot(kind="barh", ax=ax, color="#0B5394")
                ax.set_title("Importancia de variables — Árbol de Decisión")
                st.pyplot(fig)

                st.write("**Reporte de clasificación:**")
                st.text(classification_report(y_test, pred, zero_division=0))
            else:
                st.warning("Asegúrese de que el archivo contenga las columnas: sexo, tipo_colegio, etnia, provincia_residencia, tipo_estudiante.")


# =========================================================
# CRISP-DM
# =========================================================

elif opcion == "CRISP-DM":

    st.header("Metodología CRISP-DM")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Descripción",
        "Fases",
        "Ventajas",
        "Desventajas",
        "Empresas",
        "Aplicación"
    ])

    # --------------------------------------------------
    with tab1:
        st.subheader("Descripción")
        st.write("""
        CRISP-DM (Cross-Industry Standard Process for Data Mining) es la
        metodología más utilizada a nivel mundial para proyectos de minería
        de datos. Fue desarrollada en 1996 por un consorcio de empresas
        europeas (SPSS, Daimler-Benz, NCR y OHRA) con el objetivo de
        proporcionar un proceso estándar, independiente del sector y de
        las herramientas utilizadas.

        Su característica principal es el carácter cíclico e iterativo:
        el proceso no es lineal sino que permite regresar a fases anteriores
        según los resultados obtenidos. Es ampliamente usado en industria,
        academia y competencias de ciencia de datos (como Kaggle).
        """)

    # --------------------------------------------------
    with tab2:
        st.subheader("Fases")
        fases = pd.DataFrame({
            "Fase": [
                "1. Comprensión del Negocio",
                "2. Comprensión de los Datos",
                "3. Preparación de los Datos",
                "4. Modelado",
                "5. Evaluación",
                "6. Despliegue"
            ],
            "Descripción": [
                "Se definen los objetivos del proyecto desde la perspectiva del negocio y se traduce en preguntas analíticas.",
                "Se recopilan, describen y exploran los datos disponibles para entender su calidad y estructura.",
                "Se seleccionan, limpian, integran y formatean los datos para construir el conjunto de entrenamiento.",
                "Se seleccionan y aplican técnicas de modelado (regresión, clasificación, clustering, etc.).",
                "Se revisan los resultados del modelo frente a los objetivos de negocio para decidir si se despliega.",
                "Se publica el modelo en el entorno productivo para que pueda ser usado por los usuarios finales."
            ]
        })
        st.dataframe(fases, use_container_width=True)

    # --------------------------------------------------
    with tab3:
        st.subheader("Ventajas")
        st.write("""
        ✔ Metodología estándar y ampliamente documentada con gran comunidad de soporte.
        
        ✔ Incluye la fase de despliegue, lo que la hace más completa para proyectos reales.
        
        ✔ Es iterativa y cíclica, adaptable a cambios durante el proyecto.
        
        ✔ Independiente de la herramienta y del sector industrial.
        """)

    # --------------------------------------------------
    with tab4:
        st.subheader("Desventajas")
        st.write("""
        ✘ No especifica herramientas ni tecnologías concretas para cada fase.
        
        ✘ Puede resultar poco ágil para proyectos pequeños o experimentales.
        
        ✘ La fase de despliegue queda poco detallada en comparación con metodologías modernas.
        
        ✘ No cubre explícitamente aspectos como el trabajo colaborativo en equipo.
        """)

    # --------------------------------------------------
    with tab5:
        st.subheader("Empresas")
        empresas = pd.DataFrame({
            "Empresa": ["IBM", "Telefónica", "Banco Santander"],
            "Uso": [
                "Aplicación de CRISP-DM en soluciones de análisis de datos empresariales con IBM SPSS.",
                "Proyectos de análisis de comportamiento de clientes y predicción de bajas (churn).",
                "Modelos de riesgo crediticio y detección de fraude siguiendo el estándar CRISP-DM."
            ]
        })
        st.table(empresas)

    # --------------------------------------------------
    with tab6:
        st.subheader("Aplicación Práctica — CRISP-DM")

        st.write("""
        **Objetivo:** Seguir las 6 fases de CRISP-DM para predecir si un estudiante
        es de tipo 'nuevo' o 'antiguo' usando Regresión Logística, e interpretar
        los resultados desde la perspectiva institucional.
        """)

        st.markdown("### FASE 1 — Comprensión del Negocio")
        st.info("""
        La institución necesita identificar el perfil de sus estudiantes para 
        optimizar procesos de matrícula, nivelación y apoyo académico. La pregunta 
        analítica es: ¿Qué características sociodemográficas predicen el tipo de estudiante?
        """)

        st.markdown("### FASE 2 — Comprensión de los Datos")
        df_crisp = cargar_datos()

        if df_crisp is not None:
            st.write("Estadísticas descriptivas:")
            st.dataframe(df_crisp.describe(include="all").T)

            st.markdown("### FASE 3 — Preparación de los Datos")
            datos_crisp = df_crisp.copy()
            columnas_cat = ["sexo", "tipo_colegio", "etnia",
                            "provincia_residencia", "tipo_estudiante"]
            le2 = LabelEncoder()
            for col in columnas_cat:
                if col in datos_crisp.columns:
                    datos_crisp[col] = le2.fit_transform(
                        datos_crisp[col].fillna("Desconocido").astype(str)
                    )
            datos_crisp = datos_crisp.fillna(0)
            st.write("Datos listos para modelado:")
            st.dataframe(datos_crisp.head())

            st.markdown("### FASE 4 — Modelado (Regresión Logística)")
            cols_disponibles = [c for c in ["sexo", "tipo_colegio", "etnia", "provincia_residencia"]
                                if c in datos_crisp.columns]
            if "tipo_estudiante" in datos_crisp.columns and cols_disponibles:
                X = datos_crisp[cols_disponibles]
                y = datos_crisp["tipo_estudiante"]
                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=0.3, random_state=42
                )
                modelo_lr = LogisticRegression(max_iter=500, random_state=42)
                modelo_lr.fit(X_train, y_train)
                pred_lr = modelo_lr.predict(X_test)
                st.success("Modelo de Regresión Logística entrenado.")

                st.markdown("### FASE 5 — Evaluación")
                acc_lr = accuracy_score(y_test, pred_lr)
                st.metric("Exactitud del Modelo", f"{round(acc_lr * 100, 2)} %")

                cm = confusion_matrix(y_test, pred_lr)
                fig_cm, ax_cm = plt.subplots()
                im = ax_cm.imshow(cm, cmap="Blues")
                ax_cm.set_title("Matriz de Confusión — CRISP-DM")
                ax_cm.set_xlabel("Predicción")
                ax_cm.set_ylabel("Real")
                plt.colorbar(im, ax=ax_cm)
                st.pyplot(fig_cm)

                st.markdown("### FASE 6 — Despliegue")
                st.info("""
                Con el modelo entrenado, la institución puede integrar este predictor 
                en su sistema de admisiones para clasificar automáticamente a los 
                nuevos inscritos y asignarles recursos de apoyo de forma proactiva.
                """)
                st.write("**Reporte de clasificación:**")
                st.text(classification_report(y_test, pred_lr, zero_division=0))
            else:
                st.warning("Verifique que el archivo contenga las columnas requeridas.")


# =========================================================
# SEMMA
# =========================================================

elif opcion == "SEMMA":

    st.header("Metodología SEMMA")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Descripción",
        "Fases",
        "Ventajas",
        "Desventajas",
        "Empresas",
        "Aplicación"
    ])

    # --------------------------------------------------
    with tab1:
        st.subheader("Descripción")
        st.write("""
        SEMMA es una metodología de minería de datos desarrollada por el
        SAS Institute Inc. Su nombre es un acrónimo de sus cinco fases:
        Sample (Muestreo), Explore (Exploración), Modify (Modificación),
        Model (Modelado) y Assess (Evaluación).

        A diferencia de CRISP-DM, SEMMA está más orientada al proceso
        técnico-estadístico de construcción de modelos y no incluye
        explícitamente las fases de entendimiento del negocio ni despliegue.
        Es especialmente popular en entornos que utilizan las herramientas
        SAS Enterprise Miner.
        """)

    # --------------------------------------------------
    with tab2:
        st.subheader("Fases")
        fases = pd.DataFrame({
            "Fase": [
                "S — Sample (Muestreo)",
                "E — Explore (Exploración)",
                "M — Modify (Modificación)",
                "M — Model (Modelado)",
                "A — Assess (Evaluación)"
            ],
            "Descripción": [
                "Se selecciona una muestra representativa y manejable del conjunto de datos original.",
                "Se analiza la distribución de variables, correlaciones, valores atípicos y patrones visuales.",
                "Se transforman, codifican y limpian los datos; se crean nuevas variables derivadas si es necesario.",
                "Se construyen y entrenan modelos predictivos o descriptivos sobre los datos preparados.",
                "Se mide el rendimiento del modelo con métricas estadísticas y se compara contra el objetivo."
            ]
        })
        st.dataframe(fases, use_container_width=True)

    # --------------------------------------------------
    with tab3:
        st.subheader("Ventajas")
        st.write("""
        ✔ Proceso conciso y directo, ideal para proyectos de modelado estadístico.
        
        ✔ Integración nativa con herramientas SAS, ampliamente usadas en empresas.
        
        ✔ Facilita el trabajo iterativo entre exploración y modificación de datos.
        
        ✔ Enfocada en la calidad del modelo, con énfasis en la evaluación cuantitativa.
        """)

    # --------------------------------------------------
    with tab4:
        st.subheader("Desventajas")
        st.write("""
        ✘ No contempla la comprensión del negocio como fase explícita.
        
        ✘ No incluye la fase de despliegue del modelo en producción.
        
        ✘ Está fuertemente ligada al ecosistema SAS, lo que puede limitar su adopción.
        
        ✘ Menos adecuada para proyectos que requieren colaboración multidisciplinaria.
        """)

    # --------------------------------------------------
    with tab5:
        st.subheader("Empresas")
        empresas = pd.DataFrame({
            "Empresa": ["SAS Institute", "Citibank", "Procter & Gamble"],
            "Uso": [
                "Desarrollo y promoción de SEMMA como metodología oficial de SAS Enterprise Miner.",
                "Análisis de riesgo crediticio y segmentación de clientes con herramientas SAS.",
                "Modelos de comportamiento del consumidor y optimización de campañas de marketing."
            ]
        })
        st.table(empresas)

    # --------------------------------------------------
    with tab6:
        st.subheader("Aplicación Práctica — SEMMA")

        st.write("""
        **Objetivo:** Aplicar la metodología SEMMA sobre datos de estudiantes
        para predecir el tipo de estudiante usando Random Forest, siguiendo
        las 5 fases del proceso.
        """)

        st.header("FASE 1: SAMPLE (MUESTREO)")
        st.write("Se recopilan y seleccionan los datos que serán utilizados en el análisis.")

        archivo1 = st.file_uploader(
            "Subir archivo Excel 1",
            type=["xls", "xlsx"],
            key="semma1"
        )
        archivo2 = st.file_uploader(
            "Subir archivo Excel 2",
            type=["xls", "xlsx"],
            key="semma2"
        )

        if archivo1:
            df1 = pd.read_excel(archivo1)
            df = pd.concat([df1, pd.read_excel(archivo2)], ignore_index=True) if archivo2 else df1

            st.success("Archivos cargados correctamente")
            st.subheader("Cantidad de registros y columnas")
            st.write(df.shape)
            st.subheader("Muestra de datos")
            st.dataframe(df.head())

            # FASE 2
            st.header("FASE 2: EXPLORE (EXPLORACIÓN)")
            st.write("Se analizan patrones, valores nulos, distribuciones y relaciones entre variables.")
            st.subheader("Tipos de datos")
            st.write(df.dtypes)
            st.subheader("Valores nulos")
            st.write(df.isnull().sum())

            col1, col2 = st.columns(2)
            with col1:
                if "sexo" in df.columns:
                    st.subheader("Distribución por Sexo")
                    fig, ax = plt.subplots()
                    df["sexo"].value_counts().plot(kind="bar", ax=ax, color="#0B5394")
                    st.pyplot(fig)
            with col2:
                if "tipo_colegio" in df.columns:
                    st.subheader("Tipo de Colegio")
                    fig2, ax2 = plt.subplots()
                    df["tipo_colegio"].value_counts().plot(kind="bar", ax=ax2, color="#1C7430")
                    st.pyplot(fig2)

            if "nombre_carrera" in df.columns:
                st.subheader("Carreras con más estudiantes")
                fig3, ax3 = plt.subplots(figsize=(10, 5))
                df["nombre_carrera"].value_counts().head(10).plot(kind="bar", ax=ax3, color="#7B2D8B")
                st.pyplot(fig3)

            # FASE 3
            st.header("FASE 3: MODIFY (MODIFICACIÓN)")
            st.write("Se preparan los datos: limpieza, codificación y transformación.")
            datos = df.copy()
            columnas = ["sexo", "tipo_colegio", "etnia", "provincia_residencia", "tipo_estudiante"]
            le = LabelEncoder()
            for col in columnas:
                if col in datos.columns:
                    datos[col] = le.fit_transform(datos[col].astype(str))
            datos = datos.fillna(0)
            st.subheader("Datos transformados")
            st.dataframe(datos.head())

            cols_x = [c for c in ["sexo", "tipo_colegio", "etnia", "provincia_residencia"]
                      if c in datos.columns]
            X = datos[cols_x]
            y = datos["tipo_estudiante"] if "tipo_estudiante" in datos.columns else None
            st.subheader("Variables predictoras")
            st.write(cols_x)

            if y is not None:
                # FASE 4
                st.header("FASE 4: MODEL (MODELADO)")
                st.write("Se construye el modelo predictivo utilizando Random Forest.")
                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=0.3, random_state=42
                )
                modelo = RandomForestClassifier(random_state=42)
                modelo.fit(X_train, y_train)
                pred = modelo.predict(X_test)
                st.success("Modelo Random Forest entrenado correctamente.")

                # FASE 5
                st.header("FASE 5: ASSESS (EVALUACIÓN)")
                st.write("Se evalúa el rendimiento del modelo con métricas estadísticas.")
                acc = accuracy_score(y_test, pred)
                st.metric("Accuracy del modelo", round(acc, 2))

                st.subheader("Matriz de Confusión")
                matriz = confusion_matrix(y_test, pred)
                st.write(matriz)

                # Importancia de variables
                st.subheader("Importancia de Variables")
                fig_imp, ax_imp = plt.subplots()
                importancias = pd.Series(modelo.feature_importances_, index=cols_x)
                importancias.sort_values().plot(kind="barh", ax=ax_imp, color="#C0392B")
                ax_imp.set_title("Importancia de Variables — Random Forest")
                st.pyplot(fig_imp)

                st.success("✅ Proyecto SEMMA ejecutado correctamente")
            else:
                st.warning("El archivo no contiene la columna 'tipo_estudiante'.")


# =========================================================
# TDSP
# =========================================================

elif opcion == "TDSP":

    st.header("Metodología TDSP")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Descripción",
        "Fases",
        "Ventajas",
        "Desventajas",
        "Empresas",
        "Aplicación"
    ])

    # --------------------------------------------------
    with tab1:
        st.subheader("Descripción")
        st.write("""
        TDSP (Team Data Science Process) es una metodología ágil e iterativa
        para proyectos de ciencia de datos desarrollada por Microsoft. Fue
        publicada en 2016 y está diseñada para mejorar la colaboración y
        eficiencia de equipos de data science en entornos empresariales.

        TDSP proporciona una estructura de ciclo de vida, plantillas de 
        documentación estandarizadas, infraestructura y herramientas reutilizables.
        Es especialmente adecuada para proyectos que utilizan el ecosistema de
        Azure y herramientas Microsoft (Azure ML, DevOps, Power BI).
        """)

    # --------------------------------------------------
    with tab2:
        st.subheader("Fases")
        fases = pd.DataFrame({
            "Fase": [
                "1. Comprensión del Negocio",
                "2. Adquisición y Comprensión de Datos",
                "3. Modelado",
                "4. Implementación (Deployment)",
                "5. Aceptación del Cliente"
            ],
            "Descripción": [
                "Se definen los objetivos, se identifican las fuentes de datos y se establecen métricas de éxito con stakeholders.",
                "Se ingieren, exploran y validan los datos; se construye un pipeline de datos limpio y reproducible.",
                "Se realiza ingeniería de características, se seleccionan y entrenan modelos, y se evalúa su rendimiento.",
                "Se despliega el modelo en un entorno de producción accesible para los usuarios finales.",
                "Se presentan los resultados al cliente o equipo de negocio para validar que se cumplen los criterios de éxito."
            ]
        })
        st.dataframe(fases, use_container_width=True)

    # --------------------------------------------------
    with tab3:
        st.subheader("Ventajas")
        st.write("""
        ✔ Diseñada específicamente para equipos de ciencia de datos colaborativos.
        
        ✔ Proporciona plantillas, herramientas y repositorios listos para usar.
        
        ✔ Integración nativa con Azure DevOps, GitHub y herramientas Microsoft.
        
        ✔ Incluye la fase de aceptación del cliente, garantizando alineación con el negocio.
        """)

    # --------------------------------------------------
    with tab4:
        st.subheader("Desventajas")
        st.write("""
        ✘ Fuertemente orientada al ecosistema Microsoft/Azure, lo que puede ser limitante.
        
        ✘ Más compleja de implementar en organizaciones pequeñas o sin experiencia en DevOps.
        
        ✘ Requiere coordinación de equipo multidisciplinario (ingenieros, científicos, negocio).
        
        ✘ Menos conocida y adoptada que CRISP-DM en el ámbito académico.
        """)

    # --------------------------------------------------
    with tab5:
        st.subheader("Empresas")
        empresas = pd.DataFrame({
            "Empresa": ["Microsoft", "Accenture", "Lufthansa"],
            "Uso": [
                "Creadora de TDSP; lo aplica internamente en proyectos de IA y lo promueve en Azure ML.",
                "Implementa TDSP en proyectos de consultoría de ciencia de datos para clientes globales.",
                "Uso de TDSP para modelos de predicción de demanda de vuelos y optimización operativa."
            ]
        })
        st.table(empresas)

    # --------------------------------------------------
    with tab6:
        st.subheader("Aplicación Práctica — TDSP")

        st.write("""
        **Objetivo:** Aplicar las 5 fases de TDSP sobre datos de estudiantes
        para segmentarlos mediante clustering (K-Means) y presentar los
        resultados de forma que puedan ser aceptados por el equipo directivo.
        """)

        st.markdown("### FASE 1 — Comprensión del Negocio")
        st.info("""
        **Problema:** La institución desea identificar grupos naturales de estudiantes 
        para diseñar estrategias diferenciadas de atención y seguimiento académico.
        **Métrica de éxito:** Segmentación clara con grupos interpretables y accionables.
        """)

        st.markdown("### FASE 2 — Adquisición y Comprensión de Datos")
        df_tdsp = cargar_datos()

        if df_tdsp is not None:
            st.write("Resumen estadístico:")
            st.dataframe(df_tdsp.describe(include="all").T)

            st.markdown("### FASE 3 — Modelado (Clustering K-Means)")
            datos_tdsp = df_tdsp.copy()
            columnas_cat = ["sexo", "tipo_colegio", "etnia",
                            "provincia_residencia", "tipo_estudiante"]
            le3 = LabelEncoder()
            for col in columnas_cat:
                if col in datos_tdsp.columns:
                    datos_tdsp[col] = le3.fit_transform(
                        datos_tdsp[col].fillna("Desconocido").astype(str)
                    )
            datos_tdsp = datos_tdsp.fillna(0)

            cols_cluster = [c for c in ["sexo", "tipo_colegio", "etnia", "provincia_residencia"]
                            if c in datos_tdsp.columns]

            if cols_cluster:
                n_clusters = st.slider(
                    "Número de clusters (K)", min_value=2, max_value=6, value=3
                )
                X_cluster = datos_tdsp[cols_cluster]
                kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
                datos_tdsp["Cluster"] = kmeans.fit_predict(X_cluster)
                st.success(f"K-Means ejecutado con K={n_clusters}.")

                # Visualización
                fig_cl, ax_cl = plt.subplots()
                scatter = ax_cl.scatter(
                    X_cluster.iloc[:, 0],
                    X_cluster.iloc[:, 1],
                    c=datos_tdsp["Cluster"],
                    cmap="Set1",
                    alpha=0.6
                )
                ax_cl.set_xlabel(cols_cluster[0])
                ax_cl.set_ylabel(cols_cluster[1] if len(cols_cluster) > 1 else "")
                ax_cl.set_title(f"Segmentación K-Means (K={n_clusters})")
                plt.colorbar(scatter, ax=ax_cl, label="Cluster")
                st.pyplot(fig_cl)

                st.markdown("### FASE 4 — Implementación")
                st.write("Distribución de estudiantes por cluster:")
                conteo_clusters = datos_tdsp["Cluster"].value_counts().sort_index()
                st.bar_chart(conteo_clusters)

                st.markdown("### FASE 5 — Aceptación del Cliente")
                st.success("✅ Resultados listos para presentación al equipo directivo.")
                st.info(f"""
                **Resumen ejecutivo:**
                Se identificaron **{n_clusters} grupos** de estudiantes con perfiles diferenciados
                en base a variables sociodemográficas (sexo, tipo de colegio, etnia, provincia).
                Cada grupo puede recibir un plan de intervención académica personalizado.
                """)
                st.write("Datos con asignación de cluster:")
                st.dataframe(datos_tdsp.head(20))
            else:
                st.warning("Asegúrese de que el archivo contenga las columnas requeridas.")


# =========================================================
# COMPARATIVA
# =========================================================

elif opcion == "Comparativa":

    st.header("Comparativa General")

    comparativa = pd.DataFrame({
        "Aspecto": [
            "Cantidad de fases",
            "Orientación",
            "Uso empresarial",
            "Nivel técnico",
            "Flexibilidad"
        ],
        "KDD": [
            "5 fases",
            "Científica / Académica",
            "Investigación y academia",
            "Alto (estadístico)",
            "Media"
        ],
        "CRISP-DM": [
            "6 fases",
            "Negocio y técnica",
            "Industria y consultoría",
            "Medio-Alto",
            "Alta (iterativa)"
        ],
        "SEMMA": [
            "5 fases",
            "Técnica / Estadística",
            "Empresas con SAS",
            "Alto (estadístico)",
            "Media-Baja"
        ],
        "TDSP": [
            "5 fases",
            "Equipos colaborativos",
            "Corporaciones y Azure",
            "Medio (multidisciplinario)",
            "Alta (ágil)"
        ]
    })

    st.dataframe(comparativa, use_container_width=True)

    # Gráfico de comparativa
    st.subheader("Comparativa Visual")

    aspectos = ["Madurez", "Facilidad de uso", "Orientación al negocio",
                "Cobertura técnica", "Soporte comunitario"]
    kdd_vals    = [5, 3, 2, 5, 4]
    crisp_vals  = [5, 5, 5, 4, 5]
    semma_vals  = [4, 4, 3, 5, 3]
    tdsp_vals   = [3, 4, 4, 4, 3]

    x = np.arange(len(aspectos))
    width = 0.2

    fig_comp, ax_comp = plt.subplots(figsize=(12, 5))
    ax_comp.bar(x - 1.5 * width, kdd_vals,   width, label="KDD",     color="#0B5394")
    ax_comp.bar(x - 0.5 * width, crisp_vals, width, label="CRISP-DM", color="#1C7430")
    ax_comp.bar(x + 0.5 * width, semma_vals, width, label="SEMMA",   color="#7B2D8B")
    ax_comp.bar(x + 1.5 * width, tdsp_vals,  width, label="TDSP",    color="#C0392B")
    ax_comp.set_xticks(x)
    ax_comp.set_xticklabels(aspectos, rotation=15, ha="right")
    ax_comp.set_ylim(0, 6)
    ax_comp.set_ylabel("Puntuación (1-5)")
    ax_comp.set_title("Comparativa de Metodologías de Minería de Datos")
    ax_comp.legend()
    st.pyplot(fig_comp)

    st.subheader("Conclusión")
    st.write("""
    Tras analizar las cuatro metodologías, se puede concluir que:

    • **KDD** es el marco teórico fundacional, ideal para entornos académicos y de investigación,
      pero carece de orientación al despliegue.

    • **CRISP-DM** es la metodología más completa y adoptada globalmente, equilibrando el
      enfoque técnico con la perspectiva de negocio e incluyendo el despliegue del modelo.

    • **SEMMA** es muy eficiente para proyectos de modelado estadístico, especialmente en
      entornos con herramientas SAS, pero no cubre el ciclo completo del proyecto.

    • **TDSP** es la metodología más moderna, orientada a equipos colaborativos y entornos
      cloud, siendo ideal para organizaciones que trabajan con ecosistemas Microsoft/Azure.

    En conclusión, **CRISP-DM** es la opción más recomendable para la mayoría de proyectos
    de minería de datos por su balance, flexibilidad y amplio respaldo comunitario.
    """)


# =========================================================
# FOOTER
# =========================================================

st.divider()
st.caption("Proyecto académico desarrollado con Streamlit — Instituto Superior Tecnológico del Azuay — 2026")