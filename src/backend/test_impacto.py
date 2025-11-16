from codecarbon import EmissionsTracker
from algoritmo_ruta import encontrar_ruta_sostenible
import time

def ejecutar_pruebas_carga():
    """Simula 1000 cálculos de ruta para medir el impacto."""
    print("Iniciando prueba de carga (1000 cálculos)...")
    for _ in range(1000):
        # Diferentes rutas para evitar que la caché falsee la prueba
        encontrar_ruta_sostenible("A", "E")
        encontrar_ruta_sostenible("B", "E")
        encontrar_ruta_sostenible("A", "D")
    print("Prueba de carga finalizada.")

# -----------------------------------------------------------------
# Configuración del Tracker de CodeCarbon
# -----------------------------------------------------------------
# 'output_file' guardará los resultados en un archivo CSV
# 'tracking_mode="process"' es más preciso para un script corto
tracker = EmissionsTracker(
    output_file="emissions.csv",
    tracking_mode="process" 
)

# Iniciar el seguimiento
tracker.start()
print("CodeCarbon Tracker iniciado...")

# Registrar el tiempo de inicio
inicio = time.time()

# Ejecutar la función que queremos medir
try:
    ejecutar_pruebas_carga()
except Exception as e:
    print(f"Error durante la prueba: {e}")
finally:
    # Detener el seguimiento y guardar resultados
    emisiones = tracker.stop()
    fin = time.time()
    
    print("...CodeCarbon Tracker detenido.")
    print("\n--- Resultados de la Prueba de Impacto ---")
    print(f"Prueba completada en: {fin - inicio:.2f} segundos")
    
    if emisiones:
        print(f"Emisiones de CO2eq generadas por esta prueba: {emisiones} kg")
    else:
        print("No se pudieron medir las emisiones (posiblemente la ejecución fue demasiado rápida).")
        
    print("Resultados completos guardados en: emissions.csv")
# -----------------------------------------------------------------