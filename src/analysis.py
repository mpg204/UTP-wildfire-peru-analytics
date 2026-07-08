import pandas as pd
import numpy as np

def yearly_summary(df):
    # Resumen por año y sensor
    yearly = (
        df.groupby(["sensor", "year"])
        .agg(
            fires=("year", "size"),
            avg_frp=("frp", "mean"),
            avg_brightness=("brightness", "mean"),
            avg_confidence=("confidence_level", lambda x: x.notna().mean())
        )
        .reset_index()
        .sort_values(["sensor", "year"])
    )

    return yearly


def monthly_summary(df):
    # Resumen por mes
    monthly = (
        df.groupby(["sensor", "month", "month_name"])
        .agg(
            fires=("month", "size"),
            avg_frp=("frp", "mean"),
            avg_brightness=("brightness", "mean")
        )
        .reset_index()
        .sort_values(["sensor", "month"])
    )

    return monthly


def sensor_summary(df):
    # Comparación general entre MODIS y VIIRS
    summary = (
        df.groupby("sensor")
        .agg(
            total_fires=("sensor", "size"),
            min_year=("year", "min"),
            max_year=("year", "max"),
            avg_frp=("frp", "mean"),
            avg_brightness=("brightness", "mean")
        )
        .reset_index()
    )

    return summary


def daynight_summary(df):
    # Día vs noche
    dn = (
        df.groupby(["sensor", "daynight"])
        .agg(
            fires=("daynight", "size"),
            avg_frp=("frp", "mean"),
            avg_brightness=("brightness", "mean")
        )
        .reset_index()
        .sort_values(["sensor", "daynight"])
    )

    return dn


def frp_level_summary(df):
    # Resumen por nivel de FRP
    frp = (
        df.groupby(["sensor", "frp_level"])
        .agg(
            fires=("frp_level", "size"),
            avg_frp=("frp", "mean"),
            avg_brightness=("brightness", "mean")
        )
        .reset_index()
        .sort_values(["sensor", "fires"], ascending=[True, False])
    )

    return frp

def season_summary(df):
    # Comparación temporada seca vs húmeda
    season = (
        df.groupby(["sensor", "season"])
        .agg(
            fires=("season", "size"),
            avg_frp=("frp", "mean"),
            avg_brightness=("brightness", "mean")
        )
        .reset_index()
        .sort_values(["sensor", "fires"], ascending=[True, False])
    )

    return season


def yearly_trend(df):
    resultados = []

    for sensor, grupo in df.groupby("sensor"):
        conteo = grupo.groupby("year").size().reset_index(name="fires")

        pendiente, intercepto = np.polyfit(conteo["year"], conteo["fires"], 1)

        resultados.append({
            "sensor": sensor,
            "pendiente_anual": pendiente,
            "interpretacion": "Aumenta" if pendiente > 0 else "Disminuye"
        })

    return pd.DataFrame(resultados)


def department_summary(df):
    # Comparación entre departamentos: cuáles concentran más incendios
    summary = (
        df.groupby(["department", "sensor"])
        .agg(
            fires=("department", "size"),
            avg_frp=("frp", "mean"),
            avg_brightness=("brightness", "mean")
        )
        .reset_index()
        .sort_values("fires", ascending=False)
    )

    return summary


def department_season_summary(df):
    # Cómo se comporta la temporada seca/húmeda dentro de cada departamento
    summary = (
        df.groupby(["department", "season"])
        .size()
        .reset_index(name="fires")
        .sort_values(["department", "fires"], ascending=[True, False])
    )

    return summary