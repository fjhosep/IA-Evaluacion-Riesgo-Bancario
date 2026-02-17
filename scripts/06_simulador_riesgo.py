import pandas as pd
import joblib
import os
import sys

def cargar_modelo():
    """Carga el modelo entrenado desde la carpeta models."""
    ruta_modelo = os.path.join('models', 'ia_riesgo_crediticio_v1.pkl')
    if not os.path.exists(ruta_modelo):
        print(f"❌ Error: No se encontró el modelo en {ruta_modelo}.")
        print("Por favor, ejecuta primero el orquestador (main.py) o el entrenador.")
        return None
    return joblib.load(ruta_modelo)

def obtener_datos_cliente():
    """Solicita datos al usuario con validaciones básicas."""
    print("\n" + "-"*50)
    print("📋 INGRESE LOS DATOS DEL NUEVO SOLICITANTE")
    print("-"*50)
    
    try:
        edad = int(input("1. Edad del cliente (años): "))
        ingresos = float(input("2. Ingresos mensuales ($): "))
        prestamo = float(input("3. Monto del préstamo solicitado ($): "))
        moras = int(input("4. Número de moras en el historial: "))
        score = int(input("5. Puntuación crediticia (300-850): "))
        
        # Creamos un diccionario con el mismo orden que el entrenamiento
        datos = {
            'edad': [edad],
            'ingresos_mensuales': [ingresos],
            'monto_prestamo': [prestamo],
            'historial_moras': [moras],
            'puntuacion_score': [score]
        }
        return pd.DataFrame(datos)
    except ValueError:
        print("❌ Error: Por favor, ingrese valores numéricos válidos.")
        return None

def ejecutar_simulador():
    print("="*60)
    print("🏛️ SISTEMA DE EVALUACIÓN DE CRÉDITO AUTOMATIZADO")
    print("="*60)

    # 1. Cargar el cerebro de la IA
    ia = cargar_modelo()
    if ia is None: return

    # 2. Obtener datos para evaluar
    nuevo_cliente = obtener_datos_cliente()
    if nuevo_cliente is None: return

    # 3. Realizar predicción
    # predict() nos da el resultado (0 o 1)
    # predict_proba() nos da la confianza del modelo
    resultado = ia.predict(nuevo_cliente)[0]
    probabilidades = ia.predict_proba(nuevo_cliente)[0]

    print("\n" + "*"*60)
    print("🔍 RESULTADO DEL ANÁLISIS DE RIESGO")
    print("*"*60)

    if resultado == 1:
        confianza = probabilidades[1] * 100
        print(f"🔴 ESTADO: RIESGO ALTO DETECTADO")
        print(f"📊 Probabilidad de Incumplimiento: {confianza:.2f}%")
        print("\n⚠️ RECOMENDACIÓN: Denegar solicitud o requerir aval adicional.")
    else:
        confianza = probabilidades[0] * 100
        print(f"🟢 ESTADO: CLIENTE CONFIABLE / RIESGO BAJO")
        print(f"📊 Nivel de Confianza: {confianza:.2f}%")
        print("\n✅ RECOMENDACIÓN: Proceder con la aprobación del crédito.")
    
    print("*"*60)

if __name__ == "__main__":
    while True:
        ejecutar_simulador()
        continuar = input("\n¿Desea evaluar a otro cliente? (s/n): ").lower()
        if continuar != 's':
            print("\nCerrando simulador. ¡Buen trabajo, Omar!")
            break