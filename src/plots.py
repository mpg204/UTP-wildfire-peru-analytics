import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Configuración de estilo para las gráficas
sns.set_theme(style="whitegrid", context="talk")


def plot_yearly_summary(df):
    # Incendios por año
    plt.figure(figsize=(12, 6))

    sns.lineplot(
        data=df,
        x="year",
        y="fires",
        hue="sensor",
        marker="o",
        linewidth=2.5
    )

    plt.title("Incendios forestales por año")
    plt.xlabel("Año")
    plt.ylabel("Número de incendios")
    plt.legend(title="Sensor")
    plt.tight_layout()
    plt.savefig("outputs/figures/yearly_summary.png", dpi=300, bbox_inches="tight")
    plt.close()


def plot_monthly_summary(df):
    # Incendios por mes
    plt.figure(figsize=(12, 6))

    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    plot_df = df.copy()
    plot_df["month_name"] = pd.Categorical(
        plot_df["month_name"],
        categories=month_order,
        ordered=True
    )

    sns.barplot(
        data=plot_df,
        x="month_name",
        y="fires",
        hue="sensor"
    )

    plt.title("Incendios forestales por mes")
    plt.xlabel("Mes")
    plt.ylabel("Número de incendios")
    plt.xticks(rotation=45)
    plt.legend(title="Sensor")
    plt.tight_layout()
    plt.savefig("outputs/figures/monthly_summary.png", dpi=300, bbox_inches="tight")
    plt.close()


def plot_sensor_summary(df):
    # Comparación total entre sensores
    plt.figure(figsize=(8, 5))

    sns.barplot(
        data=df,
        x="sensor",
        y="total_fires",
        hue="sensor",
        palette="Blues",
        legend=False
    )

    plt.title("Comparación total de incendios por sensor")
    plt.xlabel("Sensor")
    plt.ylabel("Total de incendios")

    # Mostrar el valor encima de cada barra
    for i, value in enumerate(df["total_fires"]):
        plt.text(i, value, f"{value:,.0f}", ha="center", va="bottom")

    plt.tight_layout()
    plt.savefig("outputs/figures/sensor_summary.png", dpi=300, bbox_inches="tight")
    plt.close()


def plot_daynight_summary(df):
    # Día vs noche
    plt.figure(figsize=(10, 5))

    sns.barplot(
        data=df,
        x="daynight",
        y="fires",
        hue="sensor",
        palette="Set2"
    )

    plt.title("Incendios detectados de día y de noche")
    plt.xlabel("Momento")
    plt.ylabel("Número de incendios")
    plt.legend(title="Sensor")
    plt.tight_layout()
    plt.savefig("outputs/figures/daynight_summary.png", dpi=300, bbox_inches="tight")
    plt.close()


def plot_frp_summary(df):
    # FRP por nivel
    plt.figure(figsize=(10, 5))

    sns.barplot(
        data=df,
        x="frp_level",
        y="fires",
        hue="sensor",
        palette="Oranges"
    )

    plt.title("Incendios por nivel de FRP")
    plt.xlabel("Nivel de FRP")
    plt.ylabel("Número de incendios")
    plt.legend(title="Sensor")
    plt.tight_layout()
    plt.savefig("outputs/figures/frp_summary.png", dpi=300, bbox_inches="tight")
    plt.close()


def plot_geo_scatter(df, sample_per_sensor=8000):
    # Tomamos una muestra aleatoria fija por sensor: mantiene la forma de
    # la distribución espacial pero hace la gráfica liviana y clara.
    muestra = pd.concat([
        grupo.sample(min(len(grupo), sample_per_sensor), random_state=42)
        for _, grupo in df.groupby("sensor")
    ])

    plt.figure(figsize=(10, 8))

    sns.scatterplot(
        data=muestra,
        x="longitude",
        y="latitude",
        hue="sensor",
        alpha=0.4,
        s=20,
        palette="Set1"
    )

    plt.title(f"Distribución geográfica de los incendios\n(muestra de hasta {sample_per_sensor:,} puntos por sensor)")
    plt.xlabel("Longitud")
    plt.ylabel("Latitud")
    plt.legend(title="Sensor")
    plt.tight_layout()
    plt.savefig("outputs/figures/geo_scatter.png", dpi=300, bbox_inches="tight")
    plt.close()

