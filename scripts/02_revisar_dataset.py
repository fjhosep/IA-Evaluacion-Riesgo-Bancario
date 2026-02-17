import pandas as pd
import numpy as np
import os

def generar_analisis_riesgo(n_clientes=1200):
    """
    Genera el dataset con lógica de redención por ingreso y realiza
    un análisis estadístico descriptivo exhaustivo para auditoría.
    """
    # 1. CONFIGURACIÓN DE DATOS (Parámetros Objetivos)
    np.random.seed(42)
    
    edad = np.random.randint(25, 65, n_clientes)
    
    # Ingresos con desviación controlada ($800) para evitar ruido excesivo
    ingresos = np.random.normal(3500, 800, n_clientes).clip(1200, 7500)
    
    # Préstamos en rango lógico de consumo
    monto_prestamo = np.random.uniform(5000, 30000, n_clientes)
    
    moras = np.random.randint(0, 7, n_clientes)
    puntuacion_score = np.random.randint(300, 851, n_clientes)

    df = pd.DataFrame({
        'id_cliente': range(1, n_clientes + 1),
        'edad': edad,
        'ingresos_mensuales': np.round(ingresos, 2),
        'monto_prestamo': np.round(monto_prestamo, 2),
        'historial_moras': moras,
        'puntuacion_score': puntuacion_score
    })

    # 2. LÓGICA DE NEGOCIO (Clasificación de Riesgo)
    df['es_riesgoso'] = 0
    
    for i in df.index:
        riesgo = False
        
        # REGLA 1: Redención (Ingreso > $5,200 compensa historial de moras > 4)
        if df.at[i, 'historial_moras'] > 4:
            if df.at[i, 'ingresos_mensuales'] < 5200:
                riesgo = True
        
        # REGLA 2: Score crítico
        if df.at[i, 'puntuacion_score'] < 400:
            riesgo = True
            
        # REGLA 3: Capacidad de pago (Préstamo > 8 veces el ingreso)
        if df.at[i, 'monto_prestamo'] > (df.at[i, 'ingresos_mensuales'] * 8):
            riesgo = True
            
        if riesgo:
            df.at[i, 'es_riesgoso'] = 1

    # 3. GUARDADO DE DATOS
    ruta_carpeta = os.path.join('data', 'processed')
    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta)
    df.to_csv(os.path.join(ruta_carpeta, 'clientes_banco.csv'), index=False)

    # 4. REPORTE ESTADÍSTICO INTEGRAL (Lo que solicitaste ver)
    print("="*70)
    print("📊 REPORTE DE ESTADÍSTICAS DESCRIPTIVAS (DATOS OBJETIVOS)")
    print("="*70)
    
    # A. Estadísticas Principales (Describe)
    columnas_clave = ['ingresos_mensuales', 'monto_prestamo', 'puntuacion_score', 'historial_moras']
    print("\n--- Estadísticas Principales ---")
    print(df[columnas_clave].describe().loc[['count', 'mean', 'std', 'min', '50%', 'max']])
    
    # B. Análisis por Segmento de Riesgo
    print("\n--- Comparativa por Segmento (0=Confiable, 1=Riesgoso) ---")
    resumen_segmentos = df.groupby('es_riesgoso').agg({
        'id_cliente': 'count',
        'ingresos_mensuales': 'mean',
        'monto_prestamo': 'mean'
    }).rename(columns={'id_cliente': 'Total_Clientes', 'ingresos_mensuales': 'Ingreso_Promedio'})
    print(resumen_segmentos)
    
    # C. Validación de Hipótesis: Redención
    moras_altas = df[df['historial_moras'] > 4]
    redimidos = moras_altas[moras_altas['es_riesgoso'] == 0]
    
    print("\n--- Análisis de Redención ---")
    print(f"Total de clientes con historial crítico (>4 moras): {len(moras_altas)}")
    print(f"Clientes que calificaron (Redimidos) por su alto ingreso: {len(redimidos)}")
    if len(moras_altas) > 0:
        print(f"Tasa de Redención: {(len(redimidos)/len(moras_altas)*100):.2f}%")
    
    return df

if __name__ == "__main__":
    generar_analisis_riesgo()