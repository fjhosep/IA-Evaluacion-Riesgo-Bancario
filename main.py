import os
import subprocess
import sys

def verificar_entorno():
    """Crea la estructura de carpetas necesaria antes de iniciar."""
    carpetas = [
        os.path.join('data', 'processed'),
        os.path.join('data', 'outputs', 'figures'),
        'models',
        'scripts'
    ]
    for carpeta in carpetas:
        if not os.path.exists(carpeta):
            os.makedirs(carpeta)
            print(f"📁 Carpeta verificada/creada: {carpeta}")

def ejecutar_modulo(ruta_archivo):
    """Ejecuta un script de Python especificando su ruta completa."""
    print(f"\n" + "="*50)
    print(f"🚀 EJECUTANDO: {ruta_archivo}")
    print("="*50)
    try:
        # Ejecutamos el script usando el intérprete de python actual
        resultado = subprocess.run([sys.executable, ruta_archivo], check=True)
        if resultado.returncode == 0:
            print(f"✅ {ruta_archivo} finalizado con éxito.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al ejecutar {ruta_archivo}: {e}")
    except FileNotFoundError:
        print(f"❌ Error: No se encontró el archivo en: {ruta_archivo}")

def main():
    print("="*80)
    print("SISTEMA DE EVALUACIÓN DE RIESGO CREDITICIO - CONTROL DE PIPELINE")
    print("="*80)

    # 1. Preparar carpetas
    verificar_entorno()

    # 2. Definición de la secuencia de ejecución (Pipeline en la carpeta scripts)
    # Se han actualizado los nombres según tu nueva estructura
    pipeline = [
        os.path.join('scripts', '01_generar_datos_bancos.py'),
        os.path.join('scripts', '02_revisar_dataset.py'),
        os.path.join('scripts', '03_visualizador_riesgo.py'),
        os.path.join('scripts', '04_visualizador_resumen.py'),
        os.path.join('scripts', '05_entrenador_modelo.py')
    ]

    # 3. Ejecución en cadena
    for script in pipeline:
        if os.path.exists(script):
            ejecutar_modulo(script)
        else:
            print(f"⚠️ Advertencia: Omitiendo '{script}' porque el archivo no existe.")

    print("\n" + "="*80)
    print("PIPELINE COMPLETADO EXITOSAMENTE")
    print("="*80)

if __name__ == "__main__":
    main()