import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def generar_grafico_riesgo():
    """
    MÓDULO DE VISUALIZACIÓN:
    Carga el dataset procesado y genera un mapa visual de la segmentación
    para facilitar la interpretación de los auditores.
    """
    # 1. CARGA DE DATOS DESDE EL ARCHIVO PROCESADO
    ruta_csv = os.path.join('data', 'processed', 'clientes_banco.csv')
    
    if not os.path.exists(ruta_csv):
        print(f"✘ Error: No se encontró el archivo en {ruta_csv}")
        print("Ejecuta primero 'credit_risk_ai.py' para generar los datos.")
        return

    df = pd.read_csv(ruta_csv)

    # 2. CONFIGURACIÓN DEL GRÁFICO
    plt.figure(figsize=(14, 8))
    sns.set_style("whitegrid")
    
    # Crear el Scatter Plot
    # El color (hue) representa el resultado de la IA/Reglas
    # El tamaño (size) representa la gravedad de las moras
    scatter = sns.scatterplot(
        data=df, 
        x='ingresos_mensuales', 
        y='monto_prestamo', 
        hue='es_riesgoso', 
        size='historial_moras', 
        sizes=(30, 300),
        palette={0: '#2ecc71', 1: '#e74c3c'}, 
        alpha=0.6
    )
    
    # 3. ANOTACIONES DE AUDITORÍA (Visualización de Reglas)
    # Línea de Redención ($5,200)
    plt.axvline(x=5200, color='#3498db', linestyle='--', linewidth=2, label='Umbral Redención ($5,200)')
    plt.text(5250, 28500, 'ZONA DE REDENCIÓN\n(Compensación por Ingreso)', color='#3498db', fontweight='bold')
    
    # 4. TÍTULOS Y FORMATO
    plt.title('MAPA ESTRATÉGICO DE RIESGO CREDITICIO', fontsize=16, pad=20)
    plt.xlabel('Ingresos Mensuales ($)', fontsize=12)
    plt.ylabel('Monto del Préstamo ($)', fontsize=12)
    plt.legend(title='Estado / Cantidad de Moras', bbox_to_anchor=(1.05, 1), loc='upper left')
    
    plt.tight_layout()
    
    # Guardar el gráfico como imagen para informes
    output_img = os.path.join('outputs', 'figures', 'mapa_riesgo.png')
    plt.savefig(output_img)
    print(f"✅ Gráfico exportado con éxito a: {output_img}")
    
    plt.show()

if __name__ == "__main__":
    generar_grafico_riesgo()