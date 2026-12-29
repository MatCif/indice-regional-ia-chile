"""Paso 2. Cuenta las becas de posgrado en IA y los programas de IA o datos por región.

Becas: descarga la base abierta de ANID y aplica la regla de regla_ia.py al nombre del programa y a las
palabras clave. Solo guarda el total por región, sin datos de personas.
Carreras: usa datos/programas_ia_datos_2026.csv, extraído de la oferta académica 2026 de SIES.
"""
import re
from pathlib import Path

import pandas as pd

from regla_ia import DATOS, clasificar, normalizar

RAIZ = Path(__file__).resolve().parents[1]
# Versión exacta de la base que usa esta edición (diciembre de 2026). Para actualizar, cambia el código por HEAD
VERSION = "e3997eb6efe732ef84d6d139c7782c2e90f22277"
URL = f"https://raw.githubusercontent.com/ANID-GITHUB/Becas/{VERSION}/BDH_BECAS%20SCH.csv"
INICIO, FIN = 2016, 2025
regiones = pd.read_csv(RAIZ / "datos/insumos_regionales.csv")["region"]
universidades = pd.read_csv(RAIZ / "datos/universidades.csv")


def regiones_de_estudio(institucion):
    """Región de la casa central. Un programa conjunto cuenta en la región de cada universidad."""
    nombre = normalizar(institucion)
    return sorted({r for clave, r in universidades.itertuples(index=False) if f" {clave} " in nombre})


# 1. Becas de magíster y doctorado que se estudian en Chile, según la región de la universidad
becas = pd.read_csv(URL, sep=";", dtype=str, encoding="utf-8-sig")
becas["anio"] = pd.to_numeric(becas["AGNO_FALLO"], errors="coerce")
becas = becas[becas["anio"].between(INICIO, FIN) & becas["NIVEL_BECA"].isin(["MAGISTER", "DOCTORADO"])].copy()
en_chile = becas["DESTINO"] == "NACIONAL"
becas["es_ia"] = [clasificar(p, k)[0] for p, k in
                  zip(becas["PROGRAMA_DE_ESTUDIOS"].fillna(""), becas["PALABRAS_CLAVE"].fillna(""))]
total, total_ia = len(becas), int(becas["es_ia"].sum())
becas = becas[en_chile].copy()
becas["region"] = becas["INSTITUCION_PRINCIPAL"].fillna("").map(regiones_de_estudio)
sin_region = int((becas["region"].str.len() == 0).sum())
n_ia = int(becas["es_ia"].sum())
becas = becas.explode("region")
ia = becas[becas["es_ia"]]

# 2. Programas distintos: el mismo programa de una institución cuenta una vez por región
prog = pd.read_csv(RAIZ / "datos/programas_ia_datos_2026.csv", dtype=str)
prog["es_ia"] = [clasificar(p)[0] for p in prog["programa"]]
prog["cuenta"] = [ia or bool(re.search(DATOS, normalizar(p))) for ia, p in zip(prog["es_ia"], prog["programa"])]
distintos = prog[prog["cuenta"]].drop_duplicates(["region", "institucion", "programa"])

salida = pd.DataFrame({
    "becas_posgrado_ia": ia["region"].value_counts(),
    "becas_posgrado_ia_2021_2025": ia.loc[ia["anio"] >= 2021, "region"].value_counts(),
    "becas_posgrado_total": becas["region"].value_counts(),
    "carreras_ia_datos": distintos["region"].value_counts(),
    "carreras_solo_ia": distintos.loc[distintos["es_ia"], "region"].value_counts(),
}).reindex(regiones).fillna(0).astype(int)
salida.to_csv(RAIZ / "datos/becas_y_carreras_ia.csv")
print(salida.to_string())
print(f"Becas: {total_ia} de IA entre {total:,} de magíster y doctorado. Se estudian en Chile {n_ia}. Sin universidad reconocida: {sin_region}")
print(f"Carreras: {len(distintos)} programas distintos, {distintos['es_ia'].sum()} con IA en el nombre. No cuentan: {sorted(set(prog[~prog['cuenta']]['programa']))}")
