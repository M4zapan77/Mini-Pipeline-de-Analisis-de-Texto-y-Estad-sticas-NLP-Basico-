import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from .archivos import txt_a_texto, pdf_a_texto, docx_a_texto
from .estadisticas import analizar_estadisticas
from .nlp import analizador_nlp
from .sentimientos import analizar_sentimiento

def abrir_ventana():
    ventana = tk.Tk()
    ventana.title("Analizador de texto")
    ventana.minsize(460, 340)
    panel = ttk.Frame(ventana, padding=20)
    panel.pack(fill="both", expand=True)
    ttk.Label(panel, text="Analizador de texto",
              font=("Segoe UI", 16, "bold")).pack(anchor="w")
    resultado = tk.StringVar(value="Selecciona un archivo para comenzar.")
    def seleccionar_archivo():
        ruta = filedialog.askopenfilename(
            parent=ventana,
            title="Selecciona un documento",
            filetypes=[
                ("Archivos de texto", "*.txt"),
                ("Documentos PDF", "*.pdf"),
                ("Documentos de Word", "*.docx"),
            ]
        )
        if not ruta:
            return
        archivo = Path(ruta)
        extension = archivo.suffix.lower()

        try:
            if extension == ".txt":
                contenido = txt_a_texto(ruta)
            elif extension == ".pdf":
                contenido = pdf_a_texto(ruta)
            elif extension == ".docx":
                contenido = docx_a_texto(ruta)
            else:
                messagebox.showwarning("Formato", "Elige un TXT, PDF o DOCX.")
                return
        except Exception as error:
            messagebox.showerror(
                "Error de lectura",
                f"No se pudo leer {archivo.name}.\n\n{error}"
            )
            return
        if not contenido.strip():
            messagebox.showinfo("Archivo vacío", "No se encontró texto para analizar.")
            return
        estadisticas = analizar_estadisticas(contenido)
        nlp = analizador_nlp(contenido)
        try:
            sentimiento = analizar_sentimiento(contenido)
        except (OSError, ValueError) as error:
            messagebox.showerror("Error de análisis", f"No se pudo leer el léxico de sentimientos.\n\n{error}")
            return
        lineas = [archivo.name, ""]
        for nombre, valor in estadisticas.items():
            lineas.append(f"{nombre}: {valor}")
        lineas.extend(["", f"Palabras distintas: {nlp['Palabras distintas']}",
                       f"Diversidad léxica: {nlp['Diversidad léxica']}", "Palabras más frecuentes:"])
        for palabra, frecuencia in nlp["Top 5"]:
            lineas.append(f"  {palabra}: {frecuencia}")
        if not nlp["Top 5"]:
            lineas.append("  Sin palabras después del filtro")
        lineas.extend(["", f"Sentimiento: {sentimiento['Sentimiento']}",
                       f"Puntuación: {sentimiento['Puntuación']}"])
        resultado.set("\n".join(lineas))
    ttk.Button(panel, text="Analizar archivo",
               command=seleccionar_archivo).pack(anchor="w")
    ttk.Label(panel, textvariable=resultado,
              justify="left").pack(anchor="w", pady=16)
    ventana.mainloop()
