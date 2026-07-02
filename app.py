import streamlit as st
import pandas as pd
from api_client import (
    obtener_clima_ciudad,
    obtener_clima_todas_las_ciudades,
    CIUDADES,
)

st.set_page_config(page_title="Clima Honduras", page_icon="🌤️", layout="wide")

st.title("🌤️ Clima en Honduras - API Open-Meteo")
st.write(
    "Esta aplicación consume la API pública de **Open-Meteo** para mostrar el clima "
    "actual y el pronóstico de 3 ciudades de Honduras."
)

menu = st.sidebar.selectbox(
    "Seleccione una opción",
    [
        "Inicio",
        "Comparar las 3 ciudades",
        "Ver el clima por ciudad",
    ],
)

if menu == "Inicio":
    st.header("Bienvenido a la aplicación de Clima Honduras")
    st.write(
        "Esta aplicación permite obtener datos del clima desde una API pública "
        "(Open-Meteo) y mostrarlos de forma clara para 3 ciudades hondureñas: "
        "**Tegucigalpa, San Pedro Sula y La Ceiba**."
    )
    st.info("Seleccione una opción en el menú lateral para comenzar a utilizar la aplicación.")
    st.code("https://api.open-meteo.com/v1/forecast")

elif menu == "Comparar las 3 ciudades":
    st.header("Comparación del clima actual")

    if st.button("Obtener clima de las 3 ciudades"):
        with st.spinner("Consultando la API de Open-Meteo..."):
            resultados = obtener_clima_todas_las_ciudades()

        if resultados:
            df = pd.DataFrame(resultados)

            col1, col2, col3 = st.columns(3)
            for col, dato in zip([col1, col2, col3], resultados):
                col.metric(
                    label=f"{dato['ciudad']} {dato['descripcion'].split()[-1]}",
                    value=f"{dato['temperatura']} °C",
                    delta=f"Viento: {dato['viento']} km/h",
                )

            st.subheader("Tabla comparativa")
            st.dataframe(
                df[["ciudad", "temperatura", "viento", "descripcion", "hora"]],
                use_container_width=True,
            )

            st.subheader("Gráfico de temperatura por ciudad")
            st.bar_chart(df.set_index("ciudad")["temperatura"])
        else:
            st.error("No se pudo obtener la información del clima. Intente nuevamente.")
    else:
        st.warning("Presione el botón para consultar el clima en tiempo real.")

elif menu == "Ver el clima por ciudad":
    st.header("Clima detallado y pronóstico de 5 días")

    ciudad_seleccionada = st.selectbox("Seleccione una ciudad", list(CIUDADES.keys()))

    if st.button("Consultar clima"):
        with st.spinner(f"Consultando el clima de {ciudad_seleccionada}..."):
            datos = obtener_clima_ciudad(ciudad_seleccionada)

        if datos and "current_weather" in datos:
            actual = datos["current_weather"]

            st.success(f"Clima actual en {ciudad_seleccionada}")

            col1, col2, col3 = st.columns(3)
            col1.metric("Temperatura", f"{actual['temperature']} °C")
            col2.metric("Velocidad del viento", f"{actual['windspeed']} km/h")
            col3.metric("Hora de medición", actual["time"][-5:])

            st.subheader("Pronóstico de los próximos 5 días")
            pronostico = datos["daily"]
            df_pronostico = pd.DataFrame({
                "Fecha": pronostico["time"],
                "Temp. máxima (°C)": pronostico["temperature_2m_max"],
                "Temp. mínima (°C)": pronostico["temperature_2m_min"],
            })
            st.dataframe(df_pronostico, use_container_width=True)

            st.subheader("Gráfico de temperaturas máximas y mínimas")
            st.line_chart(df_pronostico.set_index("Fecha"))
        else:
            st.error("No se pudo obtener el clima de la ciudad seleccionada.")