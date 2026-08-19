import pandas as pd

# Leer el archivo excel
df = pd.read_excel("data/PRODUCTOS.xlsx")

# Filtrar artículos precio >= 300
articulos_filtrados = df[df["PRECIO"] >= 300]

# Ordenar artículos por precio
articulos_ordenados = articulos_filtrados.sort_values(by=["PRECIO"], ascending=False)

# Guardar en nuevo excel artículos filtrados
salida = "data/salida/articulos_filtrados.xlsx"

articulos_ordenados.to_excel(salida, index=False)