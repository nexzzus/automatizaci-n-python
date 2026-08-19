import os

carpeta = "C:/Users/mateo/Pictures/Screenshots"
prefijo = "imagen_"
extensiones = (".jpg", ".jpeg", ".png")

archivos = []

for archivo in os.listdir(carpeta):
    if archivo.endswith(extensiones):
         archivos.append(archivo)

# Creación del archivo para deshacer renombrado
ruta_deshacer = os.path.join(carpeta, "recuperar_nombres.bat")
with open(ruta_deshacer, "r", encoding="utf-8") as deshacer:
    for i, nombre_actual in enumerate(archivos, start = 1):
        extension_actual = os.path.splitext(nombre_actual)[1]
        nuevo_nombre = f"{prefijo}{i:03}{extension_actual}"
        ruta_actual = os.path.join(carpeta, nombre_actual)
        ruta_nueva = os.path.join(carpeta, nuevo_nombre)
        os.rename(ruta_actual, ruta_nueva)
        deshacer.write(f'rename "{nuevo_nombre}" "{nombre_actual}"\n"')
        
print(f"Renombrado completo. Ejecuta el .bat para revertir cambios en '{ruta_deshacer}'")