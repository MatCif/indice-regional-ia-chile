"""Paso 3. Calcula el índice, el rango de puestos de cada región y las categorías.

El rango sale de recalcular el índice 20.000 veces. En cada vuelta cambian a la vez el azar de los
datos y las decisiones de método que otra persona podría haber tomado de otra forma.
"""
import numpy as np
import pandas as pd
from scipy.stats import gamma

from funciones import METODOS, RAIZ, agregar, categoria, conteos, d, escalar, indicadores, pesos, puesto, puntaje_con_referencia, tasa_suavizada, tratar_extremos

N, SEMILLA, AZAR, ESQUEMAS = 20000, 2026, 200, 200
rng = np.random.default_rng(SEMILLA)

# 1. Índice: promedio simple de los diez indicadores en escala de 0 a 100, con los valores extremos tratados
x = indicadores()
p = escalar(x)
indice = agregar(p, pesos.peso)
r = pd.DataFrame({k: p[g.index].mean(axis=1) for k, g in pesos.groupby("dimension", sort=False)}).round(1)
r.insert(0, "indice", indice.round(1))
r["puesto"] = puesto(indice)

# 2. Supuestos que cambian en cada vuelta
cols, poblacion = list(x.columns), (d.poblacion / 1e5).to_numpy()
REGLAS = ["todos", "ia_en_titulo", "con_terminos_respaldados"]
CARRERAS = ["carreras_ia_datos", "carreras_solo_ia"]
# Los sorteos se hacen una sola vez y son los mismos para todas las reglas. Si cada regla tuviera los suyos, al cambiar
# de regla también cambiaría el azar, y ese efecto se le atribuiría a la regla
sorteos = {k: rng.uniform(size=(AZAR, len(d))) for k in ("becas", "investigacion", "publicaciones", "innovacion")}
azar_doctores = 1000 * rng.poisson(d.ocupados_con_doctorado, size=(AZAR, len(d))) / d.ocupados.to_numpy()
# gasto en I+D: donde pocas unidades concentran el gasto, el dato puede cambiar más de un año a otro
azar_gasto = rng.gamma(d.unidades_efectivas, 1 / d.unidades_efectivas, size=(AZAR, len(d)))
escalas = {}  # indicadores en escala de 0 a 100 para cada regla, tipo de carreras, sorteo y método de escala
for i, regla in enumerate(REGLAS):
    for c, carreras in enumerate(CARRERAS):
        base, casos = indicadores(regla, carreras=carreras), conteos(regla)
        m = np.repeat(base.to_numpy()[None], AZAR, axis=0)
        for k in sorteos:  # azar de los conteos: con 1 o 2 casos, la tasa podría haber sido otra
            a, b = tasa_suavizada(casos[k], poblacion)
            m[:, :, cols.index(k)] = gamma.ppf(sorteos[k], casos[k].to_numpy() + a) / (poblacion + b)
        m[:, :, cols.index("doctores")] = azar_doctores
        m[:, :, cols.index("gasto_id")] = base["gasto_id"].to_numpy() * azar_gasto
        for j in range(AZAR):
            sorteo = pd.DataFrame(m[j], index=d.index, columns=cols)
            for e, metodo in enumerate(METODOS):
                escalas[i, c, j, e] = escalar(sorteo, metodo).to_numpy()

z = (x - x.mean()) / x.std()
componente = np.abs(np.linalg.eigh(z.corr())[1][:, -1])
por_tema = 1 / pesos.groupby("tema_ilia")["peso"].transform("size")
esquemas = [np.full(len(cols), 1.0), por_tema.to_numpy(), componente]  # iguales, un voto por tema del ILIA, estadístico
W = np.array([(e / e.sum()) * rng.uniform(0.75, 1.25, len(cols)) for i in range(ESQUEMAS) for e in [esquemas[i % 3]]])


def calcular(f, solo=None):
    """Puntaje de las 16 regiones en una vuelta. Con "solo" se calcula uno de los dos bloques."""
    q = escalas[f["Regla de IA"], f["Qué carreras cuentan"], f["Azar de los datos"], f["Escala"]]
    w = W[f["Pesos"]].copy()
    if solo is not None:
        w[~solo] = 0
    if f["Indicador que se quita"] < len(cols):
        w[f["Indicador que se quita"]] = 0
    w = w / w.sum()
    return q @ w if f["Forma de promediar"] == 0 else np.exp(np.log(1 + 0.99 * q) @ w)


NIVELES = {"Azar de los datos": AZAR, "Escala": len(METODOS), "Forma de promediar": 2, "Pesos": ESQUEMAS,
           "Indicador que se quita": len(cols) + 1, "Regla de IA": len(REGLAS), "Qué carreras cuentan": len(CARRERAS)}
