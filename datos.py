import pandas as pd
import os
import streamlit as st

PATH =""

meses = [
    ("01", "Enero"), ("02", "Febrero"), ("03", "Marzo"),
    ("04", "Abril"), ("05", "Mayo"), ("06", "Junio"),
    ("07", "Julio"), ("08", "Agosto"), ("09", "Septiembre"),
    ("10", "Octubre"), ("11", "Noviembre"), ("12", "Diciembre")
]

@st.cache_data #crea persistencia de los datos
def cargar_datos():
    dfs = []
    for num, mes in meses:
        ruta = PATH + f"clean_data/{num}_Importaciones_2025_{mes}.csv"
        df_mes = pd.read_csv(ruta, encoding="utf-8", sep=",")
        df_mes["MES"] = mes
        df_mes["NUM_MES"] = int(num)
        dfs.append(df_mes)

    df_total = pd.concat(dfs, ignore_index=True)
    return df_total

#barra lateral (menu)
def generarMenu():
    with st.sidebar:
        #creamos dos columnas
        col_1, col_2 = st.columns([1, 6])
        with col_1:
            #temporal
            st.write("🗺️")
        with col_2:
            st.markdown("<h3 style='white-space: nowrap; margin-top: 5px; padding-top: 0px;'>IMPORTACIONES TECH</h3>", unsafe_allow_html=True)
            
            st.page_link(
            page="app.py",
            label="Inicio",
            icon="📝"
            ) 
            st.page_link(
            page="pages/1_TOP_10.py",
            label="TOP 10",
            icon="🔝"
            ) 
            st.page_link(
            page="pages/3_Paises_origen.py",
            label="Paises de origen",
            icon="🌍"
            ) 
            st.page_link(
            page="pages\categorias.py",
            label="Productos principales",
            icon="📊"
            ) 
            st.page_link(
            page="pages\prediccion.py",
            label="Predicciones 2026",
            icon="📉"
            ) 

df = cargar_datos()

