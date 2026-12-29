"""Prueba aparte. ¿Sería más firme el índice con menos indicadores?

Compara la estructura actual con otras tres que juntan o sacan los indicadores con más ceros. La más firme es la que
tiene los rangos de puestos más angostos. Tarda cerca de un minuto y no cambia ningún resultado del índice.
"""
import numpy as np
import pandas as pd
from scipy.stats import gamma

from funciones import METODOS, RAIZ, agregar, conteos, d, escalar, indicadores, tasa_suavizada

N, AZAR, ESQUEMAS = 20000, 200, 200
hab = (d.poblacion / 1e5).to_numpy()
BASE = ["internet", "doctores", "tecnologia", "gasto_id", "empresas"]
ESTRUCTURAS = {
    "Actual, diez indicadores": ["carreras", "becas", "investigacion", "publicaciones", "innovacion"],
    "Proyectos científicos y aplicados en un solo indicador": ["carreras", "becas", "proyectos", "publicaciones"],
    "Sin becas": ["carreras", "investigacion", "publicaciones", "innovacion"],
    "Proyectos en un solo indicador y sin becas": ["carreras", "proyectos", "publicaciones"]}


def casos(regla="todos", carreras="carreras_ia_datos"):
    c = conteos(regla, carreras=carreras).copy()
    c["proyectos"] = c["investigacion"] + c["innovacion"]
    return c


def tabla(actividad, c):
    x = indicadores()[BASE].copy()
    for k in actividad:
        x[k] = c[k] / hab
    return x


def simular(actividad):
    """Puesto de cada región en cada vuelta, con los mismos supuestos que el paso 3."""
    rng = np.random.default_rng(2026)
    cols = BASE + actividad
    sorteos = {k: rng.uniform(size=(AZAR, 16)) for k in actividad}
    doctores = 1000 * rng.poisson(d.ocupados_con_doctorado, size=(AZAR, 16)) / d.ocupados.to_numpy()
    gasto = rng.gamma(d.unidades_efectivas, 1 / d.unidades_efectivas, size=(AZAR, 16))
    escalas = {}
    for i, regla in enumerate(["todos", "ia_en_titulo", "con_terminos_respaldados"]):
        for j, carreras in enumerate(["carreras_ia_datos", "carreras_solo_ia"]):
            c = casos(regla, carreras)
            m = np.repeat(tabla(actividad, c).to_numpy()[None], AZAR, axis=0)
            for k in actividad:
                if k != "carreras":
                    a, b = tasa_suavizada(c[k], hab)
                    m[:, :, cols.index(k)] = gamma.ppf(sorteos[k], c[k].to_numpy() + a) / (hab + b)
            m[:, :, cols.index("doctores")] = doctores
            m[:, :, cols.index("gasto_id")] *= gasto
            for s in range(AZAR):
                sorteo = pd.DataFrame(m[s], index=d.index, columns=cols)
                for e, metodo in enumerate(METODOS):
                    escalas[i, j, s, e] = escalar(sorteo, metodo).to_numpy()
    pesos = np.r_[np.full(5, 0.1), np.full(len(actividad), 0.5 / len(actividad))]
    W = np.array([pesos * rng.uniform(0.75, 1.25, len(cols)) for _ in range(ESQUEMAS)])
    F = [rng.integers(0, n, N) for n in (3, 2, AZAR, len(METODOS), ESQUEMAS, 2, len(cols) + 1)]
    es_ia = np.r_[np.zeros(5), np.ones(len(actividad))]
    puntajes = {"indice": np.empty((N, 16)), "actividad": np.empty((N, 16))}
    for t in range(N):
        i, j, s, e, w, promedio, quita = (f[t] for f in F)
        q, peso = escalas[i, j, s, e], W[w].copy()
        if quita < len(cols):
            peso[quita] = 0
        for nombre, parte in (("indice", 1), ("actividad", es_ia)):
            v = peso * parte / (peso * parte).sum()
            puntajes[nombre][t] = q @ v if promedio == 0 else np.exp(np.log(1 + 0.99 * q) @ v)
    return {k: (-v).argsort(1).argsort(1) + 1 for k, v in puntajes.items()}


filas, actual = [], None
for nombre, actividad in ESTRUCTURAS.items():
    c = casos()
    pesos = pd.Series(np.r_[np.full(5, 0.1), np.full(len(actividad), 0.5 / len(actividad))], BASE + actividad)
    indice = agregar(escalar(tabla(actividad, c)), pesos)
    actual = indice if actual is None else actual
    Q = simular(actividad)
    ancho = {k: (np.quantile(v, 0.95, axis=0).astype(int) - np.quantile(v, 0.05, axis=0).astype(int)).mean() for k, v in Q.items()}
    filas.append({"estructura": nombre, "indicadores": 5 + len(actividad),
                  "ancho_del_rango_indice": round(ancho["indice"], 2), "ancho_del_rango_actividad": round(ancho["actividad"], 2),
                  "correlacion_con_la_actual": round(indice.corr(actual, method="spearman"), 2),
                  "mismas_seis_primeras": "si" if list(indice.nlargest(6).index) == list(actual.nlargest(6).index) else "no"})
t = pd.DataFrame(filas)
t.to_csv(RAIZ / "resultados/estructuras.csv", index=False)
print(t.to_string(index=False))
