import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def generar_resumen_barras():
    """
    MÓDULO DE RESUMEN EJECUTIVO:
    Genera un gráfico de barras simple para mostrar la proporción de clientes
    riesgosos vs. no riesgosos. Ideal para la primera página de un informe.
    """
    # 1. CARGA DE DATOS
    ruta_csv = os.path.join('data', 'processed', 'clientes_banco.csv')
    
    if not os.path.exists(ruta_csv):
        print(f"✘ Error: No se encontró el archivo en {ruta_csv}")
        return

    df = pd.read_csv(ruta_csv)

    # 2. CONFIGURACIÓN VISUAL
    plt.figure(figsize=(10, 6))
    sns.set_style("ticks")
    
    # Crear el gráfico de conteo
    # Mapeamos 0 a 'Confiable' y 1 a 'Riesgo' para que el gráfico se entienda solo
    df_plot = df.copy()
    df_plot['Estado'] = df_plot['es_riesgoso'].map({0: 'Confiable (Verde)', 1: 'Riesgo (Rojo)'})
    
    ax = sns.countplot(
        data=df_plot, 
        x='Estado', 
        palette={'Confiable (Verde)': '#2ecc71', 'Riesgo (Rojo)': '#e74c3c'},
        hue='Estado',
        legend=False
    )

    # 3. AÑADIR ETIQUETAS DE DATOS (Lógica de precisión)
    # Esto coloca el número de clientes encima de cada barra
    for p in ax.patches:
        ax.annotate(f'{int(p.get_height())}', 
                   (p.get_x() + p.get_width() / 2., p.get_height()), 
                   ha = 'center', va = 'center', 
                   xytext = (0, 9), 
                   textcoords = 'offset points',
                   fontsize=12, fontweight='bold')

    # 4. TÍTULOS Y ACABADOS
    plt.title('DISTRIBUCIÓN GENERAL DE LA CARTERA DE CLIENTES', fontsize=14, pad=15)
    plt.xlabel('Clasificación de Auditoría', fontsize=11)
    plt.ylabel('Cantidad de Clientes', fontsize=11)
    
    # Eliminar bordes innecesarios para un look más limpio
    sns.despine()
    
    plt.tight_layout()
    
    # Guardar resultado
    output_img = os.path.join('outputs', 'figures', 'resumen_barras_riesgo.png')
    plt.savefig(output_img)
    print(f"✅ Gráfico de barras guardado en: {output_img}")
    
    plt.show()

if __name__ == "__main__":
    generar_resumen_barras()