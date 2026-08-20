import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference
import os

carpeta_salida = "data/salida/graficos_excel"
if not os.path.exists(carpeta_salida):
    os.makedirs(carpeta_salida)

archivo_excel = os.path.join(carpeta_salida, "ejemplo1_grafico.xlsx")

# Datos del gráfico
datos = {
    "PRODUCTO": ["Teclado", "Mouse", "Monitos"],
    "CANTIDAD": [15, 18, 5]
}

df = pd.DataFrame(datos)
df.to_excel(archivo_excel, index=False)

# Abrir Excel con openpyxl
libro = load_workbook(archivo_excel)
hoja = libro.active

# Crear gráfico de columnas
grafico = BarChart()
grafico.title = "Cantidad por producto"
grafico.x_axis.title = "Producto"
grafico.y_axis.title = "Cantidad"

# Definir los datos
categorias = Reference(hoja, min_col=1, min_row=2, max_row=hoja.max_row)
datos = Reference(hoja, min_col=2, min_row=1, max_row=hoja.max_row)

grafico.add_data(datos, titles_from_data=True)
grafico.set_categories(categorias)

hoja.add_chart(grafico, "D2")

libro.save(archivo_excel)