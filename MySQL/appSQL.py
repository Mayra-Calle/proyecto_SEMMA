import mysql.connector    
import pandas as pd
import streamlit as st

#Conectar a mysql
conexion = mysql.connector.connect(
    host="localhost",       
    user="root",
    password="Martin$0119",
    database="bd_lavadora"
)

#Crear cursor
cursor = conexion.cursor()

#Consultar los datos de la tabla clientes mostrar en un dataframe
cursor.execute("SELECT * FROM cliente")
resultado = cursor.fetchall()
df = pd.DataFrame(resultado, columns=[i[0] for i in cursor.description])
st.dataframe(df)


