import requests

API_URL = "https://api.open-meteo.com/v1/forecast"

CIUDADES = {
    "Tegucigalpa": {"lat": 14.0723, "lon": -87.1921},
    "San Pedro Sula": {"lat": 15.5042, "lon": -88.0250},
    "La Ceiba": {"lat": 15.7597, "lon": -86.7822},
}

CODIGOS_CLIMA = {
    0: "Despejado ☀️",
    1: "Mayormente despejado 🌤️",
    2: "Parcialmente nublado ⛅",
    3: "Nublado ☁️",
    45: "Niebla 🌫️",
    48: "Niebla con escarcha 🌫️",
    51: "Llovizna ligera 🌦️",
    53: "Llovizna moderada 🌦️",
    55: "Llovizna intensa 🌧️",
    61: "Lluvia ligera 🌧️",
    63: "Lluvia moderada 🌧️",
    65: "Lluvia intensa 🌧️",
    80: "Chubascos ligeros 🌦️",
    81: "Chubascos moderados 🌧️",
    82: "Chubascos violentos ⛈️",
    95: "Tormenta eléctrica ⛈️",
    96: "Tormenta con granizo ⛈️",
    99: "Tormenta fuerte con granizo ⛈️",
}


def obtener_descripcion_clima(codigo):
    return CODIGOS_CLIMA.get(codigo, f"Código desconocido ({codigo})")


def obtener_clima_ciudad(nombre_ciudad):
    """Consulta el clima actual y el pronóstico de una ciudad específica."""
    coords = CIUDADES.get(nombre_ciudad)
    if not coords:
        return None

    params = {
        "latitude": coords["lat"],
        "longitude": coords["lon"],
        "current_weather": "true",
        "hourly": "relative_humidity_2m,precipitation_probability",
        "daily": "temperature_2m_max,temperature_2m_min,weathercode",
        "timezone": "America/Tegucigalpa",
        "forecast_days": 5,
    }

    response = requests.get(API_URL, params=params, timeout=10)

    if response.status_code == 200:
        return response.json()
    else:
        return None


def obtener_clima_todas_las_ciudades():
    """Consulta el clima actual de las 3 ciudades de Honduras."""
    resultados = []

    for ciudad in CIUDADES.keys():
        datos = obtener_clima_ciudad(ciudad)
        if datos and "current_weather" in datos:
            actual = datos["current_weather"]
            resultados.append({
                "ciudad": ciudad,
                "temperatura": actual["temperature"],
                "viento": actual["windspeed"],
                "codigo_clima": actual["weathercode"],
                "descripcion": obtener_descripcion_clima(actual["weathercode"]),
                "hora": actual["time"],
            })

    return resultados