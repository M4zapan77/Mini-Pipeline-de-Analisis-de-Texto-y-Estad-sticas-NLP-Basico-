
# Mini-Pipeline de Análisis de Texto y Estadísticas

**Proyecto final de Programación I en Python**  
Universidad Iberoamericana León · Ingeniería en Inteligencia Artificial  
Docente: Mtro. Edgar Arenas  
Autores: Diego Isaac Rico Hernández y Mariano Hernández Antuñano  
Fecha de entrega: 1 de diciembre de 2026

## Descripción

Aplicación de escritorio para analizar documentos en español. Desde una ventana de Tkinter puedes seleccionar un archivo TXT, PDF con texto seleccionable o Word (DOCX) y consultar sus estadísticas, palabras frecuentes y sentimiento general.

## Instalación y uso

1. Abre una terminal en la carpeta que contiene `main.py`.
2. Con Python 3 y Tkinter instalados, ejecuta los siguientes comandos:

   ```powershell
   python -m pip install pypdf python-docx
   python main.py
   ```

3. Pulsa **Analizar archivo** y selecciona tu documento. Los resultados aparecen en la misma ventana.

## Cómo se calculan los resultados

- **Estadísticas.** Cuenta palabras, caracteres con y sin espacios y oraciones. Calcula la longitud promedio de las palabras en caracteres y la de las oraciones en palabras.
- **Diversidad léxica.** Divide el número de palabras distintas entre el total de palabras. Las estadísticas y el módulo de NLP usan la misma función para separar y limpiar las palabras.
- **Palabras frecuentes.** Muestra hasta cinco palabras con su número de apariciones. Las palabras comunes, como «el», «de» y «no», cuentan para el total y la diversidad, pero se filtran al elaborar esta lista.
- **Sentimiento.** Suma la puntuación de cada palabra encontrada en el léxico AFINN en español. Una suma mayor que cero indica sentimiento positivo, una menor que cero indica negativo y cero indica neutro. El resultado se basa en palabras individuales y puede pasar por alto negaciones o ironía.

## Archivos del proyecto

| Archivo | Función |
| --- | --- |
| `main.py` | Inicia la aplicación. |
| `analizador/archivos.py` | Extrae texto de TXT, PDF y DOCX. Para TXT admite UTF-8 y Windows-1252. |
| `analizador/estadisticas.py` | Separa las palabras y calcula conteos y promedios. |
| `analizador/nlp.py` | Calcula frecuencias, diversidad léxica y palabras más utilizadas. |
| `analizador/sentimientos.py` | Carga el léxico y calcula la puntuación y clasificación del texto. |
| `analizador/datos/lexico_afinn.en.es.csv` | Contiene las palabras del léxico y sus puntuaciones. Se distribuye con la aplicación. |
| `analizador/interfaz.py` | Gestiona la selección de documentos, los resultados y los avisos de error en Tkinter. |
| `empaquetado/AnalizadorNLP.spec` | Configura la creación del ejecutable e incluye el CSV. |

## Generar el ejecutable en Windows

Desde la carpeta que contiene `main.py`, ejecuta:

```powershell
python -m pip install pyinstaller
python -m PyInstaller empaquetado/AnalizadorNLP.spec
```

El ejecutable se genera en `dist/AnalizadorNLP.exe`.

## Herramientas

El proyecto utiliza Git y GitHub para el control de versiones y Figma para el prototipo de la interfaz.

## Bibliografía

### Bibliotecas externas

- Proyecto pypdf. *Extract Text from a PDF*. En `pdf_a_texto()`, `PdfReader` abre el PDF y `extract_text()` obtiene el texto de cada página. [Guía de extracción de texto](https://pypdf.readthedocs.io/en/stable/user/extract-text.html)
- Proyecto python-docx. *Document objects*. En `docx_a_texto()`, `docx.Document()` abre el documento de Word y `paragraphs` permite recorrer sus párrafos. [Documentación de Document](https://python-docx.readthedocs.io/en/latest/api/document.html)

### Tkinter y funciones de la biblioteca estándar de Python

- Python Software Foundation. *Tkinter*. En `abrir_ventana()`, `Tk()` crea la ventana y `mainloop()` atiende los eventos de la interfaz. [Documentación de Tkinter](https://docs.python.org/es/3/library/tkinter.html)
- Python Software Foundation. *Diálogos de Tkinter*. El botón **Analizar archivo** llama a `filedialog.askopenfilename()` para que el usuario seleccione su documento. [Selección de archivos](https://docs.python.org/es/3/library/dialog.html#tkinter.filedialog.askopenfilename)
- Python Software Foundation. *Tipos integrados*. En `tokenificacion()` se usan `replace()`, `split()` y `lower()` para sustituir signos, separar palabras y convertirlas a minúsculas. [Métodos de las cadenas de texto](https://docs.python.org/es/3/library/stdtypes.html#string-methods)
- Python Software Foundation. *Funciones incorporadas*. En `top_palabras()`, `max(frecuencias, key=frecuencias.get)` selecciona la palabra con mayor número de apariciones. [Documentación de max](https://docs.python.org/es/3/library/functions.html#max)
- Python Software Foundation. *Módulo csv*. En `cargar_lexico()`, `csv.DictReader` permite leer cada fila por los encabezados `Palabra` y `Puntuacion`. [Documentación de DictReader](https://docs.python.org/es/3/library/csv.html#csv.DictReader)

### Fuente del léxico de sentimientos

- jboscomendoza. *sentimientos_afinn*. El archivo `lexico_afinn.en.es.csv` aporta las palabras en español y las puntuaciones que suma `analizar_sentimiento()`. [Repositorio del léxico](https://github.com/jboscomendoza/rpubs/tree/master/sentimientos_afinn)
