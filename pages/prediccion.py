import streamlit as st
import pandas as pd
from prophet import Prophet
import plotly.express as px

from datos import generarMenu, df

# CONFIGURACIÓN
generarMenu()

st.markdown(
    "<h2 style='color:#1B4F72;'>Predicción de Importaciones 2026</h2>",
    unsafe_allow_html=True
)

st.write(
    "Modelo predictivo basado en el comportamiento mensual de las importaciones realizadas en 2025."
)

# DICCIONARIO DE MESES EN ESPAÑOL
meses_es = {
    "January": "Enero",
    "February": "Febrero",
    "March": "Marzo",
    "April": "Abril",
    "May": "Mayo",
    "June": "Junio",
    "July": "Julio",
    "August": "Agosto",
    "September": "Septiembre",
    "October": "Octubre",
    "November": "Noviembre",
    "December": "Diciembre"
}

# VALIDACIÓN DE DATOS
st.write(f"Total registros cargados: {len(df):,}")

# AGRUPAR IMPORTACIONES POR MES
df_mes = (
    df.groupby("NUM_MES")["VALOR_CIF_USD"]
    .sum()
    .reset_index()
)

# CREAR FECHA PARA PROPHET
df_mes["ds"] = pd.to_datetime({
    "year": 2025,
    "month": df_mes["NUM_MES"],
    "day": 1
})

df_mes["y"] = df_mes["VALOR_CIF_USD"]

df_prophet = df_mes[["ds", "y"]]

# TABLA HISTÓRICA
st.subheader("Importaciones agrupadas por mes")

tabla_meses = df_prophet.copy()

tabla_meses.columns = [
    "Mes",
    "Valor importado (USD)"
]

tabla_meses["Mes"] = (
    tabla_meses["Mes"]
    .dt.strftime("%B %Y")
)

for en, es in meses_es.items():
    tabla_meses["Mes"] = tabla_meses["Mes"].str.replace(
        en,
        es,
        regex=False
    )

st.dataframe(
    tabla_meses.style.format({
        "Valor importado (USD)": "${:,.0f}"
    }),
    width="stretch"
)

# ENTRENAR MODELO
modelo = Prophet()

modelo.fit(df_prophet)

# GENERAR FECHAS FUTURAS
future = modelo.make_future_dataframe(
    periods=12,
    freq="ME"
)

# PREDICCIÓN
forecast = modelo.predict(future)

# FILTRAR 2026
pred_2026 = forecast[
    forecast["ds"].dt.year == 2026
]

# MES CON MAYOR IMPORTACIÓN
mes_max = pred_2026.loc[
    pred_2026["yhat"].idxmax()
]

mes_proyectado = mes_max["ds"].strftime("%B %Y")

for en, es in meses_es.items():
    mes_proyectado = mes_proyectado.replace(en, es)

st.success(
    f"📈 El mes con mayor importación proyectada para 2026 es "
    f"{mes_proyectado}, con un valor estimado de "
    f"USD {mes_max['yhat']:,.0f}"
)

# TABLA DE PREDICCIÓN
st.subheader("Predicción mensual 2026")

tabla_prediccion = pred_2026[
    ["ds", "yhat", "yhat_lower", "yhat_upper"]
].copy()

tabla_prediccion.columns = [
    "Mes",
    "Valor proyectado (USD)",
    "Valor mínimo esperado (USD)",
    "Valor máximo esperado (USD)"
]

tabla_prediccion["Mes"] = (
    tabla_prediccion["Mes"]
    .dt.strftime("%B %Y")
)

for en, es in meses_es.items():
    tabla_prediccion["Mes"] = tabla_prediccion["Mes"].str.replace(
        en,
        es,
        regex=False
    )

st.dataframe(
    tabla_prediccion.style.format({
        "Valor proyectado (USD)": "${:,.0f}",
        "Valor mínimo esperado (USD)": "${:,.0f}",
        "Valor máximo esperado (USD)": "${:,.0f}"
    }),
    width="stretch"
)

# GRÁFICA DE PREDICCIÓN

st.subheader("Proyección de importaciones")

fig = px.line(
    forecast,
    x="ds",
    y="yhat",
    title="Predicción de importaciones para 2026"
)

# Datos reales

fig.add_scatter(
    x=df_prophet["ds"],
    y=df_prophet["y"],
    mode="lines+markers",
    name="Datos reales"
)

fig.update_layout(
    xaxis_title="Fecha",
    yaxis_title="Valor importado (USD)"
)

st.plotly_chart(
    fig,
    width="stretch"
)


