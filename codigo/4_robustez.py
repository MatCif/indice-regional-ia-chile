"""Paso 4. Pone a prueba el índice: coherencia interna, otras formas de calcularlo y contraste con datos externos."""
import numpy as np
import pandas as pd

from funciones import RAIZ, agregar, categoria, conteos, d, escalar, indicadores, pesos, proyectos, puesto, tasa_suavizada

SALIDA = RAIZ / "resultados"
x = indicadores()
p = escalar(x)
w = pesos.peso
indice = agregar(p, w)
orden = indice.sort_values(ascending=False).index
sin_rm = [r for r in d.index if r != "Metropolitana"]


# 1. Coherencia: ¿los diez indicadores apuntan a lo mismo?
def alfa(t):
    z = (t - t.mean()) / t.std()
    k = t.shape[1]
    return k / (k - 1) * (1 - z.var().sum() / z.sum(axis=1).var())


def con_el_resto(t):
    z = (t - t.mean()) / t.std()
    return {k: z[k].corr(z.drop(columns=k).mean(axis=1)) for k in z}


coherencia = pd.DataFrame({
    "nombre": pesos.nombre,
    "peso_asignado_pct": 100 * w / w.sum(),
    "influencia_real_pct": {k: 100 * w[k] / w.sum() * np.cov(p[k], indice)[0, 1] / indice.var() for k in p},
    "correlacion_con_el_resto": con_el_resto(x),
    "correlacion_sin_la_Metropolitana": con_el_resto(x.loc[sin_rm]),
}).round(2)

# 2. Otras formas de calcularlo: puesto de cada región
suave = x.copy()
for k, casos in conteos().items():
    a, b = tasa_suavizada(casos, d.poblacion / 1e5)
    suave[k] = (casos + a) / (d.poblacion / 1e5 + b)
z = (x - x.mean()) / x.std()
componente = pd.Series(np.abs(np.linalg.eigh(z.corr())[1][:, -1]), index=x.columns)
habilitante = pesos.tema_ilia.isin(["Infraestructura", "Formación profesional", "Talento humano avanzado"])
ilia = pd.Series(np.where(habilitante, 40 / habilitante.sum(), 35 / (~habilitante).sum()), index=pesos.index)
por_100_mil = lambda casos: 1e5 * casos / d.poblacion
recientes = proyectos[proyectos["anio"] >= 2023].groupby(["region", "tipo"]).size().unstack(fill_value=0).reindex(d.index, fill_value=0)
corta = x.assign(becas=por_100_mil(d.becas_posgrado_ia_2021_2025), publicaciones=por_100_mil(d.publicaciones_ia_2022_2024),
                 investigacion=por_100_mil(recientes["ciencia"]), innovacion=por_100_mil(recientes["aplicado"]))
