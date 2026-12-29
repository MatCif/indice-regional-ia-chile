"""Paso 5. Dibuja la tabla de indicadores por región, con el rango de puestos."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch

RAIZ = Path(__file__).resolve().parents[1]
r = pd.read_csv(RAIZ / "resultados/indice.csv").set_index("region")
x = pd.read_csv(RAIZ / "resultados/indicadores.csv").set_index("region")
p = pd.read_csv(RAIZ / "resultados/indicadores_0_100.csv").set_index("region")
pesos = pd.read_csv(RAIZ / "datos/pesos.csv").set_index("indicador")
DESTACAR = sys.argv[1] if len(sys.argv) > 1 else ""  # por ejemplo: python codigo/5_grafico.py "Los Ríos"
plt.rcParams["font.family"] = "DejaVu Sans"
TINTA, GRIS = "#1f2933", "#5b6670"
claro, oscuro = np.array([238, 243, 250]) / 255, np.array([15, 95, 196]) / 255

fig = plt.figure(figsize=(10.8, 13.5), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set(xlim=(0, 1080), ylim=(1350, 0))
ax.axis("off")


def t(a, b, s, z, c=TINTA, w=400, h="center", **k):
    ax.text(a, b, s, fontsize=z * 0.72, color=c, fontweight=w, ha=h, va="baseline", **k)


t(70, 150, "Qué capacidades tiene cada región\npara desarrollar inteligencia artificial", 43, w=700, h="left", linespacing=1.15)
t(70, 212, "Índice de 0 a 100, sus diez indicadores y el rango de puestos. Más oscuro es mejor", 21, GRIS, h="left")
cortes = {"internet": "Hogares\ncon\ninternet", "doctores": "Doctores\nentre\nocupados", "tecnologia": "Estudian\ntecnología\npresencial",
          "carreras": "Carreras\nde IA y\ndatos", "investigacion": "Ciencia\ncon IA", "becas": "Becas\nen IA",
          "publicaciones": "Publi-\ncaciones\nde IA", "gasto_id": "Gasto\nen I+D", "innovacion": "Proyectos\naplicados\ncon IA", "empresas": "Empresas\ndigitales"}
col = lambda i: 64 * i + (10 if i >= 5 else 0)  # separación entre los dos bloques
for i, k in enumerate(pesos.index):
    t(329 + col(i), 314, cortes[k], 12, linespacing=1.2)
    t(329 + col(i), 336, pesos.unidad[k], 10, "#75808a")
t(268, 336, "Índice", 19, GRIS, 700)
t(990, 314, "Rango en\n90% de las\nsimulaciones", 12, linespacing=1.2)
t(990, 336, "puesto", 10, "#75808a")
for a, nombre in ((0, "Base general de la región"), (5, "Actividad propia en IA")):
    t((329 + col(a) + 329 + col(a + 4)) / 2, 254, nombre, 16.5, w=700)
    ax.plot([298 + col(a), 360 + col(a + 4)], [263, 263], color="#c3cbd2", lw=1)
y = 350
for grupo, plural, corte in [("Alta", "Capacidad alta", "más de 60 puntos"), ("Intermedia", "Capacidad intermedia", "de 35 a 60 puntos"),
                             ("Baja", "Capacidad baja", "menos de 35 puntos")]:
    t(70, y + 25, plural, 24, w=700, h="left")
    t(384, y + 25, corte, 18, "#75808a", h="left")
    y += 38
    for reg in r.index[r.categoria == grupo]:
        fuerte = reg == DESTACAR
        t(222, y + 28, reg + ("*" if r.en_el_limite[reg] == "si" else ""), 21.5, TINTA if fuerte else GRIS, 700 if fuerte else 400, "right")
        t(268, y + 29, f"{r.indice[reg]:.0f}", 26, w=700)
        for i, k in enumerate(pesos.index):
            v, s = x.loc[reg, k], p.loc[reg, k]
            falta = pd.isna(v)
            color = "white" if falta else tuple(claro + (oscuro - claro) * (s / 100) ** 0.85)
            ax.add_patch(FancyBboxPatch((300.5 + col(i), y + 4.5), 55, 33, boxstyle="round,pad=3,rounding_size=4", fc=color,
                                        ec="#c3cbd2" if falta else "none", ls=":" if falta else "-", lw=0.8))
            dec = 0 if k in ("internet", "tecnologia", "empresas", "publicaciones", "gasto_id") else 1
            etiqueta = "s/d" if falta else f"{v:.{dec}f}".replace(".", ",")
            t(329 + col(i), y + 28, etiqueta, 19, "#75808a" if falta else "white" if s > 64 else TINTA, 700 if fuerte else 400)
        a, b = r.loc[reg, ["puesto_desde", "puesto_hasta"]]
        t(990, y + 28, f"{a}" if a == b else f"{a} a {b}", 21, TINTA if fuerte else GRIS, 700 if fuerte else 400)
        y += 42
    y += 14
t(70, 1280, "* Cerca del corte: con otros supuestos razonables sería intermedia. PILOTO, la gobernanza se informa aparte.\n"
  "Alta y baja en relación con las otras regiones de Chile. Los cortes son una convención, no etapas de desarrollo.\n"
  "Elaboración propia con datos de Censo, SIES, ANID, OpenAlex, SII y encuesta de I+D, 2016 a 2026.", 16, "#75808a", h="left", linespacing=1.45)
archivo = RAIZ / f"resultados/indice_regional_ia{'_destacada' if DESTACAR else ''}.png"
fig.savefig(archivo, dpi=200, facecolor="white")
print(f"Listo: resultados/{archivo.name}")
