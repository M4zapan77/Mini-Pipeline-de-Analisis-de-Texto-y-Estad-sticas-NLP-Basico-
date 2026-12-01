"""Detectar el formato del texto dado y hacer la transformación a un formato estandarizado."""
import os
import pypdf
import docx
def txt_a_texto(txt_path):
    """si el archivo dado es txt utilizaremos esta funcion donde se regresara el archivo en formato para leer y manipular """
    try:
        with open(txt_path, encoding="utf-8-sig") as archivo:
            return archivo.read()
    except UnicodeDecodeError:
        with open(txt_path, encoding="cp1252") as archivo:
            return archivo.read()
    
def pdf_a_texto(pdf_path):
    """si el archivo dado es pdf utilizaremos esta funcion donde se regresara el archivo en formato para leer y manipular,
    para ello incorporamos la libreria de pypdf"""
    reader = pypdf.PdfReader(pdf_path)
    texto = ""
    for pagina in reader.pages:
        contenido = pagina.extract_text()
        if contenido:
            texto += contenido + "\n"
    return texto

def docx_a_texto(docx_path):
    """si el archivo dado es docx utilizaremos esta funcion donde se regresara el archivo en formato para leer y manipular,
     agregaremos la libreria de docx para poder utlizar """
    doc = docx.Document(docx_path)
    texto = ""
    for parrafo in doc.paragraphs:
        texto += parrafo.text + "\n"
    return texto

def texto():
    """Funcion principal de archivos, donde daremos el archivo y realizaremos la conversion del doc"""
    ruta_archivo = input("Ingrese la ruta del archivo (.txt, .pdf o .docx): ")
    ruta_archivo = ruta_archivo.strip().strip('"')
    if not os.path.isfile(ruta_archivo):
        print("El archivo no existe.")
        return ""
    extension = os.path.splitext(ruta_archivo)[1].lower()
    try:
        if extension == ".txt":
            return txt_a_texto(ruta_archivo)
        elif extension == ".pdf":
            return pdf_a_texto(ruta_archivo)
        elif extension == ".docx":
            return docx_a_texto(ruta_archivo)
        else:
            print("Formato de archivo no soportado.")
            return ""
    except Exception as error:
        print("Error al leer el archivo:", error)
        return ""
if __name__ == "__main__":
    contenido = texto()
    print(contenido)
