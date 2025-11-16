from flask import Flask, request, jsonify
from algoritmo_ruta import encontrar_ruta_sostenible # <- Importa tu código

# Inicializa la aplicación Flask
app = Flask(__name__)

@app.route('/api/ruta', methods=['POST'])
def obtener_ruta():
    data = request.json
    origen = data.get('origen')
    destino = data.get('destino')

    if not origen or not destino:
        return jsonify({"error": "Falta origen o destino"}), 400

    # 1. Calcular ruta sostenible (usando tu algoritmo)
    ruta_eco = encontrar_ruta_sostenible(origen, destino)

    if not ruta_eco:
        return jsonify({"error": "No se encontró ruta"}), 404

    # 2. Simulación de la ruta "más rápida" (coche) para comparar
    # (En una app real, calcularías esto con A* usando "distancia" como peso)
    ruta_rapida_simulada = {
        "ruta": ["A", "B", "D"], # Ruta de coche simulada
        "distancia_km": 11.0,
        "emisiones_co2_kg": 1.43 # (11km * 0.13 kg/km)
    }

    # 3. Devolver ambos resultados
    return jsonify({
        "ruta_eco": ruta_eco,
        "ruta_rapida": ruta_rapida_simulada
    })

if __name__ == '__main__':
    # Esto permite ejecutar el servidor con `python3 app.py`
    app.run(debug=True, port=5000)
    