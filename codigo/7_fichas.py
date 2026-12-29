"""Paso 7. Una ficha por región para usar el índice como guía: con qué cuenta, qué le falta y qué tan firme es la lectura.

Las reglas son las mismas para las 16 regiones y el texto se genera desde los datos, sin editar a mano.
"""
import pandas as pd

from funciones import RAIZ, conteos, indicadores, pesos

SALIDA = RAIZ / "resultados"
leer = lambda ruta: pd.read_csv(RAIZ / ruta).set_index("region")
r, esp, gob = leer("resultados/indice.csv"), leer("resultados/especializacion.csv"), leer("datos/gobernanza.csv")
computo, gasto = leer("datos/computo.csv"), leer("datos/gasto_id_region.csv")
p, x, n = leer("resultados/indicadores_0_100.csv"), indicadores(), conteos().astype(int)
lugar = x.rank(ascending=False, method="min").astype(int)
num = lambda v, dec=1: f"{v:,.{dec}f}".replace(",", " ").replace(".", ",")


def cuantos(v, nombre):
    """1 beca, 2 becas."""
    if v != 1:
        nombre = " ".join(w.replace("ación", "acion") + ("es" if w.endswith("n") else "s") for w in nombre.split())
    return f"{v} {nombre}"


def nivel(parte):
    """Arriba o abajo de la mitad si se cumple en dos tercios de las simulaciones. Si no, no se afirma nada."""
    return "arriba" if parte >= 2 / 3 else "abajo" if parte <= 1 / 3 else "sin certeza"


PERFILES = {
    ("arriba", "arriba"): ("Más base y más actividad", "¿Cómo se conecta lo que ya existe con los problemas de la región?"),
    ("arriba", "abajo"): ("Más base y menos actividad", "¿Qué impide que esa base se convierta en más proyectos de IA?"),
    ("abajo", "arriba"): ("Menos base y más actividad", "¿Quiénes sostienen esa actividad y qué necesitan para que dure?"),
    ("abajo", "abajo"): ("Menos base y menos actividad", "¿Conviene partir por la base o asociarse con una región que ya tenga capacidades?"),
}
SIN_CERTEZA = ("Sin perfil claro", "Los datos no alcanzan para ubicarla. ¿Qué muestra cada indicador por separado?")

