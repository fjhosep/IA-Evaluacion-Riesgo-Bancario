import pandas as pd
import numpy as np
import os

def crear_dataset_riesgo(n_clientes=1200):
    """
    Genera un archivo CSV con datos simulados de clientes bancarios
    y lo almacena en la ruta profesional data/processed.
    """
    # Fijamos la semilla para que los datos aleatorios sean siempre los mismos
    np.random.seed(42)
    
    print(f"Iniciando generación de datos para {n_clientes} clientes...")

    # 1. GENERACIÓN DE VARIABLES BASE
    # Edad: Clientes entre 18 y 75 años
    edad = np.random.randint(18, 76, n_clientes)
    
    # Ingresos Mensuales: Promedio de $2500 con una distribución normal
    ingresos = np.random.normal(2500, 1200, n_clientes).clip(500, 10000)
    
    # Monto Solicitado: Entre $1000 y $50000
    monto_prestamo = np.random.uniform(1000, 50000, n_clientes)
    
    # Historial de Moras: Veces que se retrasó en pagos (0 a 6)
    moras = np.random.randint(0, 7, n_clientes)
    
    # Puntuación de Crédito (Score): Escala estándar de 300 a 850
    puntuacion_score = np.random.randint(300, 851, n_clientes)

    # 2. CREACIÓN DEL DATAFRAME
    df = pd.DataFrame({
        'id_cliente': range(1, n_clientes + 1),
        'edad': edad,
        'ingresos_mensuales': np.round(ingresos, 2),
        'monto_prestamo': np.round(monto_prestamo, 2),
        'historial_moras': moras,
        'puntuacion_score': puntuacion_score
    })

    # 3. LÓGICA DE NEGOCIO (ETIQUETADO DE RIESGO)
    # Definimos las condiciones que determinan si un cliente es riesgoso (1) o no (0)
    df['es_riesgoso'] = 0
    condiciones = (
        (df['historial_moras'] > 3) | 
        (df['puntuacion_score'] < 450) | 
        (df['monto_prestamo'] > df['ingresos_mensuales'] * 10)
    )
    df.loc[condiciones, 'es_riesgoso'] = 1

    # 4. GESTIÓN DE CARPETAS Y GUARDADO (Ruta: data/processed)
    ruta_carpeta = os.path.join('data', 'processed')
    
    # Creamos la carpeta de forma recursiva si no existe
    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta)
        print(f"[SISTEMA] Directorio creado exitosamente: {ruta_carpeta}")
    
    ruta_archivo = os.path.join(ruta_carpeta, 'clientes_banco.csv')
    df.to_csv(ruta_archivo, index=False, encoding='utf-8')
    
    print(f"✅ Proceso completado. Dataset guardado en: {ruta_archivo}")
    print(f"📊 Auditoría rápida: {df['es_riesgoso'].sum()} casos de riesgo detectados.")
    
    return df

if __name__ == "__main__":
    crear_dataset_riesgo()