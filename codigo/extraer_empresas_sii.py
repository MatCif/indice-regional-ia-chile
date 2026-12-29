"""Comprueba las empresas de datos/insumos_regionales.csv contra el archivo oficial del SII.

Usa "Estadísticas de empresas por región y rubro económico" (PUB_REG_RUBR), que se descarga de
https://www.sii.cl/sobre_el_sii/estadisticas_de_empresas.html. Año comercial 2024.

Uso: python extraer_empresas_sii.py PUB_REG_RUBR.xlsb   (necesita pip install pyxlsb)
"""
import sys
from pathlib import Path

import pandas as pd

from regla_ia import normalizar

RAIZ = Path(__file__).resolve().parents[1]
ANIO = 2024
t = pd.read_excel(sys.argv[1], sheet_name="Datos", header=4, engine="pyxlsb").iloc[:, :4]
t.columns = ["anio", "region", "rubro", "empresas"]
t["empresas"] = pd.to_numeric(t["empresas"], errors="coerce").fillna(0)
t = t[pd.to_numeric(t["anio"], errors="coerce") == ANIO]
actual = pd.read_csv(RAIZ / "datos/insumos_regionales.csv").set_index("region")
CLAVES = {normalizar(r).split()[-1]: r for r in actual.index}  # por ejemplo, "RIOS": "Los Ríos"
CLAVES["AISEN"] = "Aysén"
t["region"] = t["region"].map(lambda s: next((r for k, r in CLAVES.items() if f" {k} " in normalizar(s)), None))
salida = pd.DataFrame({
    "empresas_info_comunicaciones": t[t["rubro"].str.startswith("J ")].groupby("region")["empresas"].sum(),
    "empresas_total": t.groupby("region")["empresas"].sum(),
}).loc[actual.index].astype(int)
iguales = (salida == actual[salida.columns]).all().all()
print(salida.to_string())
print("Coincide con datos/insumos_regionales.csv" if iguales else "NO coincide con datos/insumos_regionales.csv")
