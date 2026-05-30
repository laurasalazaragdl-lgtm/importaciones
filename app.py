
import pandas as pd
import streamlit as st
from PIL import Image
import os
from datos import cargar_datos, generarMenu, df

#Configuracion de la pagina 
st.set_page_config(page_title= "Importaciones Tech",
                   page_icon="🧭",
                   layout="wide",
                   initial_sidebar_state="expanded",
                   menu_items={
                       "About": """
Laura salazar Agudelo\n 
Paula Perez Estrada\n 
Oswaldo Grajales Oritiz"""
                   }
                   )

generarMenu() #se llama la funcion para que se aplique }

# Contenido principal 

col_1, col_2, col_3 = st.columns(
    spec=[0.2,1,0.2],
    gap="small",
    vertical_alignment="center",
    border=False,
    width="stretch"
)

with col_2:

    # Título
    st.markdown("<h3 style='white-space: nowrap; color: #1F77B4;'>IMPORTACIONES TECH POR DEPARTAMENTO</h3>", unsafe_allow_html=True)

    # Texto de introducción
    st.write(
        """
Este proyecto tiene como proposito analizar los datos de las importaciones en colombia
a partir de la base de datos presentados por la dian https://www.dian.gov.co/dian/cifras/Paginas/Bases-Estadisticas-de-Comercio-Exterior-Importaciones-y-Exportaciones.aspx, Con base en ellos se realizaran 
proyecciones acerca de los productos mas importados, se identificaran los meses con mayor volumen de importaciones,
 y se determinar los departamentos con mayor actividad comercial. 

"""
    )

    # imagen 
    PATH = os.path.dirname(os.path.abspath(__file__)) + "/"
    imagen = Image.open(PATH + "Media/portada_dash.png")
    st.image(
    image=imagen,
    caption="Importaciones Colombia",
    width="stretch"
    )
    
    # Subtítulo 
    st.markdown("<h4 style='white-space: nowrap; color: #1F77B4;'>ANALISIS PRINCIPALES</h4>", unsafe_allow_html=True)

    # Texto de conceptualización
    st.markdown("""
    <p>
<span style= "color: #1F77B4; font-weight: bold;">1.</span> Top 10 departamentos importadores.

<span style= "color: #1F77B4; font-weight: bold;">2.</span> Participacion porcentual por departamento.

<span style= "color: #1F77B4; font-weight: bold;">3.</span> Principales paises de origen de las importaciones.

<span style= "color: #1F77B4; font-weight: bold;">4.</span> Productos mas importados.

<span style= "color: #1F77B4; font-weight: bold;">5.</span> Pronostico de importaciones para el año 2026.
""", unsafe_allow_html=True
 )
    
#DataFrame disponible para importar directamente
df = cargar_datos()