F = pd.DataFrame({k: rng.integers(0, n, N) for k, n in NIVELES.items()})
G = pd.DataFrame({k: rng.integers(0, n, N) for k, n in NIVELES.items()})
S = np.array([calcular(f) for f in F.to_dict("records")])
lugar = lambda s: (-s).argsort(1).argsort(1) + 1
Q = lugar(S)

# 3. Rango de puestos en 90% de las simulaciones. No es un intervalo de confianza: depende de los supuestos que se prueban
r["puesto_desde"], r["puesto_hasta"] = np.quantile(Q, 0.05, axis=0).astype(int), np.quantile(Q, 0.95, axis=0).astype(int)
for nombre, corto in (("Base general", "base"), ("Actividad en IA", "actividad")):
    solo = (pesos.dimension == nombre).to_numpy()
    q = lugar(np.array([calcular(f, solo) for f in F.to_dict("records")]))
    r[f"puesto_{corto}"] = puesto(p.loc[:, solo].mean(axis=1))
    r[f"{corto}_entre_las_8"] = (q <= 8).mean(axis=0).round(2)  # en qué parte de las vueltas está en la mitad de arriba
    r[f"{corto}_desde"], r[f"{corto}_hasta"] = np.quantile(q, 0.05, axis=0).astype(int), np.quantile(q, 0.95, axis=0).astype(int)
r = r.sort_values("indice", ascending=False)

# 4. Comparación entre regiones: en cuántas vueltas la de la fila supera a la de la columna
orden = [list(d.index).index(k) for k in r.index]
gana = pd.DataFrame([[np.nan if i == j else (S[:, i] > S[:, j]).mean() for j in orden] for i in orden],
                    index=r.index, columns=r.index)

# Categorías, y en qué parte de las vueltas se mantiene cada una. Los cortes de 60 y 35 puntos solo tienen
# sentido con la escala min-max y el promedio aritmético, así que aquí se usan solo esas vueltas
r["categoria"] = categoria(indice)
comparables = ((F["Escala"] < 3) & (F["Forma de promediar"] == 0)).to_numpy()
C = np.select([S[comparables] > 60, S[comparables] >= 35], ["Alta", "Intermedia"], "Baja")
for nombre in ("Alta", "Intermedia", "Baja"):
    r[f"veces_{nombre.lower()}"] = pd.Series((C == nombre).mean(axis=0), index=d.index).round(2)
# "En el límite": la categoría se mantiene en menos de dos tercios de las vueltas. Es una convención propia
firmeza = pd.Series({k: r.loc[k, f"veces_{r.categoria[k].lower()}"] for k in r.index})
r["en_el_limite"] = np.where(firmeza < 2 / 3, "si", "no")

# 5. Qué supuesto mueve más el resultado: se cambia uno solo y se mide cuánto se mueve cada región
filas = []
for k in NIVELES:
    otro = F.copy()
    otro[k] = G[k]
    dif = np.abs(lugar(np.array([calcular(f) for f in otro.to_dict("records")])) - Q)
    filas.append({"supuesto": k, "puestos_que_se_mueve_en_promedio": dif.mean().round(2),
                  "region_que_mas_se_mueve": d.index[dif.mean(axis=0).argmax()],
                  "puestos_que_se_mueve_esa_region": dif.mean(axis=0).max().round(2)})

(RAIZ / "resultados").mkdir(exist_ok=True)
tratado = tratar_extremos(x)
referencia = pd.DataFrame({"minimo": tratado.min(), "maximo": tratado.max()})  # para comparar futuras ediciones
referencia["tope"] = referencia["maximo"].where((tratado != x).any())  # solo en los que tienen un valor extremo
referencia.to_csv(RAIZ / "resultados/referencia_2026.csv", index_label="indicador")
assert np.allclose(puntaje_con_referencia(x, referencia), indice)
r.to_csv(RAIZ / "resultados/indice.csv")
x.reindex(r.index).round(6).to_csv(RAIZ / "resultados/indicadores.csv")
p.reindex(r.index).round(1).to_csv(RAIZ / "resultados/indicadores_0_100.csv")
gana.round(2).to_csv(RAIZ / "resultados/comparacion_entre_regiones.csv")
sens = pd.DataFrame(filas).sort_values("puestos_que_se_mueve_en_promedio", ascending=False)
sens.to_csv(RAIZ / "resultados/sensibilidad.csv", index=False)
print(r.to_string())
print(sens.to_string(index=False))
