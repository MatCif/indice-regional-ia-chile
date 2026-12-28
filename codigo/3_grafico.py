"""Paso 3. Dibuja la tabla de indicadores por región."""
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
DESTACAR = "Los Ríos"
plt.rcParams["font.family"] = "DejaVu Sans"
TINTA, GRIS = "#1f2933", "#5b6670"
claro, oscuro = np.array([238, 243, 250]) / 255, np.array([15, 95, 196]) / 255

fig = plt.figure(figsize=(10.8, 13.5), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set(xlim=(0, 1080), ylim=(1350, 0))
ax.axis("off")


def t(a, b, s, z, c=TINTA, w=400, h="center", **k):
    ax.text(a, b, s, fontsize=z * 0.72, color=c, fontweight=w, ha=h, va="baseline", **k)


t(70, 150, "Qué tan preparada está cada región\npara la inteligencia artificial", 43, w=700, h="left", linespacing=1.15)
t(70, 212, "Índice de 0 a 100 y los ocho indicadores que lo forman. Más oscuro es mejor", 23, GRIS, h="left")
cortes = {"internet": "Hogares\ncon\ninternet fija", "doctores": "Doctores\nentre\nocupados", "tecnologia": "Estudian\ntecnología\npresencial",
          "carreras": "Carreras\nde IA y\ndatos", "investigacion": "Ciencia\ncon IA", "becas": "Becas\nen IA",
          "innovacion": "Proyectos\naplicados\ncon IA", "empresas": "Empresas\ndigitales"}
for i, k in enumerate(pesos.index):
    t(342 + 88 * i, 352, cortes[k], 15, linespacing=1.2)
    t(342 + 88 * i, 374, pesos.unidad[k], 13, "#75808a")
t(268, 374, "Índice", 19, GRIS, 500)
y = 392
for grupo in ["Adelantadas", "En camino", "Recién partiendo"]:
    t(70, y + 25, grupo, 24, w=700, h="left")
    y += 36
    for reg in r.index[r.grupo == grupo]:
        fuerte = reg == DESTACAR
        t(222, y + 28, reg, 21.5, TINTA if fuerte else GRIS, 700 if fuerte else 400, "right")
        t(268, y + 29, f"{r.indice[reg]:.0f}", 26, w=700)
        for i, k in enumerate(pesos.index):
            v, s = x.loc[reg, k], p.loc[reg, k]
            falta = pd.isna(v)
            color = "white" if falta else tuple(claro + (oscuro - claro) * (s / 100) ** 0.85)
            ax.add_patch(FancyBboxPatch((303 + 88 * i, y + 4.5), 79, 33, boxstyle="round,pad=3,rounding_size=4", fc=color,
                                        ec="#c3cbd2" if falta else "none", ls=":" if falta else "-", lw=0.8))
            dec = 0 if k in ("internet", "tecnologia", "empresas") else 1
            etiqueta = "s/d" if falta else f"{v:.{dec}f}".replace(".", ",")
            t(342 + 88 * i, y + 28, etiqueta, 21, "#75808a" if falta else "white" if s > 64 else TINTA, 700 if fuerte else 400)
        y += 42
    y += 8
t(70, 1272, "PILOTO. Indicadores por habitante o por empresa, para no premiar solo el tamaño.\n"
  "Falta la dimensión de gobernanza. s/d: sin dato.\n"
  "Elaboración propia con datos de Censo 2024, SIES 2025, ANID 2016–2025 y SII 2024.", 17, "#75808a", h="left", linespacing=1.45)
fig.savefig(RAIZ / "resultados/indice_regional_ia.png", dpi=200, facecolor="white")
print("Listo: resultados/indice_regional_ia.png")
