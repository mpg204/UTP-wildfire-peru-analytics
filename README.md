# Análisis de Incendios Forestales en Perú (FIRMS: MODIS y VIIRS)

## Objetivo
Analizar y comparar los registros de incendios detectados por los sensores
satelitales MODIS y VIIRS en Perú, identificando patrones temporales
(estacionalidad, tendencia anual), diferencias entre sensores, y
comportamiento día/noche.

## Fuente de datos
Datos de detecciones de fuego activo del sistema FIRMS (NASA), sensores
MODIS y VIIRS, filtrados para territorio peruano.

## Metodología
1. **Limpieza** (`cleaning.py`): normalización de columnas, estandarización
   de confianza (numérica en MODIS, categórica en VIIRS) y eliminación de
   registros incompletos o duplicados.
2. **Features** (`features.py`): variables temporales (año, mes, temporada),
   franja horaria y niveles categóricos de FRP y brillo.
3. **Departamento** (`geo.py`): clasifica cada incendio en el departamento
   peruano cuyo centroide (punto de referencia aproximado) esté más cerca,
   comparando latitud/longitud. No usa un mapa oficial ni polígonos reales,
   así que cerca de los límites entre dos departamentos puede haber algún
   error de clasificación, pero para ver patrones generales por región es
   suficiente.
4. **Análisis** (`analysis.py`): resúmenes agregados por año, mes, sensor,
   temporada, día/noche, nivel de FRP y departamento, además de la
   tendencia lineal anual.
5. **Visualización** (`plots.py`): gráficas comparativas guardadas en
   `outputs/figures/`. El mapa geográfico (`geo_scatter`) usa una muestra
   aleatoria de hasta 8,000 puntos por sensor en lugar del millón+ de
   registros original, para que la gráfica cargue rápido y se pueda leer.

## Estructura
...

## Hallazgos clave
- VIIRS detecta cerca de 3 veces más incendios que MODIS (1,050,375 vs.
  358,780 registros), consistente con su mayor resolución espacial.
- La estacionalidad es el factor dominante: el mapa de calor mes/año
  muestra que la temporada seca (mayo-octubre), con pico entre agosto y
  septiembre, concentra la gran mayoría de los incendios.
- Los incendios no se distribuyen parejo por el país: se concentran en
  departamentos de selva/ceja de selva — San Martín, Ucayali, Huánuco,
  Madre de Dios, Junín y Pasco son los que más incendios registran,
  coherente con la quema agrícola y deforestación en la Amazonía.
- La estacionalidad varía fuerte según el departamento: por ejemplo,
  Huánuco tiene ~20 veces más incendios en temporada seca que en húmeda
  (152,449 vs. 7,447), mientras que en otros departamentos la diferencia
  es mucho menor. Esto sugiere que el riesgo estacional no es igual en
  todo el país.

## Próximos pasos
- Reemplazar la clasificación por centroide (`geo.py`) por un mapa oficial
  de departamentos (shapefile/GeoJSON) para una asignación más precisa,
  especialmente cerca de los límites entre regiones.
- Explorar provincias o ciudades dentro de los departamentos con más
  incendios, para bajar un nivel más de detalle.