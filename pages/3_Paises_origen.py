import streamlit as st
import plotly.express as px
from datos import cargar_datos
from app import generarMenu
generarMenu()

df = cargar_datos()

# Título
st.markdown("<h3 style='color: #1B4F72;'>Países de Origen</h3>", unsafe_allow_html=True)

# Filtro de mes
meses_opciones = ["Año completo"] + sorted(df["MES"].unique().tolist())
mes_seleccionado = st.selectbox("Selecciona el mes:", meses_opciones)

# Aplicar filtro ← esto faltaba
if mes_seleccionado == "Año completo":
    df_filtrado = df
else:
    df_filtrado = df[df["MES"] == mes_seleccionado]

# Agrupar top 10 países
top10_paises = (
    df_filtrado.groupby("PAIS_ORIGEN")["VALOR_CIF_USD"]
    .sum()
    .sort_values(ascending=True)
    .tail(10)
    .reset_index()
)

# Gráfico
fig = px.bar(
    top10_paises,
    x="VALOR_CIF_USD",
    y="PAIS_ORIGEN",
    orientation="h",
    title=f"Principales paises de origen - {mes_seleccionado}",
    labels={"VALOR_CIF_USD": "Valor CIF (USD)", "PAIS_ORIGEN": "País"},
    color="VALOR_CIF_USD",
    color_continuous_scale="Blues",
    text="VALOR_CIF_USD"
)

fig.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
fig.update_layout(
    title_font_color="#1B4F72",
    title_font_size=20,
    xaxis_title="Valor CIF (USD)",
    yaxis_title="País",
    xaxis=dict(showgrid=True, gridcolor="#EEEEEE"),
    yaxis=dict(showgrid=False),
    plot_bgcolor="white",
    showlegend=False
)

st.plotly_chart(fig, width="stretch")