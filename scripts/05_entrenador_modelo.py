import pandas as pd
import numpy as np
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix

def entrenar_cerebro_riesgo():
    """
    Carga los datos procesados, entrena un modelo de Random Forest 
    y guarda el resultado para su uso en producción.
    """
    print("="*70)
    print("🤖 FASE 05: ENTRENAMIENTO DEL MODELO DE INTELIGENCIA ARTIFICIAL")
    print("="*70)

    # 1. CARGA DE DATOS DESDE LA CARPETA PROCESADA
    ruta_datos = os.path.join('data', 'processed', 'clientes_banco.csv')
    
    if not os.path.exists(ruta_datos):
        print(f"❌ Error crítico: No se encontró el dataset en {ruta_datos}")
        return

    df = pd.read_csv(ruta_datos)

    # 2. PREPARACIÓN DE CARACTERÍSTICAS (Features) Y OBJETIVO (Target)
    # Eliminamos el ID del cliente ya que es una variable administrativa, no financiera.
    X = df.drop(['id_cliente', 'es_riesgoso'], axis=1)
    y = df['es_riesgoso']

    # 3. DIVISIÓN DEL DATASET (80% Entrenamiento, 20% Prueba)
    # El random_state=42 asegura que los resultados sean auditables y repetibles.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    # 4. CONFIGURACIÓN DEL MODELO (Random Forest Classifier)
    # Utilizamos 100 árboles de decisión para mayor estabilidad en la predicción.
    modelo_ia = RandomForestClassifier(n_estimators=100, random_state=42)
    
    print("\n[PROCESO] Iniciando el entrenamiento del Bosque Aleatorio...")
    modelo_ia.fit(X_train, y_train)
    print("✅ Entrenamiento completado satisfactoriamente.")

    # 5. EVALUACIÓN DE RENDIMIENTO
    predicciones = modelo_ia.predict(X_test)
    
    print("\n" + "-"*30)
    print("📋 REPORTE DE CALIDAD DEL MODELO")
    print("-"*30)
    # El classification_report nos da F1-Score, Precision y Recall.
    print(classification_report(y_test, predicciones))

    # 6. EXPLICABILIDAD (Importancia de las Variables)
    # Calculamos qué tanto influyó cada columna en la decisión final de la IA.
    importancias = pd.DataFrame({
        'Variable_Financiera': X.columns,
        'Nivel_de_Influencia': modelo_ia.feature_importances_
    }).sort_values(by='Nivel_de_Influencia', ascending=False)

    print("\n🧠 ANÁLISIS DE IMPORTANCIA (Criterios de la IA):")
    print(importancias.to_string(index=False))

    # 7. PERSISTENCIA Y EXPORTACIÓN DEL MODELO
    # Creamos la carpeta de modelos si no existe para guardar el archivo .pkl
    ruta_modelos = 'models'
    if not os.path.exists(ruta_modelos):
        os.makedirs(ruta_modelos)
    
    archivo_modelo = os.path.join(ruta_modelos, 'ia_riesgo_crediticio_v1.pkl')
    joblib.dump(modelo_ia, archivo_modelo)
    
    print(f"\n💾 EXPORTACIÓN: Modelo guardado con éxito en: {archivo_modelo}")
    print("="*70)

if __name__ == "__main__":
    entrenar_cerebro_riesgo()