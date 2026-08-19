import os
import tkinter
import tkinter as tk
from tkinter import filedialog, messagebox

def seleccionar_carpeta():
    ruta = filedialog.askdirectory(title="Seleccionar carpeta de trabajo")
    entrada_carpeta.insert(0, ruta)

def renombrar_archivos():
    carpeta = entrada_carpeta.get()
    prefijo = entrada_prefijo.get()
    extensiones = tuple(entrada_extensiones.get().split(","))

    archivos = []

    for archivo in os.listdir(carpeta):
        if archivo.endswith(extensiones):
             archivos.append(archivo)

    # Creación del archivo para deshacer renombrado
    ruta_deshacer = os.path.join(carpeta, "recuperar_nombres.bat")
    with open(ruta_deshacer, "w", encoding="utf-8") as deshacer:
        for i, nombre_actual in enumerate(archivos, start = 1):
            extension_actual = os.path.splitext(nombre_actual)[1]
            nuevo_nombre = f"{prefijo}{i:03}{extension_actual}"
            ruta_actual = os.path.join(carpeta, nombre_actual)
            ruta_nueva = os.path.join(carpeta, nuevo_nombre)
            os.rename(ruta_actual, ruta_nueva)
            deshacer.write(f'rename "{nuevo_nombre}" "{nombre_actual}"\n"')

    # print(f"Renombrado completo. Ejecuta el .bat para revertir cambios en '{ruta_deshacer}'")
    messagebox.showinfo("Renombrado completo", f"Renombrado completo. Ejecuta el .bat para revertir cambios en '{ruta_deshacer}'")

# Interfaz gráfica
ventana = tk.Tk()
ventana.title("Renombrar archivos")
ventana.geometry("500x500")
ventana.resizable(False, False)

tk.Label(ventana, text="Carpeta de trabajo: ").pack(pady=6)
frame_carpeta = tk.Frame(ventana)
frame_carpeta.pack()
entrada_carpeta = tk.Entry(frame_carpeta, width=40)
entrada_carpeta.pack(side=tk.LEFT, padx=5)
tk.Button(frame_carpeta, text="Examinar", command=seleccionar_carpeta).pack(side=tk.LEFT)

tk.Label(ventana, text="Prefijo de los archivos").pack(pady=5)
entrada_prefijo = tk.Entry(ventana, width=50)
entrada_prefijo.insert(0, "imagen_")
entrada_prefijo.pack()

tk.Label(ventana, text="Extensiones de los archivos (separados por coma): ").pack(pady=5)
entrada_extensiones = tk.Entry(ventana, width=50)
entrada_extensiones.insert(0, ".jpg, .png")
entrada_extensiones.pack()

tk.Button(ventana, text="Renombrar archivos", command=renombrar_archivos, bg="#faf3a2", fg="white", padx=10).pack(pady=15)

ventana.mainloop()