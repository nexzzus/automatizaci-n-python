import os, shutil

# ruta donde están los archivos a ordenar
ruta = "C:/Users/mateo/OneDrive - INSTITUTO TECNOLOGICO METROPOLITANO - ITM/Documentos"

# crear carpetas de destino si no existen
tipos = ["imágenes", "pdfs", "documentos", "textos", "videos"]

for carpeta in tipos:
    ruta_carpeta = os.path.join(ruta, carpeta)

    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta)

# recorrer los archivos en la ruta
for archivo in os.listdir(ruta):
    if archivo.endswith(".jpg") or archivo.endswith(".jpeg") or archivo.endswith(".png"):
        shutil.move(os.path.join(ruta, archivo), os.path.join(ruta, "imágenes",archivo))

    elif archivo.endswith(".pdf"):
        shutil.move(os.path.join(ruta, archivo), os.path.join(ruta, "pdfs",archivo))

    elif archivo.endswith(".txt"):
        shutil.move(os.path.join(ruta, archivo), os.path.join(ruta, "textos",archivo))

    elif archivo.endswith(".doc") or archivo.endswith(".docx"):
        shutil.move(os.path.join(ruta, archivo), os.path.join(ruta, "documentos",archivo))

    elif archivo.endswith(".mp4") or archivo.endswith(".avi") or archivo.endswith(".mov"):
        shutil.move(os.path.join(ruta, archivo), os.path.join(ruta, "videos",archivo))