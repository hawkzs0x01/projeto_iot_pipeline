import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

st.set_page_config(page_title="Dashboard IoT Temperature", layout="wide")
st.title("🌡️ Monitoramento de Temperatura IoT")

DB_URL = "postgresql://postgres:secretpass@127.0.0.1:5432/postgres"
engine = create_engine(DB_URL)

@st.cache_data
def get_data(view_name):
    return pd.read_sql(f"SELECT * FROM {view_name}", engine)

try:
    with st.spinner("Conectando e processando..."):
        df_avg = get_data("avg_temp_por_dispositivo")
        df_local = get_data("leituras_por_local")
        df_max = get_data("max_temp_por_dia")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Média de Temperatura por Dispositivo")
        fig1 = px.bar(df_avg, x="device_id", y="avg_temp", color="device_id")
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("Distribuição: Interno vs Externo")
        fig2 = px.pie(df_local, values="total_leituras", names="out/in")
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Máxima de Temperatura por Dia")
    fig3 = px.line(df_max, x="data", y="max_temp")
    st.plotly_chart(fig3, use_container_width=True)
    
except Exception as e:
    st.error("Ops! Erro no processamento.")
    st.write(e)
