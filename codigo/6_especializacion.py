"""Paso 6. Totales por región y qué parte de su ciencia es de IA. Complementa al índice y no suma puntaje.

El índice mide por habitante. Una región con mucha ciencia puede aparecer alta aunque dedique poco de ella a la IA.
"""
import pandas as pd

from funciones import RAIZ, conteos, d, proyectos

n = conteos().astype(int)
pi = proyectos["region"].value_counts().reindex(d.index, fill_value=0)
pt = pd.read_csv(RAIZ / "datos/proyectos_totales.csv").set_index("region")["proyectos_totales"].reindex(d.index)
e = pd.DataFrame({
    "publicaciones_ia": d.publicaciones_ia.astype(int), "publicaciones_total": d.publicaciones_total,
    "pct_publicaciones_ia": (100 * d.publicaciones_ia / d.publicaciones_total).round(2),
    "proyectos_ia": pi, "proyectos_total": pt, "pct_proyectos_ia": (100 * pi / pt).round(2)})
for k in ("publicaciones", "proyectos"):
    e[f"puesto_{k}"] = e[f"pct_{k}_ia"].rank(ascending=False, method="min").astype(int)
orden = pd.read_csv(RAIZ / "resultados/indice.csv")["region"]
e = e.loc[orden]
e.to_csv(RAIZ / "resultados/especializacion.csv")

t = pd.DataFrame({
    "poblacion": d.poblacion, "ocupados_con_doctorado": d.ocupados_con_doctorado,
    "estudiantes_tecnologia": d.matricula_tecnologia_presencial, "gasto_id_millones": d.gasto_id_millones.round().astype(int),
    "empresas_digitales": d.empresas_info_comunicaciones, "programas_ia_datos": n.carreras, "becas_ia": n.becas,
    "proyectos_ciencia_ia": n.investigacion, "publicaciones_ia": n.publicaciones, "proyectos_aplicados_ia": n.innovacion}).loc[orden]
t.to_csv(RAIZ / "resultados/totales.csv")
print(e.to_string())
print(t.to_string())
