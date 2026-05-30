import streamlit as st
import plotly.express as px
from datos import generarMenu, df

generarMenu()

st.markdown("---")
st.markdown("<h4 style='color: #1B4F72;'>Tendencia de Productos</h4>", unsafe_allow_html=True)

# Top 20 productos del año completo
top_productos_tendencia = (
    df.groupby("DESCRIPCION")["VALOR_CIF_USD"]
    .sum()
    .sort_values(ascending=False)
    .head(20)
    .reset_index()
)

# Selector múltiple
productos_seleccionados = st.multiselect(
    "Selecciona los productos a comparar:",
    options=top_productos_tendencia["DESCRIPCION"].tolist(),
    default=top_productos_tendencia["DESCRIPCION"].tolist()[:3],
    format_func=lambda x: x[:50] + "..." if len(x) > 50 else x
)

if productos_seleccionados:
    # Filtrar y agrupar por mes
    df_tendencia = (
        df[df["DESCRIPCION"].isin(productos_seleccionados)]
        .groupby(["NUM_MES", "MES", "DESCRIPCION"])["VALOR_CIF_USD"]
        .sum()
        .reset_index()
        .sort_values("NUM_MES")
    )

    # Recortar nombres para la leyenda
    df_tendencia["PRODUCTO"] = df_tendencia["DESCRIPCION"].apply(
        lambda x: x[:35] + "..." if len(x) > 35 else x
    )

    # Gráfico de líneas
    fig_tendencia = px.line(
        df_tendencia,
        x="MES",
        y="VALOR_CIF_USD",
        color="PRODUCTO",
        title="Tendencia mensual de productos seleccionados",
        labels={"VALOR_CIF_USD": "Valor CIF (USD)", "MES": "Mes"},
        markers=True
    )

    fig_tendencia.update_layout(
        title_font_color="#1B4F72",
        title_font_size=18,
        plot_bgcolor="white",
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="#EEEEEE"),
        height=500,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.4
        )
    )

    st.plotly_chart(fig_tendencia, width="stretch")

else:
    st.warning("Selecciona al menos un producto para ver la tendencia.")
