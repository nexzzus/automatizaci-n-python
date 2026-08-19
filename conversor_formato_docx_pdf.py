import os
from docx2pdf import convert
from tkinter import Tk, filedialog, messagebox

root = Tk()
root.withdraw()

documento = filedialog.askopenfile(title="Seleccione un archivo")

if documento.name.endswith(".docx"):
    ruta_docx = documento.name
    convert(ruta_docx)
    messagebox.showinfo("Convertido", "Archivo convertido")
else:
    messagebox.showerror("Error", "Archivo no valido")

# carpeta_entrada = filedialog.askdirectory(title="Selecciona la carpeta de entrada")
#
# for archivo in os.listdir(carpeta_entrada):
#     if archivo.endswith(".docx") or archivo.endswith(".doc"):
#         ruta_docx = os.path.join(carpeta_entrada, archivo)
#         convert(ruta_docx)