# Mapa de calor de incendios por mes y año
def plot_seasonal_heatmap(df):
    pivot = (
        df.groupby(["year", "month"])
        .size()
        .reset_index(name="fires")
        .pivot(index="month", columns="year", values="fires")
    )

    plt.figure(figsize=(14, 6))
    sns.heatmap(pivot, cmap="YlOrRd", linewidths=0.5, cbar_kws={"label": "Incendios"})
    plt.title("Estacionalidad de incendios: mes vs año")
    plt.xlabel("Año")
    plt.ylabel("Mes")
    plt.tight_layout()
    plt.savefig("outputs/figures/seasonal_heatmap.png", dpi=300, bbox_inches="tight")
    plt.close()

# Gráfica de tendencia de incendios por año
def plot_yearly_trend(df):
    conteo = df.groupby("year").size().reset_index(name="fires")
    pendiente, intercepto = np.polyfit(conteo["year"], conteo["fires"], 1)
    conteo["tendencia"] = pendiente * conteo["year"] + intercepto

    plt.figure(figsize=(12, 6))
    plt.bar(conteo["year"], conteo["fires"], color="#f4a259", label="Incendios reales")
    plt.plot(conteo["year"], conteo["tendencia"], color="#8b0000", linewidth=2.5, label="Tendencia")

    plt.title("Tendencia total de incendios por año (MODIS + VIIRS)")
    plt.xlabel("Año")
    plt.ylabel("Número de incendios")
    plt.legend()
    plt.tight_layout()
    plt.savefig("outputs/figures/yearly_trend.png", dpi=300, bbox_inches="tight")
    plt.close()


# --- Gráficas por departamento ---

def plot_department_summary(df, top_n=15):
    # Ranking de departamentos con más incendios (sumando ambos sensores)
    total = (
        df.groupby("department")["fires"]
        .sum()
        .reset_index()
        .sort_values("fires", ascending=False)
        .head(top_n)
    )

    plt.figure(figsize=(10, 8))

    sns.barplot(
        data=total,
        x="fires",
        y="department",
        hue="department",
        palette="YlOrRd_r",
        legend=False
    )

    plt.title(f"Incendios por departamento (top {top_n}, MODIS + VIIRS)")
    plt.xlabel("Número de incendios")
    plt.ylabel("Departamento")

    for i, value in enumerate(total["fires"]):
        plt.text(value, i, f" {value:,.0f}", va="center")

    plt.tight_layout()
    plt.savefig("outputs/figures/department_summary.png", dpi=300, bbox_inches="tight")
    plt.close()


def plot_geo_by_department(df, sample_per_sensor=8000):
    
    muestra = pd.concat([
        grupo.sample(min(len(grupo), sample_per_sensor), random_state=42)
        for _, grupo in df.groupby("sensor")
    ])

    n_departamentos = muestra["department"].nunique()

    plt.figure(figsize=(11, 9))

    sns.scatterplot(
        data=muestra,
        x="longitude",
        y="latitude",
        hue="department",
        palette=sns.color_palette("husl", n_departamentos),
        alpha=0.6,
        s=18
    )

    plt.title(
        "Incendios por departamento\n"
        "(clasificación aproximada por cercanía a centroide, no es límite oficial)"
    )
    plt.xlabel("Longitud")
    plt.ylabel("Latitud")
    plt.legend(title="Departamento", bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=8)
    plt.tight_layout()
    plt.savefig("outputs/figures/geo_scatter_departamentos.png", dpi=300, bbox_inches="tight")
    plt.close()


def plot_department_month_heatmap(df):
    # Cruza estacionalidad con ubicación: ¿qué departamentos concentran
    # los incendios de la temporada seca, y cuáles se mantienen parejos
    # todo el año?
    pivot = (
        df.groupby(["department", "month"])
        .size()
        .reset_index(name="fires")
        .pivot(index="department", columns="month", values="fires")
        .fillna(0)
    )

    # Ordenamos los departamentos de mayor a menor total, para que el
    # mapa de calor se lea de arriba hacia abajo por relevancia
    orden = pivot.sum(axis=1).sort_values(ascending=False).index
    pivot = pivot.loc[orden]

    plt.figure(figsize=(12, 10))

    sns.heatmap(pivot, cmap="YlOrRd", linewidths=0.3, cbar_kws={"label": "Incendios"})

    plt.title("Incendios por departamento y mes (estacionalidad regional)")
    plt.xlabel("Mes")
    plt.ylabel("Departamento")
    plt.tight_layout()
    plt.savefig("outputs/figures/department_month_heatmap.png", dpi=300, bbox_inches="tight")
    plt.close()