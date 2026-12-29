"""Comprueba los datos del Censo de datos/insumos_regionales.csv contra las bases del INE.

Usa las bases de personas y de hogares del Censo de Población y Vivienda 2024 en formato parquet
(personas_censo2024.parquet y hogares_censo2024.parquet), que se descargan de https://www.censo2024.cl.
Los códigos son los del diccionario de variables del INE:
- sit_fuerza_trabajo = 1: persona ocupada
- cine11 = 11: nivel de doctorado o equivalente
- p15d_serv_internet_fija y p15b_serv_compu: 1 es sí y 2 es no. El resto no entra en el porcentaje.

Uso: python extraer_censo.py CARPETA_CON_LAS_BASES   (necesita pip install pyarrow)
"""
import sys
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

RAIZ = Path(__file__).resolve().parents[1]
CARPETA = Path(sys.argv[1])


def contar(archivo, columnas):
    """Cuenta los casos de cada combinación por partes, para no cargar toda la base en memoria."""
    partes = [parte.to_pandas().astype("float32").groupby(columnas, dropna=False).size()
              for parte in pq.ParquetFile(CARPETA / archivo).iter_batches(1_000_000, columns=columnas)]
    return pd.concat(partes).groupby(level=columnas, dropna=False).sum().rename("casos").reset_index()


def suma(tabla, filtro=None):
    return (tabla if filtro is None else tabla[filtro]).groupby("region")["casos"].sum()


p = contar("personas_censo2024.parquet", ["region", "sit_fuerza_trabajo", "cine11"])
ocupado = p["sit_fuerza_trabajo"] == 1
salida = pd.DataFrame({
    "poblacion": suma(p),
    "ocupados": suma(p, ocupado),
    "ocupados_con_doctorado": suma(p, ocupado & (p["cine11"] == 11)),
})
for columna, variable in {"hogares_internet_fija_pct": "p15d_serv_internet_fija",
                          "hogares_computador_pct": "p15b_serv_compu"}.items():
    h = contar("hogares_censo2024.parquet", ["region", variable])
    salida[columna] = (100 * suma(h, h[variable] == 1) / suma(h, h[variable].isin([1, 2]))).round(4)

actual = pd.read_csv(RAIZ / "datos/insumos_regionales.csv").set_index("codigo_region")
salida = salida.loc[actual.index]
iguales = ((salida - actual[salida.columns]).abs() < 0.0001).all().all()
print(salida.assign(region=actual["region"]).set_index("region").to_string())
print(f"Población total: {salida['poblacion'].sum():,}".replace(",", ".") + ". Cifra oficial: 18.480.432")
print("Coincide con datos/insumos_regionales.csv" if iguales else "NO coincide con datos/insumos_regionales.csv")
