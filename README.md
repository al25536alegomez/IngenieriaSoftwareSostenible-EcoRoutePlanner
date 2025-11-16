# IngenieriaSoftwareSostenible-EcoRoutePlanner
Desarrollar una aplicación que calcule la ruta óptima para un viaje, priorizando la minimización de la huella de carbono y el consumo energético, promoviendo el uso de transporte sostenible.



# Proyecto Final: EcoRoute Planner (Ingeniería de Software Sostenible)

## 1. Descripción del Proyecto

EcoRoute Planner es una aplicación web ligera diseñada para calcular rutas de transporte priorizando la **mínima huella de carbono** sobre la velocidad o distancia.

### Objetivo
El objetivo es aplicar los principios de la Ingeniería de Software Sostenible para desarrollar una solución funcional que no solo promueva un comportamiento sostenible en el usuario (rutas ecológicas), sino que también sea sostenible en su propio diseño y operación (código eficiente, bajo consumo de recursos).

### Características Principales
* **Cálculo de Ruta Sostenible:** Utiliza un algoritmo A* modificado cuyo "peso" es la emisión de CO2 en lugar de la distancia.
* **Comparativa de Impacto:** Muestra al usuario cuántas emisiones ahorra al elegir la ruta "Eco" en comparación con una ruta estándar (coche).
* **Diseño de Bajo Impacto:** Backend en Python (Flask) con arquitectura ligera, listo para despliegue en Serverless (FaaS) para minimizar el consumo de energía en reposo.
* **Frontend Accesible:** Interfaz de usuario diseñada siguiendo las pautas WCAG para inclusión social.