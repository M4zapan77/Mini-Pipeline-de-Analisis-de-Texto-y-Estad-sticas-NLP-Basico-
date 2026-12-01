##Procesamiento y Metricas de IA (NLP)
"""Procesamiento de texto y métricas de diversidad léxica en español."""
from .estadisticas import tokenificacion

def filtrar_palabras_funcionales(palabras):
    """Filtra palabras comunes para calcular el top de palabras."""
    comunes = {"el", "la", "los", "las", "un", "una", "unos", "unas","a", "de", "en", "con", "por", "para", "y", "o", "que",
    "al", "del", "se", "es", "no", "sí", "su", "sus", "este", "esta", "estos", "estas","mi", "mis", "tu", "tus",
    "su", "sus", "nuestro", "nuestra", "nuestros", "nuestras", "vosotros", "vosotras", "ellos", "ellas", "yo", "tú", "él", "ella", "nosotros", "nosotras",
    "vos", "ustedes", "ellos", "ellas", "me", "te", "le", "nos", "os", "les", "lo", "la", "los", "las", "un", "una", "unos", "unas","a", "de", "en", "con", "por", "para", "y", "o", "que",
    "al", "del", "se", "es", "no", "sí", "su", "sus", "este", "esta", "estos", "estas","mi", "mis", "tu", "tus"}
    filtradas = []
    for palabra in palabras:
        if palabra not in comunes:
            filtradas.append(palabra)
    return filtradas


def calculo_palabras_distintas(palabras):
    """Devuelve un diccionario con el número de apariciones de cada palabra."""
    frecuencias = {}
    for palabra in palabras:
        if palabra in frecuencias:
            frecuencias[palabra] += 1
        else:
            frecuencias[palabra] = 1
    return frecuencias


def top_palabras(palabras_filtradas):
    """Devuelve hasta cinco palabras con sus frecuencias, de mayor a menor."""
    frecuencias = calculo_palabras_distintas(palabras_filtradas)
    top = []
    while frecuencias and len(top) < 5:
        palabra = max(frecuencias, key=frecuencias.get)
        top.append((palabra, frecuencias[palabra]))
        del frecuencias[palabra]
    return top


def analizador_nlp(texto):
    """Calcula las palabras distintas, la diversidad léxica y el top 5."""
    palabras = tokenificacion(texto)
    frecuencias = calculo_palabras_distintas(palabras)
    distintas = len(frecuencias)
    filtradas = filtrar_palabras_funcionales(palabras)
    diversidad = 0
    if palabras:
        diversidad = distintas / len(palabras)
    return {"Palabras distintas": distintas,"Diversidad léxica": round(diversidad, 2),"Top 5": top_palabras(filtradas)}