import networkx as nx

# 1. Crear un grafo de ejemplo (mapa de ciudad)
GrafoCiudad = nx.Graph()
GrafoCiudad.add_nodes_from(["A", "B", "C", "D", "E"])
GrafoCiudad.add_edges_from([
    ("A", "B", {"distancia": 5, "modo": "coche", "emisiones_km": 0.13}),
    ("A", "C", {"distancia": 10, "modo": "bici", "emisiones_km": 0}),
    ("B", "D", {"distancia": 6, "modo": "coche", "emisiones_km": 0.13}),
    ("B", "C", {"distancia": 4, "modo": "bus", "emisiones_km": 0.04}),
    ("C", "D", {"distancia": 3, "modo": "bici", "emisiones_km": 0}),
    ("C", "E", {"distancia": 7, "modo": "bus", "emisiones_km": 0.04}),
    ("D", "E", {"distancia": 2, "modo": "caminar", "emisiones_km": 0}),
])

def calcular_costo_emisiones(u, v, d):
    """Función de peso para A*. Prioriza bajas emisiones."""
    datos_arista = GrafoCiudad.get_edge_data(u, v)
    if not datos_arista:
        # Fallback por si la arista es multidireccional
        datos_arista = GrafoCiudad.get_edge_data(v, u)
        
    # Si no hay datos, penalizar
    if not datos_arista:
        return 99999 

    distancia = datos_arista.get('distancia', 1)
    emisiones_km = datos_arista.get('emisiones_km', 0.1) # Default a emisiones medias si falta
    
    # El "costo" es la emisión total de este segmento
    costo_emisiones = distancia * emisiones_km
    return costo_emisiones

def encontrar_ruta_sostenible(origen, destino):
    """
    Encuentra la ruta usando A* con nuestra heurística de emisiones.
    """
    try:
        # Usamos A* (eficiente) y le pasamos nuestra función de costo (sostenible)
        ruta = nx.astar_path(GrafoCiudad, origen, destino, heuristic=None, weight=calcular_costo_emisiones)
        
        # Calcular emisiones totales de la ruta encontrada
        emisiones_totales = 0
        distancia_total = 0
        for i in range(len(ruta) - 1):
            datos = GrafoCiudad.get_edge_data(ruta[i], ruta[i+1])
            distancia = datos['distancia']
            emisiones_totales += distancia * datos['emisiones_km']
            distancia_total += distancia

        return {
            "ruta": ruta,
            "distancia_km": round(distancia_total, 2),
            "emisiones_co2_kg": round(emisiones_totales, 2)
        }
    except nx.NetworkXNoPath:
        return None
        