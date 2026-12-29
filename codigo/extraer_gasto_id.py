"""Cómo se obtuvo datos/gasto_id_region.csv. No hace falta correrlo para repetir el índice.

Usa la base pública de la Encuesta sobre Gasto y Personal en I+D, año de referencia 2023, del Ministerio de
Ciencia e INE (archivo "base de datos imasd (a) macrozona tamaño 2023"). Cada unidad informa su gasto total
dentro de la institución (D3020, en miles de pesos) y qué porcentaje hizo en cada región (D3039 a D3053 y D3140).
Gasto regional = suma de gasto x porcentaje x factor de expansión.

Control: con el mismo factor, el personal en jornadas completas (C4323) suma 21.199, la cifra oficial.

Uso: python extraer_gasto_id.py ARCHIVO.csv
"""
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
COLUMNAS = dict(zip([f"D{3039 + i}" for i in range(15)] + ["D3140"], [
    "Arica", "Tarapacá", "Antofagasta", "Atacama", "Coquimbo", "Valparaíso", "O'Higgins", "Maule", "Biobío",
    "La Araucanía", "Los Ríos", "Los Lagos", "Aysén", "Magallanes", "Metropolitana", "Ñuble"]))
base = pd.read_csv(sys.argv[1], sep=";", encoding="utf-16", dtype=str)


def numero(columna):
    return pd.to_numeric(base[columna].str.replace(",", ".", regex=False), errors="coerce").fillna(0)


factor = numero("FACTOR_EXPANSION").where(lambda v: v > 0, 1)
print(f"Personal en I+D: {(numero('C4323') * factor).sum():,.0f} jornadas completas. Cifra oficial: 21.199")
total = numero("D3020") * factor / 1000  # millones de pesos
filas = []
for columna, region in COLUMNAS.items():
    v = (total * numero(columna) / 100).loc[lambda s: s > 0].sort_values(ascending=False)
    filas.append({"region": region, "gasto_id_millones": round(v.sum(), 1), "unidades": len(v),
                  # cuántas unidades del mismo tamaño darían la misma concentración: sirve para el rango de puestos
                  "unidades_efectivas": round(v.sum() ** 2 / (v ** 2).sum(), 1),
                  "pct_tres_mayores": round(100 * v[:3].sum() / v.sum(), 1)})
orden = pd.read_csv(RAIZ / "datos/insumos_regionales.csv")["region"]
salida = pd.DataFrame(filas).set_index("region").loc[orden]
salida.to_csv(RAIZ / "datos/gasto_id_region.csv")
print(salida.to_string())
print(f"Total repartido por región: {salida.gasto_id_millones.sum():,.0f} de {total.sum():,.0f} millones de pesos")
