"""Detectar el formato del texto dado y hacer la transformación a un formato estandarizado."""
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
