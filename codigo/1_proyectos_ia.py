"""Paso 1. Identifica los proyectos que trabajan con IA en la base abierta de ANID.

Descarga la base desde el GitHub de ANID, aplica la regla de regla_ia.py al título y las
palabras clave, y guarda la lista en datos/proyectos_ia_2021_2025.csv.
La lista no incluye nombres de personas.
"""
from pathlib import Path

import pandas as pd

from regla_ia import clasificar, normalizar

RAIZ = Path(__file__).resolve().parents[1]
# Versión exacta de la base que usa esta edición (diciembre de 2026). Para actualizar, cambia el código por HEAD
VERSION = "ba704f4a1521f6f13e02b387e7c17b353a24e43d"
URL = f"https://raw.githubusercontent.com/ANID-GITHUB/Historico-de-Proyectos-Adjudicados/{VERSION}/BDH_HISTORICA.csv"
INICIO, FIN = 2021, 2025

REGIONES = {
    "TARAPACA": "Tarapacá", "ANTOFAGASTA": "Antofagasta", "ATACAMA": "Atacama",
    "COQUIMBO": "Coquimbo", "VALPARAISO": "Valparaíso", "HIGGINS": "O'Higgins",
    "MAULE": "Maule", "BIOBIO": "Biobío", "ARAUCANIA": "La Araucanía",
    "LAGOS": "Los Lagos", "AYSEN": "Aysén", "MAGALLANES": "Magallanes",
    "METROPOLITANA": "Metropolitana", "RIOS": "Los Ríos", "ARICA": "Arica",
    "NUBLE": "Ñuble",
}


def region(texto):
    texto = normalizar(texto)
    return next((v for k, v in REGIONES.items() if k in texto), None)


base = pd.read_csv(URL, sep=";", dtype=str, encoding="utf-8-sig")
base["anio"] = pd.to_numeric(base["AGNO_FALLO"], errors="coerce")
base = base[base["anio"].between(INICIO, FIN)].drop_duplicates("CODIGO_PROYECTO").copy()
resultado = [clasificar(t, k) for t, k in zip(base["NOMBRE_PROYECTO"].fillna(""), base["PALABRAS_CLAVES"].fillna(""))]
base[["es_ia", "terminos_centrales", "conceptos_ambiguos"]] = pd.DataFrame(resultado, index=base.index)
base["ia_en_titulo"] = [clasificar(t)[0] for t in base["NOMBRE_PROYECTO"].fillna("")]
base["con_terminos_respaldados"] = [clasificar(t, k, solo_respaldados=True)[0] for t, k in
                                    zip(base["NOMBRE_PROYECTO"].fillna(""), base["PALABRAS_CLAVES"].fillna(""))]
ia = base[base["es_ia"]].copy()
totales = base["REGION_EJECUCION"].map(region).value_counts().rename("proyectos_totales").rename_axis("region")
totales.to_csv(RAIZ / "datos/proyectos_totales.csv")
ia["region"] = ia["REGION_EJECUCION"].map(region)
for k in ("ia_en_titulo", "con_terminos_respaldados"):
    ia[k] = ia[k].map({True: "si", False: "no"})

aplicado = ia["PROGRAMA"].isin(["CORFO", "FONDEF", "FONIS"]) | ia["INSTRUMENTO"].str.contains(
    "START|EMPRES|INNOVA", na=False)
ia["tipo"] = aplicado.map({True: "aplicado", False: "ciencia"})

salida = ia[["CODIGO_PROYECTO", "anio", "PROGRAMA", "INSTRUMENTO", "NOMBRE_PROYECTO", "region", "tipo",
             "terminos_centrales", "conceptos_ambiguos", "ia_en_titulo", "con_terminos_respaldados"]].rename(columns=str.lower)
salida["anio"] = salida["anio"].astype(int)
salida = salida.sort_values(["anio", "codigo_proyecto"])
salida.to_csv(RAIZ / f"datos/proyectos_ia_{INICIO}_{FIN}.csv", index=False)
print(f"{len(salida)} proyectos con IA de {len(base):,} adjudicados entre {INICIO} y {FIN}")
print(salida.groupby(["region", "tipo"]).size().unstack(fill_value=0).to_string())
