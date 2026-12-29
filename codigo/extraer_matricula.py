"""Comprueba la matrícula de datos/insumos_regionales.csv contra la base del SIES.

Usa la base histórica de matrícula en educación superior (Matricula_2007_2025_WEB, publicada en julio de 2025),
que se descarga de https://www.mifuturo.cl/bases-de-datos-de-matriculados/. Suma la matrícula total de 2025 del
área del conocimiento Tecnología en modalidad presencial, de todos los niveles, según la región de la sede.
Una versión posterior de la base puede traer correcciones y dar diferencias.

Uso: python extraer_matricula.py ARCHIVO   (el .zip descargado o el .csv que trae adentro)
"""
import io
import sys
import zipfile
from pathlib import Path

import pandas as pd

from regla_ia import normalizar

RAIZ = Path(__file__).resolve().parents[1]
ANIO = 2025
COLUMNAS = {"ANO": "anio", "REGION": "region", "AREA DEL CONOCIMIENTO": "area", "MODALIDAD": "modalidad",
            "TOTAL MATRICULA": "matricula"}

archivo = Path(sys.argv[1])
if archivo.suffix.lower() == ".zip":
    with zipfile.ZipFile(archivo) as z:
        datos = z.read(next(n for n in z.namelist() if n.lower().endswith(".csv")))
else:
    datos = archivo.read_bytes()
try:
    datos.decode("utf-8")
    codificacion = "utf-8-sig"
except UnicodeDecodeError:
    codificacion = "latin-1"
primera = datos.split(b"\n", 1)[0]
separador = ";" if primera.count(b";") > primera.count(b",") else ","
t = pd.read_csv(io.BytesIO(datos), sep=separador, encoding=codificacion, dtype=str,
                usecols=lambda c: normalizar(c).strip() in COLUMNAS)
t = t.rename(columns=lambda c: COLUMNAS[normalizar(c).strip()])
t["anio"] = t["anio"].str.extract(r"(\d{4})", expand=False).astype(float)  # viene como MAT_2025
t["matricula"] = pd.to_numeric(t["matricula"], errors="coerce").fillna(0)
t = t[(t["anio"] == ANIO) & (t["area"].map(normalizar).str.strip() == "TECNOLOGIA")
      & (t["modalidad"].map(normalizar).str.strip() == "PRESENCIAL")]

actual = pd.read_csv(RAIZ / "datos/insumos_regionales.csv").set_index("region")
CLAVES = {normalizar(r).split()[-1]: r for r in actual.index}  # por ejemplo, "RIOS": "Los Ríos"
CLAVES.update({"AISEN": "Aysén", "BIO BIO": "Biobío"})
t["region"] = t["region"].map(lambda s: next((r for k, r in CLAVES.items() if f" {k} " in normalizar(s)), None))
salida = t.groupby("region")["matricula"].sum().reindex(actual.index).fillna(0).astype(int)
salida = salida.rename("matricula_tecnologia_presencial")
iguales = (salida == actual[salida.name]).all()
print(salida.to_string())
if not iguales:
    print("\nDiferencia con el archivo del índice:")
    print((salida - actual[salida.name]).loc[lambda d: d != 0].to_string())
print("Coincide con datos/insumos_regionales.csv" if iguales else "NO coincide con datos/insumos_regionales.csv")
