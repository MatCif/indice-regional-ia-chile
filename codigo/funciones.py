"""Funciones que comparten los pasos 3 y 4: leer datos, calcular indicadores, escalar y agregar."""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import gammaln
from scipy.stats import kurtosis, skew

RAIZ = Path(__file__).resolve().parents[1]
pesos = pd.read_csv(RAIZ / "datos/pesos.csv").set_index("indicador")
d = pd.read_csv(RAIZ / "datos/insumos_regionales.csv").set_index("region").join(
    pd.read_csv(RAIZ / "datos/becas_y_carreras_ia.csv").set_index("region")).join(
    pd.read_csv(RAIZ / "datos/publicaciones_ia.csv").set_index("region")).join(
    pd.read_csv(RAIZ / "datos/gasto_id_region.csv").set_index("region"))
proyectos = pd.read_csv(RAIZ / "datos/proyectos_ia_2021_2025.csv")


def conteos(regla="todos", carreras="carreras_ia_datos", proyectos=proyectos):
    """Casos por región en los cinco indicadores que cuentan proyectos, publicaciones, becas o programas.

    La regla permite contar todos los proyectos de IA o solo una parte: "ia_en_titulo" o "con_terminos_respaldados".
    Las carreras pueden ser las de IA y datos o solo las que nombran la IA ("carreras_solo_ia").
    """
    q = proyectos if regla == "todos" else proyectos[proyectos[regla] == "si"]
    n = q.groupby(["region", "tipo"]).size().unstack(fill_value=0).reindex(d.index, fill_value=0)
    return pd.DataFrame({"carreras": d[carreras], "becas": d.becas_posgrado_ia,
                         "investigacion": n["ciencia"], "publicaciones": d.publicaciones_ia,
                         "innovacion": n["aplicado"]})


def indicadores(regla="todos", **opciones):
    """Los diez indicadores, siempre en relación con el tamaño de la región."""
    x = conteos(regla, **opciones).div(d.poblacion / 1e5, axis=0)
    x["internet"] = d.hogares_internet_fija_pct
    x["doctores"] = 1000 * d.ocupados_con_doctorado / d.ocupados
    x["tecnologia"] = 1000 * d.matricula_tecnologia_presencial / d.poblacion
    x["gasto_id"] = 1000 * d.gasto_id_millones / d.poblacion  # miles de pesos por habitante
    x["empresas"] = 1000 * d.empresas_info_comunicaciones / d.empresas_total
    return x[list(pesos.index)]


def tratar_extremos(x, metodo="JRC"):
    """Reemplaza los valores extremos por el siguiente valor observado.

    JRC: solo si la asimetría supera 2 y la curtosis 3,5, como en las auditorías del Centro Común de Investigación.
    RIS: todo valor a más de 2 desviaciones estándar, y raíz cuadrada si la asimetría aún supera 1,
    como en el Regional Innovation Scoreboard de la Comisión Europea.
    """
    x = x.astype(float).copy()
    for k in x:
        v = x[k].to_numpy(copy=True)
        if metodo == "JRC":
            while abs(skew(v, bias=False)) > 2 and kurtosis(v, bias=False) > 3.5:
                lejos = np.abs(v - np.median(v)) == np.abs(v - np.median(v)).max()
                v[lejos] = v[~lejos].max() if v[lejos][0] > np.median(v) else v[~lejos].min()
        else:
            alto, bajo = v > v.mean() + 2 * v.std(ddof=1), v < v.mean() - 2 * v.std(ddof=1)
            tope, piso = v[~alto].max(), v[~bajo].min()
            v[alto], v[bajo] = tope, piso
            if skew(v, bias=False) > 1:
                v = np.sqrt(v)
        x[k] = v
    return x


METODOS = ["min-max", "min-max sin tratar", "RIS", "z", "rangos", "logaritmo"]


def escalar(x, metodo="min-max"):
    """Lleva cada indicador a una escala de 0 a 100. El método del índice es min-max con los extremos tratados."""
    if metodo in ("min-max", "RIS"):
        x = tratar_extremos(x, "JRC" if metodo == "min-max" else "RIS")
    if metodo == "rangos":
        x = x.rank()
    elif metodo == "logaritmo":
        x = np.log1p(x)
    if metodo == "z":  # misma dispersión para todos y un origen común
        z = (x - x.mean()) / x.std()
        return 100 * (z - z.min().min()) / (z.max().max() - z.min().min())
    return 100 * (x - x.min()) / (x.max() - x.min())


def agregar(p, w, metodo="aritmética"):
    """Promedio ponderado. El geométrico castiga a quien tiene un indicador muy bajo."""
    w = w / w.sum()
    if metodo == "aritmética":
        return (p * w).sum(axis=1)
    return np.exp((np.log(1 + 0.99 * p) * w).sum(axis=1))


def puntaje_con_referencia(x, referencia):
    """Índice con los mínimos y máximos de otra edición, para comparar en el tiempo.

    La referencia de 2026 está en resultados/referencia_2026.csv. Un puntaje puede pasar de 100 si la región supera
    el máximo de ese año. En los indicadores con un valor extremo tratado se usa siempre el tope de la referencia,
    y no uno calculado con los datos nuevos. Así la vara es la misma en todas las ediciones.
    """
    con_tope = referencia["tope"].notna()
    x = x.where(~con_tope, x.clip(upper=referencia["tope"].fillna(np.inf), axis=1))
    p = 100 * (x - referencia["minimo"]) / (referencia["maximo"] - referencia["minimo"])
    return agregar(p, pesos.peso)


def categoria(s):
    """Capacidad alta, intermedia o baja. Los cortes de 60 y 35 puntos son una convención, tomada del ILIA."""
    return pd.Series(np.select([s > 60, s >= 35], ["Alta", "Intermedia"], "Baja"), index=s.index)


def puesto(s):
    return s.rank(ascending=False, method="min").astype(int)


def tasa_suavizada(casos, exposicion):
    """Modelo gamma-Poisson: acerca al promedio del país las tasas que se apoyan en pocos casos.

    Devuelve los dos parámetros del modelo, estimados por máxima verosimilitud.
    """
    y, e = np.asarray(casos, float), np.asarray(exposicion, float)

    def menos_verosimilitud(t):
        a, b = np.exp(t)
        return -(gammaln(y + a) - gammaln(a) + a * np.log(b / (b + e)) + y * np.log(e / (b + e))).sum()

    return np.exp(minimize(menos_verosimilitud, [0, 0], method="Nelder-Mead", options={"maxiter": 5000}).x)
