import pandas as pd


def clean_firms_data(df, sensor_name):
    """
    Limpieza básica de los datos FIRMS.
    La idea es dejar MODIS y VIIRS con la misma estructura
    antes de empezar el análisis.
    """

    # Trabajamos sobre una copia para no modificar el original
    df = df.copy()

    # Normaliza nombres de columnas
    df.columns = df.columns.str.strip().str.lower()

    # Convierte fecha a formato datetime
    df["acq_date"] = pd.to_datetime(
        df["acq_date"],
        errors="coerce"
    )

    # Estandariza valores de día/noche
    df["daynight"] = (
        df["daynight"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    # Agregamos columna para identificar el sensor
    df["sensor"] = sensor_name

    # Guardamos confidence original por si luego queremos comparar
    df["confidence_original"] = df["confidence"]

    # MODIS usa confidence numérico (0-100)
    if pd.api.types.is_numeric_dtype(df["confidence"]):

        df["confidence_level"] = pd.cut(
            df["confidence"],
            bins=[0, 33, 66, 100],
            labels=["Low", "Medium", "High"],
            include_lowest=True
        )

    # VIIRS usa l, n, h
    else:

        confidence_map = {
            "l": "Low",
            "n": "Medium",
            "h": "High"
        }

        df["confidence_level"] = (
            df["confidence"]
            .astype(str)
            .str.lower()
            .map(confidence_map)
        )

    # Eliminamos duplicados
    df = df.drop_duplicates()

    # Eliminamos filas sin información crítica
    df = df.dropna(
        subset=[
            "latitude",
            "longitude",
            "acq_date"
        ]
    )

    print(f"{sensor_name}: {len(df):,} registros luego de limpieza")

    return df