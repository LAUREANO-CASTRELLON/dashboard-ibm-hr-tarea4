# Dashboard de rotación de personal | IBM HR Analytics

## Descripción del proyecto

Este proyecto presenta un análisis exploratorio de datos sobre la rotación de personal, desarrollado a partir del conjunto de datos IBM HR Analytics – Employee Attrition & Performance, compuesto por 1.470 registros y 35 variables relacionadas con características demográficas, condiciones laborales, remuneración y permanencia de los empleados.

El propósito es facilitar la consulta y comprensión de los resultados obtenidos en la Tarea 3 mediante un dashboard interactivo construido con Python y Streamlit. La herramienta permite explorar los registros a través de filtros, consultar indicadores y visualizar diferentes comportamientos relacionados con la rotación de personal.

## Dashboard publicado

El tablero se encuentra disponible públicamente en Streamlit Community Cloud:
https://dashboard-ibm-hr-tarea4-jlfh5gzmldbydjnbyduvpc.streamlit.app/
<img width="1920" height="2757" alt="image" src="https://github.com/user-attachments/assets/c2b278e4-7ab4-440c-85be-26de2a06ad22" />


## Hallazgos principales
- De los 1.470 registros analizados, 237 corresponden a empleados que salieron de la organización, equivalentes al 16,1 %, mientras que 1.233 permanecieron (83,9 %).
- El ingreso mensual promedio de quienes salieron fue de 4.787,09, frente a 6.832,74 de quienes permanecieron.
- Se identificó una relación positiva muy marcada entre el nivel del cargo y el ingreso mensual, con una correlación de 0,950.
- La proporción de salidas fue mayor entre los empleados que registraban horas extra (30,5 %) que entre quienes no las registraban (10,4 %).
- La prueba t de Welch mostró una diferencia estadísticamente significativa entre los ingresos mensuales medios de quienes salieron y quienes permanecieron (p = 4,434 × 10⁻¹³).

## Visualizaciones incluidas
El dashboard presenta cuatro visualizaciones:
1. Distribución de empleados según su condición de rotación.
2. Comparación del ingreso mensual entre empleados que salieron y permanecieron.
3. Relación entre el nivel del cargo y el ingreso mensual.
4. Comparación de la proporción de salidas según el registro de horas extra.

## Tecnologías utilizadas
- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- SciPy

## Archivos
- `app.py`: aplicación Streamlit.
- `dataset.csv`: datos utilizados por el tablero.
- `requirements.txt`: dependencias necesarias.
- `README.md`: documentación del proyecto.

## Instalación y ejecución local
Para ejecutar el proyecto en un entorno local, se deben seguir estos pasos:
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


## Autor
- Estudiante: Laureano Esteban Castrellon Perez
- Curso: Programación para el análisis de datos
- Código: 203008069
- Universidad: Universidad Nacional Abierta y a Distancia (UNAD)
- Grupo: 05
- Actividad: Tarea 4 – Comunicación de resultados mediante dashboard interactivo
- Fecha: 2 de diciembre de 2026
