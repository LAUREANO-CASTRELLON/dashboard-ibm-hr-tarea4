import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

st.set_page_config(
    page_title="Rotación de personal | IBM HR Analytics",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def cargar_datos():
    return pd.read_csv("dataset.csv")


df = cargar_datos()

# Título y contexto
st.title("Rotación de personal: análisis de IBM HR Analytics")
st.markdown(
    "Este tablero presenta los principales resultados del análisis de 1.470 registros "
    "de empleados. Los filtros permiten explorar cómo cambian los indicadores y las "
    "visualizaciones según las características seleccionadas."
)
st.caption(
    "Alcance: los resultados describen el conjunto de datos analizado. "
    "Las relaciones observadas no permiten establecer por sí solas causas de salida."
)

# Filtros interactivos
st.sidebar.header("Filtros de exploración")
st.sidebar.write("Selecciona las condiciones que deseas consultar.")

opcion_rotacion = st.sidebar.selectbox(
    "Condición del empleado",
    ["Todos", "Permanece", "Salió"]
)

min_ingreso = int(df["MonthlyIncome"].min())
max_ingreso = int(df["MonthlyIncome"].max())
rango_ingreso = st.sidebar.slider(
    "Rango de ingreso mensual",
    min_value=min_ingreso,
    max_value=max_ingreso,
    value=(min_ingreso, max_ingreso),
    step=100,
    help="Ajusta el rango para consultar empleados según su ingreso mensual."
)

filtrado = df[df["MonthlyIncome"].between(rango_ingreso[0], rango_ingreso[1])].copy()
if opcion_rotacion == "Permanece":
    filtrado = filtrado[filtrado["Attrition"] == "No"]
elif opcion_rotacion == "Salió":
    filtrado = filtrado[filtrado["Attrition"] == "Yes"]

# Exploración de datos
st.header("1. Exploración de datos")
st.caption("Los indicadores y la tabla se actualizan con los filtros seleccionados.")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Registros consultados", f"{len(filtrado):,}")
media = filtrado["MonthlyIncome"].mean() if not filtrado.empty else float("nan")
desviacion = filtrado["MonthlyIncome"].std() if len(filtrado) > 1 else float("nan")
porcentaje_salida = (filtrado["Attrition"].eq("Yes").mean() * 100) if not filtrado.empty else float("nan")
c2.metric("Ingreso mensual promedio", f"{media:,.0f}" if pd.notna(media) else "Sin datos")
c3.metric("Desviación estándar", f"{desviacion:,.0f}" if pd.notna(desviacion) else "Sin datos")
c4.metric("Proporción de salidas", f"{porcentaje_salida:.1f}%" if pd.notna(porcentaje_salida) else "Sin datos")

st.dataframe(filtrado, width="stretch", height=300)

# Visualizaciones
st.header("2. Visualizaciones")
st.caption("Los gráficos se actualizan según los filtros del panel lateral.")

if filtrado.empty:
    st.warning("No hay registros para la combinación de filtros seleccionada. Ajusta los filtros para continuar.")
else:
    orden_rotacion = [x for x in ["No", "Yes"] if x in filtrado["Attrition"].unique()]
    etiquetas_rotacion = ["Permanece" if x == "No" else "Salió" for x in orden_rotacion]

    col1, col2 = st.columns(2)
    with col1:
        fig, ax = plt.subplots(figsize=(7, 4))
        sns.countplot(data=filtrado, x="Attrition", order=orden_rotacion, ax=ax)
        ax.set_title("Empleados según su condición")
        ax.set_xlabel("Condición del empleado")
        ax.set_ylabel("Número de empleados")
        ax.set_xticks(range(len(etiquetas_rotacion)))
        ax.set_xticklabels(etiquetas_rotacion)
        fig.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)

    with col2:
        fig, ax = plt.subplots(figsize=(7, 4))
        sns.boxplot(data=filtrado, x="Attrition", y="MonthlyIncome", order=orden_rotacion, ax=ax)
        ax.set_title("Ingreso mensual según condición del empleado")
        ax.set_xlabel("Condición del empleado")
        ax.set_ylabel("Ingreso mensual")
        ax.set_xticks(range(len(etiquetas_rotacion)))
        ax.set_xticklabels(etiquetas_rotacion)
        fig.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)

    col3, col4 = st.columns(2)
    with col3:
        fig, ax = plt.subplots(figsize=(7, 4.5))
        sns.stripplot(
            data=filtrado,
            x="JobLevel",
            y="MonthlyIncome",
            hue="Attrition",
            hue_order=["No", "Yes"],
            dodge=True,
            alpha=0.45,
            jitter=0.18,
            ax=ax
        )
        ax.set_title("Ingreso mensual según nivel del cargo")
        ax.set_xlabel("Nivel del cargo (1 = menor, 5 = mayor)")
        ax.set_ylabel("Ingreso mensual")
        handles, etiquetas = ax.get_legend_handles_labels()
        if handles:
            traduccion = {"No": "Permanece", "Yes": "Salió"}
            ax.legend(handles, [traduccion.get(etiqueta, etiqueta) for etiqueta in etiquetas], title="Condición")
        fig.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)

    with col4:
        fig, ax = plt.subplots(figsize=(7, 4.5))
        sns.countplot(
            data=filtrado,
            x="OverTime",
            hue="Attrition",
            order=["No", "Yes"],
            hue_order=["No", "Yes"],
            ax=ax
        )
        ax.set_title("Condición del empleado según horas extra")
        ax.set_xlabel("¿Registra horas extra?")
        ax.set_ylabel("Número de empleados")
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["No", "Sí"])
        handles, etiquetas = ax.get_legend_handles_labels()
        if handles:
            traduccion = {"No": "Permanece", "Yes": "Salió"}
            ax.legend(handles, [traduccion.get(etiqueta, etiqueta) for etiqueta in etiquetas], title="Condición")
        fig.tight_layout()
        st.pyplot(fig, width="stretch")
        plt.close(fig)