bloque = lambda base: pd.Series(np.where(pesos.dimension == "Base general", base, 100 - base), index=pesos.index)
sin_redes = proyectos[~proyectos["codigo_proyecto"].str.startswith("FOVI")]  # fondos para redes internacionales
ACADEMICOS = ["doctores", "becas", "investigacion", "publicaciones"]
otras = {
    "indice": indice,
    "sin_tratar_valores_extremos": agregar(escalar(x, "min-max sin tratar"), w),
    "tratamiento_del_RIS": agregar(escalar(x, "RIS"), w),
    "pesos_de_dimension_del_ILIA": agregar(p, ilia),
    "un_voto_por_tema": agregar(p, 1 / pesos.groupby("tema_ilia")["peso"].transform("size")),
    "sin_indicadores_academicos": agregar(p, w.where(~w.index.isin(ACADEMICOS), 0)),
    "sin_indicadores_universitarios": agregar(p, w.where(~w.index.isin(ACADEMICOS + ["carreras", "tecnologia"]), 0)),
    **{f"base_{b}_actividad_{100 - b}": agregar(p, bloque(b)) for b in (30, 40, 60, 70)},
    "carreras_solo_ia": agregar(escalar(indicadores(carreras="carreras_solo_ia")), w),
    "sin_proyectos_de_redes": agregar(escalar(indicadores(proyectos=sin_redes)), w),
    "pesos_por_componente_principal": agregar(p, componente),
    "promedio_geometrico": agregar(p, w, "geométrica"),
    "escala_z": agregar(escalar(x, "z"), w),
    "escala_por_rangos": agregar(escalar(x, "rangos"), w),
    "escala_logaritmica": agregar(escalar(x, "logaritmo"), w),
    "tasas_suavizadas": agregar(escalar(suave), w),
    "solo_ia_en_titulo": agregar(escalar(indicadores("ia_en_titulo")), w),
    "solo_terminos_respaldados": agregar(escalar(indicadores("con_terminos_respaldados")), w),
    "solo_anios_recientes": agregar(escalar(corta), w),
    "publicaciones_fraccionales": agregar(escalar(x.assign(publicaciones=por_100_mil(d.publicaciones_ia_fraccional))), w),
    "con_computadores": agregar(escalar(x.assign(computadores=d.hogares_computador_pct)), pd.concat([w, pd.Series({"computadores": w.iloc[0]})])),
}
otras.update({f"sin_{k}": agregar(p, w.where(w.index != k, 0)) for k in p})
MIN_MAX = [k for k in otras if k not in ("promedio_geometrico", "escala_z", "escala_por_rangos", "escala_logaritmica")]
categorias = pd.DataFrame({k: categoria(otras[k]) for k in MIN_MAX}).loc[orden]
puntajes = pd.DataFrame(otras).loc[orden].round(1)
otras = pd.DataFrame({k: puesto(v) for k, v in otras.items()}).loc[orden]

# El bloque de actividad en IA con otras definiciones. Tiene pocos casos por región y por eso es menos firme que el índice
actividad = list(pesos.index[pesos.dimension == "Actividad en IA"])
bloque_ia = lambda y: escalar(y)[actividad].mean(axis=1)
definiciones = {
    "actividad_en_ia": x, "carreras_solo_ia": indicadores(carreras="carreras_solo_ia"),
    "solo_ia_en_titulo": indicadores("ia_en_titulo"), "solo_terminos_respaldados": indicadores("con_terminos_respaldados"),
    "sin_proyectos_de_redes": indicadores(proyectos=sin_redes), "solo_anios_recientes": corta, "tasas_suavizadas": suave}
act = pd.DataFrame({f"puntaje_{k}": bloque_ia(y).round(1) for k, y in definiciones.items()}
                   | {f"puesto_{k}": puesto(bloque_ia(y)) for k, y in definiciones.items()})
for r in d.index:  # ¿y si cada región tuviera un proyecto aplicado menos?
    menos = x.copy()
    menos.loc[r, "innovacion"] = max(0, x.innovacion[r] - 1e5 / d.poblacion[r])
    act.loc[r, "puesto_con_un_proyecto_aplicado_menos"] = puesto(bloque_ia(menos))[r]
act["puesto_con_un_proyecto_aplicado_menos"] = act["puesto_con_un_proyecto_aplicado_menos"].astype(int)
act = act.sort_values("puntaje_actividad_en_ia", ascending=False)

# ¿Hay valores extremos? Regla del JRC: asimetría mayor que 2 y curtosis mayor que 3,5
extremos = pd.DataFrame({"nombre": pesos.nombre, "asimetria": x.skew(), "curtosis": x.kurt()}).round(2)
extremos["se_trata"] = np.where((extremos.asimetria.abs() > 2) & (extremos.curtosis > 3.5), "si", "no")

# 3. Contraste con datos que el índice no usa
v = pd.read_csv(RAIZ / "datos/validacion_externa.csv").set_index("region").reindex(d.index)
v.insert(0, "publicaciones_total", d.publicaciones_total)
v = v.div(d.poblacion / 1e5, axis=0)
externa = pd.DataFrame([{
    "variable_por_100_mil_habitantes": k, "regiones": int(v[k].notna().sum()),
    "correlacion_de_rangos": indice.corr(v[k], method="spearman"),
    "correlacion_sin_la_Metropolitana": indice[sin_rm].corr(v[k][sin_rm], method="spearman"),
} for k in v]).round(2)

