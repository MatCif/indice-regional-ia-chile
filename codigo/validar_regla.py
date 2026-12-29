"""Opcional. Compara la regla de IA con la lectura de dos personas que no conocen su respuesta.

1. Cada persona llena su columna en validacion/muestra_regla.csv con "si" o "no".
2. Este código calcula cuánto coinciden entre ellas (kappa de Cohen) y con la regla.
"""
from pathlib import Path

import pandas as pd

from regla_ia import clasificar

m = pd.read_csv(Path(__file__).resolve().parents[1] / "validacion/muestra_regla.csv", dtype=str).fillna("")
m["regla"] = [clasificar(t, k)[0] for t, k in zip(m["titulo"], m["palabras_clave"])]
personas = {c: m[c].str.strip().str.lower().str[:1] for c in ("persona_1", "persona_2")}


def kappa(a, b):
    acuerdo = (a == b).mean()
    azar = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return (acuerdo - azar) / (1 - azar)


for c, r in personas.items():
    listo = r.isin(["s", "n"])
    if not listo.all():
        print(f"{c}: faltan {(~listo).sum()} respuestas")
        continue
    si = r == "s"
    print(f"{c}: de los que la regla acepta, {100 * si[m.regla].mean():.0f}% son de IA. "
          f"De los que rechaza, {100 * si[~m.regla].mean():.0f}% también lo eran. Kappa {kappa(si, m.regla):.2f}")
if all(r.isin(["s", "n"]).all() for r in personas.values()):
    print(f"Entre las dos personas: kappa {kappa(personas['persona_1'] == 's', personas['persona_2'] == 's'):.2f}")
