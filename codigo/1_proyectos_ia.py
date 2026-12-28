"""Paso 1. Identifica los proyectos que trabajan con IA en la base abierta de ANID.

Descarga la base desde el GitHub de ANID, busca términos de IA en el título y las
palabras clave, y guarda la lista en datos/proyectos_ia_2021_2025.csv.
La lista no incluye nombres de personas.
"""
import re
import unicodedata
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
URL = "https://raw.githubusercontent.com/ANID-GITHUB/Historico-de-Proyectos-Adjudicados/HEAD/BDH_HISTORICA.csv"
INICIO, FIN = 2021, 2025

TERMINOS = [
    "INTELIGENCIA ARTIFICIAL", "ARTIFICIAL INTELLIGENCE", "MACHINE LEARNING",
    "APRENDIZAJE AUTOMATICO", "APRENDIZAJE DE MAQUINA", "DEEP LEARNING",
    "APRENDIZAJE PROFUNDO", "REDES NEURONALES", "NEURAL NETWORK",
    "COMPUTER VISION", "VISION POR COMPUTADOR", "VISION ARTIFICIAL",
    "NATURAL LANGUAGE PROCESSING", "PROCESAMIENTO DE LENGUAJE NATURAL",
    "PROCESAMIENTO DEL LENGUAJE NATURAL", "LANGUAGE MODEL", "MODELOS DE LENGUAJE",
    "REINFORCEMENT LEARNING", "APRENDIZAJE POR REFUERZO", "GENERATIVE AI",
    "IA GENERATIVA", "CHATGPT",
]
REGIONES = {
    "TARAPACA": "Tarapacá", "ANTOFAGASTA": "Antofagasta", "ATACAMA": "Atacama",
    "COQUIMBO": "Coquimbo", "VALPARAISO": "Valparaíso", "HIGGINS": "O'Higgins",
    "MAULE": "Maule", "BIOBIO": "Biobío", "ARAUCANIA": "La Araucanía",
    "LAGOS": "Los Lagos", "AYSEN": "Aysén", "MAGALLANES": "Magallanes",
    "METROPOLITANA": "Metropolitana", "RIOS": "Los Ríos", "ARICA": "Arica",
    "NUBLE": "Ñuble",
}


def normalizar(texto):
    texto = unicodedata.normalize("NFD", str(texto))
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn").upper()
    return " " + re.sub(r"\s+", " ", re.sub(r"[^A-Z0-9 ]", " ", texto)) + " "


def region(texto):
    texto = normalizar(texto)
    return next((v for k, v in REGIONES.items() if k in texto), None)


base = pd.read_csv(URL, sep=";", dtype=str, encoding="utf-8-sig")
base["anio"] = pd.to_numeric(base["AGNO_FALLO"], errors="coerce")
base = base[base["anio"].between(INICIO, FIN)].copy()
texto = (base["NOMBRE_PROYECTO"].fillna("") + " ; " + base["PALABRAS_CLAVES"].fillna("")).map(normalizar)
base["termino_detectado"] = texto.str.extract("(" + "|".join(TERMINOS) + ")")[0]
ia = base[base["termino_detectado"].notna()].copy()
ia["region"] = ia["REGION_EJECUCION"].map(region)

aplicado = ia["PROGRAMA"].isin(["CORFO", "FONDEF", "FONIS"]) | ia["INSTRUMENTO"].str.contains(
    "START|EMPRES|INNOVA", na=False)
ia["tipo"] = aplicado.map({True: "aplicado", False: "ciencia"})

salida = ia[["CODIGO_PROYECTO", "anio", "PROGRAMA", "INSTRUMENTO", "NOMBRE_PROYECTO", "region", "tipo",
             "termino_detectado"]].rename(columns=str.lower)
salida["anio"] = salida["anio"].astype(int)
salida["revision_manual"] = ""
salida = salida.sort_values(["anio", "codigo_proyecto"])
archivo = RAIZ / f"datos/proyectos_ia_{INICIO}_{FIN}.csv"
if archivo.exists():  # conserva la revisión manual ya hecha
    previa = pd.read_csv(archivo, dtype=str).dropna(subset=["revision_manual"])
    marcas = previa.drop_duplicates("codigo_proyecto").set_index("codigo_proyecto")["revision_manual"]
    salida["revision_manual"] = salida["codigo_proyecto"].map(marcas).fillna("")
salida.to_csv(archivo, index=False)
print(f"{len(salida)} proyectos con IA de {len(base):,} adjudicados entre {INICIO} y {FIN}")
print(salida.groupby(["region", "tipo"]).size().unstack(fill_value=0).to_string())