sin_pub = agregar(p, w.where(w.index != "publicaciones", 0))  # ¿el resto del índice anticipa las publicaciones de IA?
anticipa = [sin_pub[r].corr(x.publicaciones[r], method="spearman") for r in (list(d.index), sin_rm)]
externa.loc[len(externa)] = ["publicaciones_ia, comparadas con el índice sin ese indicador", 16, *np.round(anticipa, 2)]

# ¿Cuánto agrega el índice frente a una medida más simple? Se compara cada una con las publicaciones de IA por habitante
base = list(pesos.index[pesos.dimension == "Base general"])
medidas = {
    "Jornadas académicas por habitante": v["jornadas_academicas_2024"],
    "Publicaciones de cualquier tema por habitante": v["publicaciones_total"],
    "Doctores entre ocupados": x.doctores,
    "Solo base general": p[base].mean(axis=1),
    "Solo actividad en IA, sin publicaciones": p[[k for k in actividad if k != "publicaciones"]].mean(axis=1),
    "Índice completo, sin publicaciones": sin_pub}
aporte = pd.DataFrame([{
    "medida": k, "correlacion_con_publicaciones_de_ia": m.corr(x.publicaciones, method="spearman"),
    "sin_la_Metropolitana": m[sin_rm].corr(x.publicaciones[sin_rm], method="spearman")} for k, m in medidas.items()]).round(2)

iri = pd.read_csv(RAIZ / "datos/iri_2017.csv").set_index("region")["iri_2017"]  # índice de innovación de Villarroel y Albis
fuera_rm = iri.index.drop("Metropolitana")
externa.loc[len(externa)] = ["indice_regional_de_innovacion_2017, en puntaje", len(iri), *np.round(
    [indice[r].corr(iri[r], method="spearman") for r in (iri.index, fuera_rm)], 2)]

# 4. ¿Qué pasaría si la gobernanza sumara puntaje? Prueba con el 25% que le da el ILIA. No forma parte del índice
gob = pd.read_csv(RAIZ / "datos/gobernanza.csv").set_index("region").reindex(d.index)
puntaje_gob = 50 * (gob["estrategia_vigente"] == "si") + 50 * (gob["comite_regional"] == "si")
con_gob = 0.75 * indice + 0.25 * puntaje_gob
# "Sin confirmar" no es lo mismo que no tener estrategia: también se muestra qué pasa si se confirma
si_confirma = con_gob + 0.25 * 50 * (gob["estrategia_vigente"] == "sin confirmar")
pd.DataFrame({"indice": indice.round(1), "puesto": puesto(indice), "categoria": categoria(indice), "gobernanza": puntaje_gob,
              "indice_con_gobernanza": con_gob.round(1), "puesto_con_gobernanza": puesto(con_gob),
              "categoria_con_gobernanza": categoria(con_gob), "indice_si_se_confirma": si_confirma.round(1),
              "categoria_si_se_confirma": categoria(si_confirma)}).loc[orden].to_csv(SALIDA / "prueba_gobernanza.csv")

coherencia.to_csv(SALIDA / "coherencia.csv")
otras.to_csv(SALIDA / "otras_formas_de_calcularlo.csv")
puntajes.to_csv(SALIDA / "otras_formas_puntaje.csv")
categorias.to_csv(SALIDA / "otras_formas_categoria.csv")
extremos.to_csv(SALIDA / "valores_extremos.csv")
externa.to_csv(SALIDA / "contraste_externo.csv", index=False)
aporte.to_csv(SALIDA / "aporte_del_indice.csv", index=False)
act.to_csv(SALIDA / "actividad_otras_definiciones.csv")
print(f"Alfa de Cronbach: {alfa(x):.2f}. Sin la Metropolitana: {alfa(x.loc[sin_rm]):.2f}")
print(coherencia.to_string())
print(extremos.to_string())
print(otras.T.to_string())
print(categorias.T.to_string())
print(externa.to_string(index=False))
print(act.T.to_string())
print(aporte.to_string(index=False))