# Validación estadística: se conserva el contraste realizado en Tarea 3
st.header("3. Validación estadística")
st.markdown(
    "Se compara el ingreso mensual promedio de quienes salieron de la organización "
    "con el de quienes permanecen. Esta prueba se calcula sobre los 1.470 registros "
    "originales, por lo que no cambia al modificar los filtros."
)
grupo_sale = df.loc[df["Attrition"] == "Yes", "MonthlyIncome"]
grupo_permanece = df.loc[df["Attrition"] == "No", "MonthlyIncome"]
prueba = stats.ttest_ind(grupo_sale, grupo_permanece, equal_var=False)

v1, v2, v3 = st.columns(3)
v1.metric("Ingreso promedio: salieron", f"{grupo_sale.mean():,.2f}")
v2.metric("Ingreso promedio: permanecen", f"{grupo_permanece.mean():,.2f}")
v3.metric("Valor p de la prueba", f"{prueba.pvalue:.3e}")
st.write(f"Estadístico t: **{prueba.statistic:.4f}**")
st.info(
    "La diferencia entre los ingresos promedio de ambos grupos es estadísticamente significativa "
    "en esta muestra. Sin embargo, este resultado no demuestra que el ingreso sea la causa de la "
    "salida; indica una diferencia que merece examinarse junto con otras condiciones laborales."
)

# Hallazgos para audiencia no especializada
st.header("4. Hallazgos del análisis")

salidas = int((df["Attrition"] == "Yes").sum())
permanecen = int((df["Attrition"] == "No").sum())
porc_salidas = salidas / len(df) * 100
porc_permanecen = permanecen / len(df) * 100
media_sale = grupo_sale.mean()
media_permanece = grupo_permanece.mean()
correlacion = df["JobLevel"].corr(df["MonthlyIncome"])

rotacion_horas = df.groupby("OverTime")["Attrition"].apply(lambda x: (x == "Yes").mean() * 100)
porc_horas_si = rotacion_horas.get("Yes", float("nan"))
porc_horas_no = rotacion_horas.get("No", float("nan"))

st.subheader("¿Qué analicé?")
st.write(
    "Se analizaron 1.470 registros de empleados con información sobre sus características "
    "personales y laborales, el nivel del cargo, el ingreso mensual y su permanencia en la "
    "organización. El propósito fue identificar patrones que ayuden a describir cómo se "
    "comporta la rotación dentro de este conjunto de datos."
)

st.subheader("¿Qué encontré?")
st.write(
    f"De los 1.470 empleados registrados, {permanecen:,} ({porc_permanecen:.1f} %) permanecen "
    f"en la organización y {salidas:,} ({porc_salidas:.1f} %) salieron. El ingreso mensual "
    f"promedio fue de {media_sale:,.2f} para quienes salieron y de {media_permanece:,.2f} "
    f"para quienes permanecen. También se identificó una relación positiva marcada entre el "
    f"nivel del cargo y el ingreso mensual (correlación de {correlacion:.3f}). Por último, "
    f"la proporción de salidas fue de {porc_horas_si:.1f} % entre quienes registran horas extra, "
    f"mientras que entre quienes no las registran fue de {porc_horas_no:.1f} %."
)

st.subheader("¿Qué significa?")
st.write(
    "En estos registros, las salidas no se distribuyen de la misma manera entre todos los grupos. "
    "Quienes salieron presentan un ingreso mensual promedio menor, y también se observa una mayor "
    "proporción de salidas entre los empleados que registran horas extra. Además, el ingreso aumenta "
    "junto con el nivel del cargo. Estos resultados muestran asociaciones y diferencias dentro de la "
    "muestra; no permiten afirmar que un menor ingreso o las horas extra provoquen la salida de un empleado."
)

st.subheader("¿Qué se recomendaría?")
st.write(
    "Se recomienda que el área de talento humano revise con mayor detalle las condiciones de los grupos "
    "en los que se observa una mayor proporción de salidas. Sería conveniente contrastar la información "
    "sobre horas extra, nivel del cargo e ingresos con datos de antigüedad, área de trabajo, oportunidades "
    "de desarrollo y motivos de retiro. Esta revisión permitiría formular preguntas más precisas y orientar "
    "decisiones posteriores con mayor contexto. El tablero sirve como apoyo para esa exploración, pero sus "
    "resultados no deben tomarse como una explicación definitiva de la rotación."
)

st.caption(
    "Fuente: IBM HR Analytics – Employee Attrition & Performance. "
    "Los porcentajes y promedios corresponden a los registros de este conjunto de datos."
)
