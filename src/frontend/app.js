// Espera a que todo el contenido HTML esté cargado
document.addEventListener('DOMContentLoaded', () => {

    // 1. Encuentra el formulario en el HTML
    const rutaForm = document.getElementById('rutaForm');
    
    // 2. Escucha el evento "submit" (cuando el usuario presiona el botón)
    rutaForm.addEventListener('submit', async (e) => {
        
        // 3. Previene que la página se recargue (comportamiento normal de un formulario)
        e.preventDefault();
        
        // 4. Obtiene los valores de los campos de texto
        const origen = document.getElementById('origen').value;
        const destino = document.getElementById('destino').value;
        const resultadosDiv = document.getElementById('resultados');
        
        // Muestra un mensaje de carga (buena práctica de UX)
        resultadosDiv.innerHTML = "<p>Calculando...</p>";

        try {
            // 5. Llama a tu servidor (backend) en la URL /api/ruta
            //    Esta es la parte clave: el frontend habla con el backend
            const response = await fetch('http://127.0.0.1:5000/api/ruta', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ origen, destino }) // Envía los datos como JSON
            });

            if (!response.ok) {
                // Si el servidor da un error, muéstralo
                throw new Error('Error en la respuesta del servidor');
            }

            // 6. Convierte la respuesta del servidor (que es JSON) en un objeto
            const data = await response.json();
            
            // 7. Calcula el ahorro (Transparencia - Responsabilidad Social)
            const ahorro = (data.ruta_rapida.emisiones_co2_kg - data.ruta_eco.emisiones_co2_kg).toFixed(2);

            // 8. Construye el HTML con los resultados y lo muestra
            resultadosDiv.innerHTML = `
                <h2>Resultados:</h2>
                
                <div class="ruta-eco">
                    <h3>Ruta Eco Recomendada</h3>
                    <p><strong>Ruta:</strong> ${data.ruta_eco.ruta.join(' &rarr; ')}</p>
                    <p><strong>Distancia:</strong> ${data.ruta_eco.distancia_km} km</p>
                    <p><strong>Emisiones:</strong> ${data.ruta_eco.emisiones_co2_kg} kg CO2</p>
                </div>
                
                <div class="ruta-rapida">
                    <h3>Comparación (Ruta Rápida)</h3>
                    <p><strong>Ruta:</strong> ${data.ruta_rapida.ruta.join(' &rarr; ')}</p>
                    <p><strong>Emisiones:</strong> ${data.ruta_rapida.emisiones_co2_kg} kg CO2</p>
                </div>
                
                <p class="ahorro">¡Al tomar esta ruta ahorraste ${ahorro} kg de CO2!</p>
            `;

        } catch (error) {
            // Manejo de errores (si el servidor no responde)
            resultadosDiv.innerHTML = `<p style="color: red;">Error: No se pudo conectar con el servidor. ¿Está el backend ejecutándose?</p>`;
        }
    });
});