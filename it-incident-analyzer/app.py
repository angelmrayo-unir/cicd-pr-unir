from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from analyzer import (
    load_data,
    calculate_metrics,
    filter_data,
    group_incidents,
)

BASE_DIR = Path(__file__).resolve().parent

MAGENTA = "#E01E70"
TURQUOISE = "#00B6B0"
GRAY = "#7F7F7F"
YELLOW = "#FCD900"

COLORS = [TURQUOISE, MAGENTA, YELLOW, GRAY, "#405B73"]

st.set_page_config(
    page_title="IT Incident Analyzer",
    page_icon="📊",
    layout="wide",
)

st.title("IT Incident Analyzer")
st.subheader("Dashboard de gestión de incidentes TI")

st.caption(
    "Proyecto académico | UNIR | "
    "Entornos de Integración y Entrega Continua"
)

st.info(
    "El conjunto de datos predeterminado contiene "
    "información ficticia para fines académicos."
)

st.sidebar.header("Configuración y filtros")

uploaded = st.sidebar.file_uploader(
    "Cargar archivo de incidentes",
    type=["csv"],
)

try:
    source = (
        uploaded if uploaded is not None
        else BASE_DIR / "data" / "incidents.csv"
    )

    df = load_data(source)

except Exception as error:
    st.error(f"No fue posible cargar los datos: {error}")
    st.stop()

services = sorted(df["service"].unique().tolist())
priorities = ["Crítica", "Alta", "Media", "Baja"]
statuses = ["Resuelto", "Abierto", "En proceso"]

selected_services = st.sidebar.multiselect(
    "Servicio tecnológico",
    services,
    default=services,
)

selected_priorities = st.sidebar.multiselect(
    "Prioridad",
    priorities,
    default=priorities,
)

selected_statuses = st.sidebar.multiselect(
    "Estado",
    statuses,
    default=statuses,
)

filtered = filter_data(
    df,
    selected_services,
    selected_priorities,
    selected_statuses,
)

metrics = calculate_metrics(filtered)


def percentage(value):
    return f"{value:.2f}%" if value is not None else "N/D"


def hours(value):
    return f"{value:.2f} h" if value is not None else "N/D"


st.header("Indicadores operativos")

col1, col2, col3 = st.columns(3)

col1.metric("Incidentes registrados", metrics["total"])
col2.metric("Incidentes resueltos", metrics["resolved"])
col3.metric("Tasa de resolución",
            percentage(metrics["resolution_rate"]))

col4, col5, col6 = st.columns(3)

col4.metric("Cumplimiento SLA",
            percentage(metrics["sla_rate"]))
col5.metric("Backlog pendiente", metrics["backlog"])
col6.metric("MTTR", hours(metrics["mttr"]))

st.metric("Incidentes críticos", metrics["critical"])

st.divider()

if filtered.empty:
    st.warning("No existen incidentes para los filtros seleccionados.")
    st.stop()

st.header("Análisis de incidentes")

left, right = st.columns(2)

with left:
    service_data = group_incidents(filtered, "service")

    fig = px.bar(
        service_data,
        x="Incidentes",
        y="service",
        orientation="h",
        color="service",
        color_discrete_sequence=COLORS,
        text="Incidentes",
        title="Incidentes por servicio",
        labels={"service": "Servicio"},
    )

    fig.update_layout(
        showlegend=False,
        yaxis={"categoryorder": "total ascending"},
    )

    st.plotly_chart(fig)

with right:
    status_data = group_incidents(filtered, "status")

    fig = px.pie(
        status_data,
        names="status",
        values="Incidentes",
        hole=0.60,
        title="Estado de incidentes",
        color="status",
        color_discrete_map={
            "Resuelto": TURQUOISE,
            "Abierto": MAGENTA,
            "En proceso": YELLOW,
        },
    )

    st.plotly_chart(fig)

left, right = st.columns(2)

with left:
    priority_data = group_incidents(filtered, "priority")

    fig = px.bar(
        priority_data,
        x="priority",
        y="Incidentes",
        color="priority",
        text="Incidentes",
        title="Distribución por prioridad",
        category_orders={"priority": priorities},
        color_discrete_map={
            "Crítica": MAGENTA,
            "Alta": YELLOW,
            "Media": TURQUOISE,
            "Baja": GRAY,
        },
        labels={"priority": "Prioridad"},
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(fig)

with right:
    if metrics["resolved"] > 0:
        sla_data = pd.DataFrame({
            "Resultado": ["Dentro del SLA", "Fuera del SLA"],
            "Incidentes": [
                metrics["sla_compliant"],
                metrics["sla_breached"],
            ],
        })

        fig = px.pie(
            sla_data,
            names="Resultado",
            values="Incidentes",
            hole=0.60,
            title="Cumplimiento de SLA",
            color="Resultado",
            color_discrete_map={
                "Dentro del SLA": TURQUOISE,
                "Fuera del SLA": MAGENTA,
            },
        )

        st.plotly_chart(fig)
    else:
        st.info("No existen incidentes resueltos para calcular el SLA.")

st.divider()

st.header("Tendencia de incidentes")

trend = (
    filtered.assign(
        Fecha=filtered["created_at"].dt.date
    )
    .groupby("Fecha")
    .size()
    .reset_index(name="Incidentes")
)

fig = px.line(
    trend,
    x="Fecha",
    y="Incidentes",
    markers=True,
    title="Incidentes registrados por fecha",
)

fig.update_traces(line_color=TURQUOISE)

st.plotly_chart(fig)

st.divider()

st.header("Detalle de incidentes")

st.dataframe(
    filtered,
    hide_index=True,
)

st.download_button(
    label="Descargar incidentes filtrados (CSV)",
    data=filtered.to_csv(index=False).encode("utf-8-sig"),
    file_name="incidentes_filtrados.csv",
    mime="text/csv",
)

st.download_button(
    label="Descargar indicadores (CSV)",
    data=pd.DataFrame([metrics])
    .to_csv(index=False)
    .encode("utf-8-sig"),
    file_name="indicadores_ti.csv",
    mime="text/csv",
)

st.sidebar.divider()
st.sidebar.caption("IT Incident Analyzer | Versión 1.0")
st.sidebar.caption("Proyecto académico UNIR")
