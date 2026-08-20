"""
Prototipo - Extraccion automatica de formularios de vinculacion (PDF -> JSON)
------------------------------------------------------------------------------
Caso: Vinculacion de clientes VIP - Bancolombia
Tarea 3: Extraer la informacion contenida en el formato de vinculación anexo
y exportarla en formato JSON.

Como funciona:
1. Lee el PDF con pdfplumber.
2. Detecta automaticamente los encabezados de seccion.
3. Dentro de cada sección, detecta pares "Campo: Valor".
4. Arma un JSON estructurado por secciones (estructura libre / flexible).
5. Aplica una validacion basica de completitud (mismo criterio que hoy
verifica el auxiliar manualmente), como valor agregado del prototipo.
6. Imprime en consola un resumen y guarda el resultado en un archivo .json

Uso:
    python3 extraer_vinculacion.py <ruta_al_pdf> [ruta_salida.json]

Dependencias:
    pip install pdfplumber
"""

import sys
import re
import json
from pathlib import Path
from datetime import datetime

import pdfplumber

# Patron para detectar encabezados de seccion, ej: "1. Informacion General"
SECTION_PATTERN = re.compile(r"^\s*(\d{1,2})\.\s+(.*\S)\s*$")

# Patron para detectar pares campo: valor dentro de una seccion
FIELD_PATTERN = re.compile(r"^([^:]{2,60}):\s*(.*)$")

# Titulo del formulario (primera(s) linea(s) antes de la seccion 1)
TITLE_LINES_LIMIT = 3


def extraer_texto(pdf_path: str) -> str:
    """Extrae el texto completo del PDF, pagina por pagina, en orden."""
    texto_completo = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            texto = page.extract_text() or ""
            texto_completo.append(texto)
    return "\n".join(texto_completo)


def parsear_formulario(texto: str) -> dict:
    """Convierte el texto plano del formulario en un diccionario estructurado."""
    lineas = [l.strip() for l in texto.split("\n") if l.strip()]

    titulo_formulario = []
    secciones = {}
    seccion_actual = None
    campo_pendiente = None  # para manejar valores que continuan en la siguiente linea

    for linea in lineas:
        match_seccion = SECTION_PATTERN.match(linea)

        if match_seccion and not FIELD_PATTERN.match(linea):
            # Nueva seccion detectada, ej: "6. SARLAFT - Conocimiento del Cliente"
            numero, nombre_seccion = match_seccion.groups()
            clave_seccion = f"{numero}. {nombre_seccion}"
            secciones[clave_seccion] = {}
            seccion_actual = clave_seccion
            campo_pendiente = None
            continue

        if seccion_actual is None:
            # Antes de la primera seccion -> es parte del titulo del formulario
            if len(titulo_formulario) < TITLE_LINES_LIMIT:
                titulo_formulario.append(linea)
            continue

        match_campo = FIELD_PATTERN.match(linea)
        if match_campo:
            campo, valor = match_campo.groups()
            campo = campo.strip()
            valor = valor.strip()
            secciones[seccion_actual][campo] = valor
            campo_pendiente = campo
        else:
            # Linea de continuacion (texto sin "Campo:") se anexa al ultimo campo
            if campo_pendiente:
                secciones[seccion_actual][campo_pendiente] += f" {linea}"
            else:
                # Texto libre de la seccion sin campo asociado (ej. declaraciones)
                secciones[seccion_actual].setdefault("_texto_libre", [])
                secciones[seccion_actual]["_texto_libre"].append(linea)

    return {
        "titulo_formulario": " ".join(titulo_formulario).strip(),
        "secciones": secciones,
    }


def validar_completitud(secciones: dict) -> dict:
    """
    Regla de negocio basica (equivalente a la revision manual actual):
    un campo se considera 'vacio' si no tiene valor, o el valor es
    una cadena vacia / marcador tipo '-', 'N/A', etc.
    """
    vacios_o_invalidos = {"", "-", "n/a", "na", "no aplica", "pendiente"}
    campos_vacios = []
    total_campos = 0

    for seccion, campos in secciones.items():
        for campo, valor in campos.items():
            if campo == "_texto_libre":
                continue
            total_campos += 1
            if str(valor).strip().lower() in vacios_o_invalidos:
                campos_vacios.append(f"{seccion} -> {campo}")

    completados = total_campos - len(campos_vacios)
    porcentaje = round((completados / total_campos) * 100, 1) if total_campos else 0.0

    return {
        "campos_totales": total_campos,
        "campos_diligenciados": completados,
        "campos_vacios": campos_vacios,
        "porcentaje_completitud": porcentaje,
        "estado_sugerido": "APROBAR" if not campos_vacios else "RECHAZAR",
    }


def procesar_formulario(pdf_path: str) -> dict:
    texto = extraer_texto(pdf_path)
    datos = parsear_formulario(texto)
    validacion = validar_completitud(datos["secciones"])

    resultado = {
        "archivo_origen": Path(pdf_path).name,
        "fecha_procesamiento": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "titulo_formulario": datos["titulo_formulario"],
        "secciones": datos["secciones"],
        "validacion_completitud": validacion,
    }
    return resultado


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 extraer_vinculacion.py <ruta_al_pdf> [ruta_salida.json]")
        sys.exit(1)

    pdf_path = sys.argv[1]
    salida_path = sys.argv[2] if len(sys.argv) > 2 else "resultado_vinculacion.json"

    resultado = procesar_formulario(pdf_path)

    with open(salida_path, "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)

    # Resumen en consola (similar a lo que hoy ve el auxiliar, pero automatico)
    val = resultado["validacion_completitud"]
    print("=" * 60)
    print(f"Formulario procesado : {resultado['archivo_origen']}")
    print(f"Secciones detectadas : {len(resultado['secciones'])}")
    print(f"Campos totales       : {val['campos_totales']}")
    print(f"Campos diligenciados : {val['campos_diligenciados']}")
    print(f"Completitud          : {val['porcentaje_completitud']}%")
    print(f"Estado sugerido      : {val['estado_sugerido']}")
    if val["campos_vacios"]:
        print("Campos vacios/incompletos:")
        for c in val["campos_vacios"]:
            print(f"  - {c}")
    print(f"JSON exportado en    : {salida_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()
