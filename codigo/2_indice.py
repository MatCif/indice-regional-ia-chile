"""Paso 2. Calcula los indicadores, el índice y la prueba de estabilidad."""
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
SIMULACIONES, SEMILLA = 8000, 1

d = pd.read_csv(RAIZ / "datos/insumos_regionales.csv").set_index("region")
pesos = pd.read_csv(RAIZ / "datos/pesos.csv").set_index("indicador")
proy = pd.read_csv(RAIZ / "datos/proyectos_ia_2021_2025.csv")
# La revisión manual manda: si en revision_manual dice "no", el proyecto no se cuenta.
proy = proy[proy["revision_manual"].fillna("").astype(str).str.lower().str.strip() != "no"]
n = proy.groupby(["region", "tipo"]).size().unstack(fill_value=0).reindex(d.index, fill_value=0)

# 1. Indicadores, siempre en relación con el tamaño de la región
x = pd.DataFrame({
    "internet": d.hogares_internet_fija_pct,
    "doctores": 1000 * d.ocupados_con_doctorado / d.ocupados,
    "tecnologia": 1000 * d.matricula_tecnologia_presencial / d.poblacion,
    "carreras": 1e5 * d.carreras_ia_datos / d.poblacion,
    "investigacion": 1e5 * n["ciencia"] / d.poblacion,
    "becas": 1e5 * d.becas_posgrado_ia / d.poblacion,
    "innovacion": 1e5 * n["aplicado"] / d.poblacion,
    "empresas": 1000 * d.empresas_info_comunicaciones / d.empresas_total,
})[list(pesos.index)]


# 2. Escala de 0 a 100: 0 es la región con menor valor y 100 la con mayor valor
def escala(t):
    return 100 * (t - t.min()) / (t.max() - t.min())


# Si falta un dato, la dimensión se promedia con los indicadores disponibles
def promedio(tabla, w):
    return (tabla * w).sum(axis=1) / (tabla.notna() * w).sum(axis=1)


p = escala(x)
grupos_dim = pesos.groupby("dimension", sort=False)
dim = pd.DataFrame({k: promedio(p[g.index], g.peso_dentro) for k, g in grupos_dim})
w_dim = grupos_dim["peso_dimension"].first()
indice = promedio(dim, w_dim)

# 3. Estabilidad: miles de versiones con otros pesos y otras formas de escalar
azar = np.random.default_rng(SEMILLA)
escalas = [p, x.rank(pct=True) * 100, escala(x.clip(upper=x.quantile(0.9), axis=1)), escala(np.log1p(x))]
puestos = []
for i in range(SIMULACIONES):
    if i % 2:
        w = pd.Series(azar.dirichlet(np.ones(len(x.columns)) * 2), index=x.columns)
    else:
        pd_ = azar.dirichlet(np.ones(len(w_dim)) * 3)
        w = pd.Series({k: pd_[j] / len(g) for j, (_, g) in enumerate(grupos_dim) for k in g.index})
    if i % 3 == 0:
        w[azar.choice(x.columns)] = 0
    puestos.append(promedio(escalas[i % 4], w).rank(ascending=False))
q = pd.DataFrame(puestos)

r = dim.round(1)
r.insert(0, "indice", indice.round(1))
r["puesto"] = indice.rank(ascending=False).astype(int)
r["puesto_minimo"] = q.quantile(0.05).round().astype(int)
r["puesto_maximo"] = q.quantile(0.95).round().astype(int)
en3, en8 = (q <= 3).mean(), (q <= 8).mean()
r["veces_en_top_3"], r["veces_en_top_8"] = en3.round(2), en8.round(2)
# 4. Grupos: regla fija, definida por la estabilidad y no por el puntaje
r["grupo"] = np.select([en3 >= 0.9, en8 >= 0.7], ["Adelantadas", "En camino"], "Recién partiendo")
r = r.sort_values("indice", ascending=False)

# 5. Versión alternativa: internet dentro de "condiciones habilitantes", como en ILIA
hab, ida = ["internet", "doctores", "tecnologia", "carreras"], ["investigacion", "becas", "innovacion", "empresas"]
alt = pd.DataFrame({"habilitantes": p[hab].mean(axis=1), "investigacion_y_adopcion": p[ida].mean(axis=1)})
alt["indice_alternativo"] = alt.mean(axis=1)
alt["puesto_alternativo"] = alt.indice_alternativo.rank(ascending=False).astype(int)

(RAIZ / "resultados").mkdir(exist_ok=True)
r.to_csv(RAIZ / "resultados/indice.csv")
x.reindex(r.index).round(6).to_csv(RAIZ / "resultados/indicadores.csv")
p.reindex(r.index).round(1).to_csv(RAIZ / "resultados/indicadores_0_100.csv")
alt.round(1).reindex(r.index).to_csv(RAIZ / "resultados/version_alternativa.csv")
print(r[["indice", "puesto", "puesto_minimo", "puesto_maximo", "grupo"]].to_string())
