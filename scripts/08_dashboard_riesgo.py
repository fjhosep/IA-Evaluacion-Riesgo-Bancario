import streamlit as st
import pandas as pd
import numpy as np
import os
import joblib
import plotly.express as px
from datetime import datetime

# 1. CONFIGURACIÓN DE LA PÁGINA
st.set_page_config(
    page_title="IA Bank - Dashboard de Riesgo",
    page_icon="🏦",
    layout="wide"
)

# 2. CARGA DE RECURSOS (MODELO Y DATOS)
@st.cache_resource
def cargar_modelo():
    ruta_modelo = os.path.join('models', 'ia_riesgo_crediticio_v1.pkl')
    if os.path.exists(ruta_modelo):
        return joblib.load(ruta_modelo)
    return None

@st.cache_data
def cargar_datos():
    ruta_datos = os.path.join('data', 'processed', 'clientes_banco.csv')
    if os.path.exists(ruta_datos):
        return pd.read_csv(ruta_datos)
    return None

modelo = cargar_modelo()
df_cartera = cargar_datos()

# --- BARRA LATERAL: SIMULADOR DE CRÉDITO ---
st.sidebar.header("🕹️ Simulador de IA en Tiempo Real")
st.sidebar.markdown("Ajuste los datos para evaluar un nuevo cliente:")

input_ingresos = st.sidebar.number_input("Ingresos Mensuales ($)", 800, 15000, 3500)
input_score = st.sidebar.slider("Puntuación de Crédito (Score)", 300, 850, 650)
input_moras = st.sidebar.slider("Historial de Moras", 0, 10, 0)
input_edad = st.sidebar.number_input("Edad", 18, 80, 35)
input_prestamo = st.sidebar.number_input("Monto Solicitado ($)", 1000, 50000, 10000)

# Botón de Predicción
if st.sidebar.button("Evaluar Riesgo"):
    if modelo:
        # Preparar datos para el modelo (mismo orden que el entrenamiento)
        datos_nuevo = pd.DataFrame([[
            input_edad, input_ingresos, input_prestamo, input_moras, input_score
        ]], columns=['edad', 'ingresos_mensuales', 'monto_prestamo', 'historial_moras', 'puntuacion_score'])
        
        prediccion = modelo.predict(datos_nuevo)[0]
        probabilidad = modelo.predict_proba(datos_nuevo)[0][1]
        
        if prediccion == 1:
            st.sidebar.error(f"❌ RECHAZADO: Riesgo del {probabilidad*100:.1f}%")
        else:
            st.sidebar.success(f"✅ APROBADO: Probabilidad de pago alta")
    else:
        st.sidebar.warning("Cargue el modelo (.pkl) para predecir.")

# --- CUERPO PRINCIPAL ---
st.title("🏦 Dashboard de Inteligencia de Riesgo")
st.markdown(f"**Estado del Sistema:** Operativo | **Fecha:** {datetime.now().strftime('%d/%m/%Y')}")

if df_cartera is not None:
    # FILA 1: KPIs MÉTRICAS
    m1, m2, m3, m4 = st.columns(4)
    total_clientes = len(df_cartera)
    pct_riesgo = (df_cartera['es_riesgoso'].mean() * 100)
    ingreso_avg = df_cartera['ingresos_mensuales'].mean()
    
    m1.metric("Total Cartera", f"{total_clientes} Clientes")
    m2.metric("Índice de Riesgo", f"{pct_riesgo:.1f}%", delta=f"{pct_riesgo-20:.1f}% vs Mes Ant.", delta_color="inverse")
    m3.metric("Ingreso Promedio", f"${ingreso_avg:,.2f}")
    m4.metric("Préstamo Promedio", f"${df_cartera['monto_prestamo'].mean():,.2f}")

    # FILA 2: GRÁFICOS ESTRATÉGICOS
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.subheader("📊 Distribución de Riesgo por Ingresos")
        fig_scatter = px.scatter(
            df_cartera, x='ingresos_mensuales', y='puntuacion_score',
            color='es_riesgoso', color_continuous_scale=['#2ecc71', '#e74c3c'],
            labels={'es_riesgoso': 'Riesgo (1=Sí)'},
            title="Ingresos vs Score (Coloreado por Riesgo)"
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    with col_b:
        st.subheader("📈 Concentración de Morosidad")
        fig_hist = px.histogram(
            df_cartera, x='historial_moras', color='es_riesgoso',
            barmode='group', labels={'historial_moras': 'Nro de Moras'},
            color_discrete_map={0: '#2ecc71', 1: '#e74c3c'}
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    # FILA 3: AUDITORÍA DE LOGS
    st.subheader("🔍 Registro de Auditoría Reciente (Logs)")
    ruta_logs = 'logs'
    archivos_logs = [f for f in os.listdir(ruta_logs) if f.endswith('.log')] if os.path.exists(ruta_logs) else []
    
    if archivos_logs:
        ultimo_log = sorted(archivos_logs)[-1]
        with open(os.path.join(ruta_logs, ultimo_log), 'r') as f:
            lineas = f.readlines()
            st.text_area(f"Visualizando: {ultimo_log}", "".join(lineas[-10:]), height=150)
    else:
        st.info("No se encontraron registros de auditoría aún.")

else:
    st.warning("⚠️ No se encontró el dataset procesado. Por favor, ejecute los scripts de generación de datos.")

# Pie de página
st.markdown("---")
st.caption("Desarrollado por el Sistema de Inteligencia Bancaria - Auditoría de Sistemas IV")