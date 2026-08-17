import os, shutil
from tkinter import Tk, filedialog
from datetime import datetime

# ruta = "C:/Users/mateo/OneDrive - INSTITUTO TECNOLOGICO METROPOLITANO - ITM/Documentos"

ventana = Tk()
ventana.withdraw()

ruta = filedialog.askdirectory(title="Seleccionar carpeta a ordenar")

extensiones = {
    ".jpg": "Imágenes",
    ".png": "Imagenes",
    ".jpeg": "Imagenes",
    ".pdf": "Pdfs",
    ".txt": "Textos",
    ".doc": "Documentos",
    ".docx": "Documentos",
}

for carpeta in set(extensiones.values()):
    ruta_carpeta = os.path.join(ruta, carpeta)

    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta)

for archivo in os.listdir(ruta):
    ruta_archivo = os.path.join(ruta, archivo)

    if os.path.isfile(ruta_archivo):
        nombre, ext = os.path.splitext(archivo)
        ext = ext.lower()

        if ext in extensiones:
            destino = os.path.join(ruta, extensiones[ext], archivo)
            shutil.move(ruta_archivo, destino)

            with open(os.path.join(ruta, "log_movimientos.txt"), "a", encoding = "utf-8") as log:
                log.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Movido: {archivo}-> {destino}\n")