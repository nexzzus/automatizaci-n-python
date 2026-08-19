import pandas as pd
import os

df = pd.read_excel("data/PRODUCTOS.xlsx", parse_dates=["FECHA"]) # Asegurar que es campo fecha

carpeta_salida = "data/salida/productos_por_año"
if not os.path.exists(carpeta_salida):
    os.makedirs(carpeta_salida)

# Crear una nueva columna solo con el año
df["año"] = df["FECHA"].dt.year

# Obtener valores únicos de la columna nueva año
años_unicos = df["año"].dropna().unique()

for año in años_unicos:
    df_filtrado = df[df["año"] == año]
    nombre_archivo = f"productos_{int(año)}.xlsx"
    ruta_salida = os.path.join(carpeta_salida, nombre_archivo)
    df_filtrado.to_excel(ruta_salida, index=False)