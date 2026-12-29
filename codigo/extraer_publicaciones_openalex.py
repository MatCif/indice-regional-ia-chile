"""Cómo se obtuvo datos/publicaciones_ia.csv. No hace falta correrlo para repetir el índice.

Usa una copia local de OpenAlex (noviembre de 2026) con las publicaciones que tienen autores en Chile.
Una publicación es de IA si su tema principal está en los subcampos "Artificial Intelligence" o
"Computer Vision and Pattern Recognition". Cuenta una vez en cada región donde tiene autores.

Uso: python extraer_publicaciones_openalex.py CARPETA_CON_LAS_TABLAS
"""
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
CARPETA = Path(sys.argv[1])
SUBCAMPOS = ["Artificial Intelligence", "Computer Vision and Pattern Recognition"]


def leer(tabla, columnas):
    return pd.read_parquet(CARPETA / f"{tabla}.parquet", columns=columnas)


obras = leer("OA_obras", ["id", "anio", "tipo", "retractada"])
obras["anio"] = pd.to_numeric(obras["anio"], errors="coerce")
obras = obras[obras["anio"].between(2020, 2024) & obras["tipo"].isin(["article", "review", "conference-paper"])
              & ~obras["retractada"].astype(str).str.lower().isin(["true", "1"])]
temas = leer("OA_temas", ["obra_id", "puntaje", "subcampo"])
temas["puntaje"] = pd.to_numeric(temas["puntaje"], errors="coerce")
temas = temas.sort_values("puntaje", ascending=False).drop_duplicates("obra_id")
t = leer("OA_obra_region", ["obra_id", "region_codigo", "peso_fraccional"])
t["region_codigo"] = pd.to_numeric(t["region_codigo"], errors="coerce")
t["peso_fraccional"] = pd.to_numeric(t["peso_fraccional"], errors="coerce")
t = t.merge(obras, left_on="obra_id", right_on="id").merge(temas, on="obra_id", how="left")
ia = t[t["subcampo"].isin(SUBCAMPOS)]
recientes = ia[ia["anio"] >= 2022].groupby("region_codigo")["obra_id"].nunique()
ia = ia.groupby("region_codigo")
salida = pd.DataFrame({
    "region": pd.read_csv(RAIZ / "datos/insumos_regionales.csv").set_index("codigo_region")["region"],
    "publicaciones_ia": ia["obra_id"].nunique(),
    "publicaciones_ia_2022_2024": recientes,
    "publicaciones_ia_fraccional": ia["peso_fraccional"].sum().round(2),
    "publicaciones_total": t.groupby("region_codigo")["obra_id"].nunique(),
}).fillna(0)
salida.to_csv(RAIZ / "datos/publicaciones_ia.csv", index=False)
print(salida.to_string(index=False))
