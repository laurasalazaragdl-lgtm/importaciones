import streamlit as st
import plotly.express as px
import requests
from datos import generarMenu, df
import pandas as pd

generarMenu()

st.markdown("<h3 style='color: #1B4F72;'>Top 10 Departamentos Importadores</h3>", unsafe_allow_html=True)

# Filtro de mes
meses_opciones = ["Año completo"] + sorted(df["MES"].unique().tolist())
mes_seleccionado = st.selectbox("Selecciona el mes:", meses_opciones)

if mes_seleccionado == "Año completo":
    df_filtrado = df
else:
    df_filtrado = df[df["MES"] == mes_seleccionado]

# Agrupar por departamento
df_deptos = (
    df_filtrado.groupby("DEPARTAMENTO_DESTINO")["VALOR_CIF_USD"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

# Calcular participación porcentual
total_nacional = df_deptos["VALOR_CIF_USD"].sum()
df_deptos["PARTICIPACION"] = (df_deptos["VALOR_CIF_USD"] / total_nacional * 100).round(2)

# Top 10
top10 = df_deptos.head(10)

# ── Dos columnas ──
col_barras, col_dona = st.columns([1, 1])

with col_barras:
    st.markdown("<h4 style='color: #1B4F72;'>Ranking Top 10</h4>", unsafe_allow_html=True)
    fig_barras = px.bar(
        top10.sort_values("VALOR_CIF_USD", ascending=True),
        x="VALOR_CIF_USD",
        y="DEPARTAMENTO_DESTINO",
        orientation="h",
        text="VALOR_CIF_USD",
        color="VALOR_CIF_USD",
        color_continuous_scale="RdYlGn_r",
        labels={"VALOR_CIF_USD": "Valor CIF (USD)", "DEPARTAMENTO_DESTINO": "Departamento"}
    )
    fig_barras.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
    fig_barras.update_layout(
        plot_bgcolor="white",
        showlegend=False,
        height=400,
        xaxis=dict(showgrid=True, gridcolor="#EEEEEE"),
        yaxis=dict(showgrid=False)
    )
    st.plotly_chart(fig_barras, width="stretch")

with col_dona:
    st.markdown("<h4 style='color: #1B4F72;'>Participación Porcentual</h4>", unsafe_allow_html=True)
    fig_dona = px.pie(
        top10,
        values="VALOR_CIF_USD",
        names="DEPARTAMENTO_DESTINO",
        hole=0.5,
        color_discrete_sequence=px.colors.sequential.Blues_r
    )
    fig_dona.update_traces(texttemplate="%{label}<br>%{percent}")
    fig_dona.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig_dona, width="stretch")

# ── Mapa Colombia ──
st.markdown("<h4 style='color: #1B4F72;'>Mapa de Importaciones</h4>", unsafe_allow_html=True)

@st.cache_data
def cargar_geojson():
    url = "https://gist.githubusercontent.com/john-guerra/43c7656821069d00dcbc/raw/be6a6e239cd5b5b803c6e7c2ec405b793a9064dd/Colombia.geo.json"
    return requests.get(url).json()

colombia_geo = cargar_geojson()

mapeo_nombres = {
    "BOGOTA DC": "SANTAFE DE BOGOTA D.C",
    "SAN ANDRES": "ARCHIPIELAGO DE SAN ANDRES PROVIDENCIA Y SANTA CATALINA",
    "DEPARTAMENTOS VARIOS": None
}

# Todos los departamentos del GeoJSON
todos_deptos = [f["properties"]["NOMBRE_DPT"] for f in colombia_geo["features"]]

# Top 10 con mapeo
df_mapa_top10 = top10.copy()
df_mapa_top10["DEPARTAMENTO_GEO"] = df_mapa_top10["DEPARTAMENTO_DESTINO"].replace(mapeo_nombres)
df_mapa_top10 = df_mapa_top10[df_mapa_top10["DEPARTAMENTO_GEO"].notna()]

# Departamentos que NO están en el top 10 → valor 0
top10_nombres = df_mapa_top10["DEPARTAMENTO_GEO"].tolist()
deptos_restantes = [d for d in todos_deptos if d not in top10_nombres]

df_restantes = pd.DataFrame({
    "DEPARTAMENTO_GEO": deptos_restantes,
    "VALOR_CIF_USD": [0] * len(deptos_restantes),
    "PARTICIPACION": [0] * len(deptos_restantes)
})

# Unir top 10 + restantes
df_mapa_completo = pd.concat([df_mapa_top10[["DEPARTAMENTO_GEO", "VALOR_CIF_USD", "PARTICIPACION"]], df_restantes], ignore_index=True)

# Mapa
fig_mapa = px.choropleth(
    df_mapa_completo,
    geojson=colombia_geo,
    locations="DEPARTAMENTO_GEO",
    featureidkey="properties.NOMBRE_DPT",
    color="VALOR_CIF_USD",
    color_continuous_scale=[
            [0, "#DFE6ED"],     # gris claro para los que no están
            [0.001, "#EAECEE"], # gris claro
            [0.01, "#DB2612"],  # rojo claro
            [0.3, "#E6A628"],   # rojo medio  
            [0.7, "#C8E018"],   # rojo fuerte
            [0.75, "#358B20"],
            [1, "#7AF292"]      # rojo muy oscuro para el mayor
            ],
    hover_name="DEPARTAMENTO_GEO",
    hover_data={"VALOR_CIF_USD": ":$,.0f", "PARTICIPACION": ":.2f"},
    title=f"Top 10 Departamentos - {mes_seleccionado}",
    labels={"VALOR_CIF_USD": "Valor CIF (USD)"}
)

fig_mapa.update_geos(fitbounds="locations", visible=False)
fig_mapa.update_layout(
    title_font_color="#1B4F72",
    title_font_size=18,
    height=550,
    margin=dict(l=0, r=0, t=40, b=0)
)

st.plotly_chart(fig_mapa, width="stretch")