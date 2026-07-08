import pandas as pd

from cleaning import clean_firms_data
from features import create_features
from geo import assign_department
from analysis import (
    season_summary,
    yearly_summary,
    monthly_summary,
    sensor_summary,
    daynight_summary,
    frp_level_summary,
    yearly_trend,
    department_summary,
    department_season_summary
)
from plots import (
    plot_seasonal_heatmap,
    plot_yearly_summary,
    plot_monthly_summary,
    plot_sensor_summary,
    plot_daynight_summary,
    plot_frp_summary,
    plot_geo_scatter,
    plot_yearly_trend,
    plot_department_summary,
    plot_geo_by_department,
    plot_department_month_heatmap
)


# Cargamos los datos crudos
modis = pd.read_csv("data/raw/modis_archive.csv")
viirs = pd.read_csv("data/raw/viirs_archive.csv")

# Limpiamos ambos datasets
modis = clean_firms_data(modis, "MODIS")
viirs = clean_firms_data(viirs, "VIIRS")

# Creamos variables nuevas
modis = create_features(modis)
viirs = create_features(viirs)

# Unimos los dos sensores
combined = pd.concat([modis, viirs], ignore_index=True)

# Clasificamos cada incendio por departamento (por cercanía a un centroide)
combined = assign_department(combined)

# Guardamos el dataset combinado
combined.to_csv("data/processed/combined_clean.csv", index=False)

# Generamos resúmenes
yearly = yearly_summary(combined)
monthly = monthly_summary(combined)
sensor_sum = sensor_summary(combined)
daynight = daynight_summary(combined)
frp_sum = frp_level_summary(combined)
season_sum = season_summary(combined)
trend = yearly_trend(combined)
department_sum = department_summary(combined)
department_season_sum = department_season_summary(combined)

# Guardamos resúmenes
yearly.to_csv("data/processed/yearly_summary.csv", index=False)
monthly.to_csv("data/processed/monthly_summary.csv", index=False)
sensor_sum.to_csv("data/processed/sensor_summary.csv", index=False)
daynight.to_csv("data/processed/daynight_summary.csv", index=False)
frp_sum.to_csv("data/processed/frp_summary.csv", index=False)
season_sum.to_csv("data/processed/season_summary.csv", index=False)
trend.to_csv("data/processed/yearly_trend.csv", index=False)
department_sum.to_csv("data/processed/department_summary.csv", index=False)
department_season_sum.to_csv("data/processed/department_season_summary.csv", index=False)

# Generamos gráficas
plot_yearly_summary(yearly)
plot_monthly_summary(monthly)
plot_sensor_summary(sensor_sum)
plot_daynight_summary(daynight)
plot_frp_summary(frp_sum)
plot_geo_scatter(combined)
plot_seasonal_heatmap(combined)
plot_yearly_trend(combined)
plot_department_summary(department_sum)
plot_geo_by_department(combined)
plot_department_month_heatmap(combined)

print("Proceso terminado correctamente:")
print("MODIS:", modis.shape)
print("VIIRS:", viirs.shape)
print("COMBINED:", combined.shape)