"""Análisis por palabras con la traducción de AFINN de jboscomendoza/rpubs."""

import csv
from pathlib import Path

from .nlp import tokenificacion


def cargar_lexico():
    """Carga palabras individuales y conserva la primera puntuación de cada una."""
    ruta = Path(__file__).parent / "datos" / "lexico_afinn.en.es.csv"
    lexico = {}
    with ruta.open(encoding="cp1252", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            palabras = tokenificacion(fila["Palabra"])
            if len(palabras) == 1:
                lexico.setdefault(palabras[0], int(fila["Puntuacion"]))
    return lexico


def analizar_sentimiento(texto, lexico=None):
    """Suma las puntuaciones de las palabras y clasifica el texto en español."""
    if lexico is None:
        lexico = cargar_lexico()

    puntuacion = 0
    for palabra in tokenificacion(texto):
        puntuacion += lexico.get(palabra, 0)

    if puntuacion > 0:
        sentimiento = "Positivo"
    elif puntuacion < 0:
        sentimiento = "Negativo"
    else:
        sentimiento = "Neutro"

    return {"Sentimiento": sentimiento, "Puntuación": puntuacion}
