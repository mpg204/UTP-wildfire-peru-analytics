import numpy as np


# Coordenadas aproximadas de cada departamento/región del Perú.
DEPARTAMENTOS_PERU = {
    "Amazonas": (-5.9, -78.0),
    "Áncash": (-9.3, -77.5),
    "Apurímac": (-13.9, -72.9),
    "Arequipa": (-15.8, -72.0),
    "Ayacucho": (-13.8, -74.2),
    "Cajamarca": (-6.9, -78.7),
    "Callao": (-12.05, -77.13),
    "Cusco": (-13.3, -71.9),
    "Huancavelica": (-12.9, -74.9),
    "Huánuco": (-9.5, -76.2),
    "Ica": (-14.2, -75.7),
    "Junín": (-11.6, -75.2),
    "La Libertad": (-7.9, -78.6),
    "Lambayeque": (-6.5, -79.6),
    "Lima": (-11.8, -76.3),
    "Loreto": (-4.5, -74.5),
    "Madre de Dios": (-11.8, -70.3),
    "Moquegua": (-17.0, -70.9),
    "Pasco": (-10.5, -75.5),
    "Piura": (-5.1, -80.3),
    "Puno": (-15.2, -70.0),
    "San Martín": (-7.0, -76.5),
    "Tacna": (-17.8, -70.4),
    "Tumbes": (-3.7, -80.4),
    "Ucayali": (-9.0, -73.8),
}


def assign_department(df):

    #    Asigna a cada incendio el departamento más cercano.
    
    df = df.copy()

    lat = df["latitude"].to_numpy()
    lon = df["longitude"].to_numpy()

    mejor_departamento = np.empty(len(df), dtype=object)
    mejor_distancia = np.full(len(df), np.inf)

    for nombre, (dep_lat, dep_lon) in DEPARTAMENTOS_PERU.items():
        distancia = np.sqrt((lat - dep_lat) ** 2 + (lon - dep_lon) ** 2)

        mas_cerca = distancia < mejor_distancia
        mejor_distancia[mas_cerca] = distancia[mas_cerca]
        mejor_departamento[mas_cerca] = nombre

    df["department"] = mejor_departamento

    return df
