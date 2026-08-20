import PyPDF2
from tkinter import filedialog

archivo = filedialog.askopenfilename(title="Selecciona el archivo a leer", defaultextension="pdf")

# Abrir archivo pdf en binario
with open(archivo, "rb") as archivo:
    lector = PyPDF2.PdfReader(archivo)
    print(f"El pdf tiene {len(lector.pages)} páginas\n")

    # Recorrer todas las páginas y extraer el texto
    for i, pagina in enumerate(lector.pages):
        texto = pagina.extract_text()
        print(f"----- Página {i+1}-----")
        print(texto)
        print()
        print()
        print()