filas, md = [], []
for k in r.index:
    f = r.loc[k]
    base, act = nivel(f.base_entre_las_8), nivel(f.actividad_entre_las_8)
    perfil, pregunta = PERFILES.get((base, act), SIN_CERTEZA)
    ancho = f.puesto_hasta - f.puesto_desde
    firmeza = "alta" if ancho <= 2 else "media" if ancho <= 5 else "baja"
    # Primero manda el puesto entre las 16 regiones y después el valor de 0 a 100. Los que no tienen casos van aparte
    orden = pd.DataFrame({"puesto": lugar.loc[k], "valor": -p.loc[k]}).sort_values(["puesto", "valor"])
    con_datos = [i for i in orden.index if x.loc[k, i] > 0]
    fortalezas = [i for i in con_datos if lugar.loc[k, i] <= 8][:3]
    brechas = [i for i in con_datos[::-1] if lugar.loc[k, i] > 8][:3]
    sin_casos = [pesos.nombre[i].lower().replace(" ia", " IA") for i in x.columns if x.loc[k, i] == 0]
    texto = lambda i: f"{pesos.nombre[i].replace('Estudian tecnología presencial', 'Estudiantes de tecnología')} ({lugar.loc[k, i]}.º, {num(x.loc[k, i])} {pesos.unidad[i]})"
    pocos = n.loc[k, ["carreras", "becas", "investigacion", "innovacion"]].sum()
    filas.append({"region": k, "indice": f.indice, "categoria": f.categoria, "puesto_desde": f.puesto_desde,
                  "puesto_hasta": f.puesto_hasta, "firmeza": firmeza, "base": base, "actividad": act, "perfil": perfil,
                  "mas_fuerte": pesos.nombre[orden.index[0]], "mas_debil": pesos.nombre[orden.index[-1]],
                  "pct_publicaciones_ia": esp.pct_publicaciones_ia[k], "pct_proyectos_ia": esp.pct_proyectos_ia[k],
                  "casos_de_ia": pocos, "pregunta": pregunta})
    md += [f"## {'Arica y Parinacota' if k == 'Arica' else k}", "",
           f"Índice {num(f.indice, 0)}, capacidad {f.categoria.lower()}{' (cerca del corte)' if f.en_el_limite == 'si' else ''}. "
           f"Rango de puestos: {f.puesto_desde if ancho == 0 else f'{f.puesto_desde} a {f.puesto_hasta}'}. Firmeza de la lectura: {firmeza}.", "",
           f"- Perfil: {perfil.lower()}. Base {num(f['Base general'], 0)} y actividad en IA {num(f['Actividad en IA'], 0)}",
           "- Fortalezas frente al país: " + (", ".join(texto(i) for i in fortalezas) or f"ninguna entre los 8 primeros puestos. Lo más alto es {texto(con_datos[0])}"),
           "- Brechas frente al país: " + (", ".join(texto(i) for i in brechas) or f"ninguna bajo el 8.º puesto. Lo más bajo es {texto(con_datos[-1])}")]
    if sin_casos:
        md.append(f"- Sin casos en: {', '.join(sin_casos)}")
    md.append(f"- Peso de la IA en su ciencia: {num(esp.pct_publicaciones_ia[k])}% de sus publicaciones y {num(esp.pct_proyectos_ia[k])}% de sus proyectos de ANID")
    md.append(f"- Casos detrás de su actividad: {cuantos(n.carreras[k], 'programa')}, {cuantos(n.becas[k], 'beca')}, "
              f"{cuantos(n.investigacion[k], 'proyecto científico')}, {cuantos(n.innovacion[k], 'proyecto aplicado')} y {cuantos(n.publicaciones[k], 'publicación')}" + (". Son pocos, así que uno más o uno menos cambia la lectura" if pocos < 10 else ""))
    if gasto.unidades_efectivas[k] <= 5:
        md.append(f"- Cuidado con el gasto en I+D: tres unidades concentran {num(gasto.pct_tres_mayores[k], 0)}% del total, así que puede cambiar mucho de un año a otro")
    est = {"si": "vigente", "no": "sin una vigente", "sin confirmar": "sin confirmar"}[gob.estrategia_vigente[k]]
    md.append(f"- Estrategia regional de innovación o CTCI: {est}" + (f" ({gob.estrategia[k]})" if est == "vigente" else ""))
    if k in computo.index:
        c = computo.loc[k]
        md.append(f"- Centro de cómputo para IA: {c.equipo}, {c.institucion}, {c.tarjetas_gpu} tarjetas, {c.estado_dic_2026}")
    md += [f"- Pregunta para la política pública: {pregunta}", ""]

t = pd.DataFrame(filas).set_index("region")
t.to_csv(SALIDA / "fichas_regionales.csv")
orden = [v[0] for v in PERFILES.values()] + [SIN_CERTEZA[0]]
nombre = lambda k: "Arica y Parinacota" if k == "Arica" else k
tabla = ["| Perfil | Regiones | Pregunta |", "|---|---|---|"]
for o in orden:
    q = t[t.perfil == o]
    if len(q):
        tabla.append(f"| {o} | {', '.join(nombre(k) for k in q.index)} | {q.pregunta.iloc[0]} |")
intro = f"""# Fichas por región

Una guía rápida para leer el índice región por región. La genera `codigo/7_fichas.py` desde los datos, con las mismas reglas para las 16.

{chr(10).join(tabla)}

Cómo leerlas:

- El perfil compara a la región con las otras de Chile. Dice "arriba" o "abajo" de la mitad solo si se cumple en dos tercios de las simulaciones. Si no se cumple, queda sin perfil claro
- "Más" y "menos" es en comparación con las otras regiones. Siempre habrá ocho en la mitad de abajo, aunque todas avancen, así que "menos" no significa que no haya capacidades ni que sean insuficientes
- La firmeza depende del rango de puestos: alta si abarca hasta 3 puestos, media si abarca de 4 a 6 y baja si abarca más
- El puesto que aparece junto a cada indicador es solo de ese indicador. Es una fortaleza si está entre los 8 primeros y una brecha si está más abajo. Se muestran hasta tres de cada una, y una región puede tener menos
- Las fuentes ven mejor a las universidades que a las empresas. Lo que una empresa desarrolla con fondos propios no aparece
- Las preguntas son un punto de partida. El índice muestra diferencias, no explica sus causas ni dice qué política funciona
- No sirve para repartir recursos entre regiones

"""
(RAIZ / "FICHAS.md").write_text(intro + "\n".join(md), encoding="utf-8")
print(t[["indice", "puesto_desde", "puesto_hasta", "firmeza", "base", "actividad", "perfil", "mas_fuerte", "mas_debil", "casos_de_ia"]].to_string())
print("\n".join(tabla))
