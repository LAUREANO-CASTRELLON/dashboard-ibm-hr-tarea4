# Dashboard de rotación de personal | IBM HR Analytics

## Descripción
Este proyecto convierte los resultados del análisis exploratorio desarrollado en la Tarea 3 en un tablero interactivo para una audiencia no especializada. Se utiliza el conjunto **IBM HR Analytics – Employee Attrition & Performance**, que contiene 1.470 registros y 35 variables relacionadas con características demográficas y laborales.

El tablero permite explorar la condición de rotación y el ingreso mensual mediante filtros dinámicos. Presenta indicadores descriptivos, tres visualizaciones y el resultado de la prueba t de Welch realizada en la Tarea 3. Los resultados son descriptivos y no permiten establecer causalidad.

## Hallazgos principales
- 1.233 empleados (83,9 %) permanecen y 237 (16,1 %) registran salida.
- El ingreso mensual medio del grupo que salió es 4.787,09; el del grupo que permanece es 6.832,74.
- La correlación entre `JobLevel` y `MonthlyIncome` es aproximadamente 0,950.
- La prueba t de Welch encontró una diferencia estadísticamente significativa entre los ingresos medios (p = 4,4336 × 10⁻¹³).
- La asociación o diferencia estadística no demuestra que el ingreso cause la rotación.

## Archivos
- `app.py`: aplicación Streamlit.
- `dataset.csv`: datos utilizados por el tablero.
- `requirements.txt`: dependencias necesarias.
- `README.md`: documentación del proyecto.

## Ejecución local
1. Instalar Python 3.10 o superior.
2. Descargar o clonar este repositorio.
3. Abrir una terminal en la carpeta del proyecto.
4. (Recomendado) Crear un entorno virtual:
   ```bash
   python -m venv .venv
   ```
5. Activar el entorno virtual:
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
6. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
7. Ejecutar:
   ```bash
   streamlit run app.py
   ```
8. Abrir la dirección local que indique Streamlit (normalmente http://localhost:8501).

## Publicación
**Dashboard Streamlit:** PENDIENTE DE PUBLICAR  
**Repositorio GitHub:** PENDIENTE DE CREAR

Para publicar, crear un repositorio público en GitHub con estos archivos. Luego ingresar a Streamlit Community Cloud, conectar la cuenta de GitHub, seleccionar el repositorio y establecer `app.py` como archivo principal.

## Datos académicos
- Estudiante: Laureano Esteban Castrellon Perez
- Curso: Programación para el análisis de datos
- Código: 203008069
- Universidad: Universidad Nacional Abierta y a Distancia (UNAD)
- Grupo: 05
- Actividad: Tarea 4 – Comunicación de resultados mediante dashboard interactivo
- Fecha: 2 de diciembre de 2026
