import logging
import os
from datetime import datetime

def configurar_auditoria():
    """
    Configura el sistema de archivos para guardar los registros de la IA.
    """
    # 1. Crear carpeta de logs si no existe
    ruta_logs = 'logs'
    if not os.path.exists(ruta_logs):
        os.makedirs(ruta_logs)
    
    # 2. Definir nombre del archivo (un archivo por mes para orden)
    nombre_archivo = f"auditoria_riesgo_{datetime.now().strftime('%Y_%m')}.log"
    ruta_completa = os.path.join(ruta_logs, nombre_archivo)
    
    # 3. Configurar el formato del log
    # Formato: [FECHA HORA] [NIVEL] MENSAJE
    logging.basicConfig(
        filename=ruta_completa,
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    return ruta_completa

def registrar_prediccion(usuario_id, datos_cliente, resultado):
    """
    Guarda una entrada en el log cada vez que la IA evalúa a un cliente.
    
    Args:
        usuario_id (str): ID del empleado/sistema que hace la consulta.
        datos_cliente (dict): Diccionario con Ingresos, Score, etc.
        resultado (str): 'Aprobado' o 'Rechazado'.
    """
    mensaje = (
        f"USER: {usuario_id} | "
        f"DATA: {datos_cliente} | "
        f"VERDICT: {resultado}"
    )
    
    # Registrar como información general
    logging.info(mensaje)
    
    # Si es rechazado por alto riesgo, podríamos registrarlo como un aviso especial
    if resultado == "RECHAZADO":
        logging.warning(f"ALERTA_RIESGO: Cliente evaluado como peligroso por {usuario_id}")

# --- PRUEBA DEL MÓDULO ---
if __name__ == "__main__":
    # Iniciamos configuración
    archivo = configurar_auditoria()
    print(f"Sistema de log activado en: {archivo}")
    
    # Simulamos un par de consultas de auditoría
    cliente_test_1 = {"ingresos": 5500, "score": 720, "moras": 0}
    registrar_prediccion("OFICIAL_CREDITO_01", cliente_test_1, "APROBADO")
    
    cliente_test_2 = {"ingresos": 1200, "score": 350, "moras": 5}
    registrar_prediccion("OFICIAL_CREDITO_01", cliente_test_2, "RECHAZADO")
    
    print("Simulación de auditoría completada. Revisa la carpeta /logs.")