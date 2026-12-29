# Índice Regional de Capacidades para el Desarrollo de Inteligencia Artificial en Chile

Mide las capacidades de cada región de Chile para desarrollar inteligencia artificial, con datos abiertos y un cálculo que cualquiera puede repetir.

> **Estado: piloto.** Los resultados pueden cambiar. Revisa los pendientes antes de citarlo.

![Índice por región](resultados/indice_regional_ia.png)

## Resultado

| Capacidad | Regiones |
|---|---|
| Alta, más de 60 puntos | Metropolitana, Valparaíso, Biobío |
| Intermedia, de 35 a 60 puntos | Antofagasta, Los Ríos, Arica y Parinacota |
| Baja, menos de 35 puntos | Magallanes\*, La Araucanía\*, Maule, Tarapacá, Aysén, Atacama, Coquimbo, Los Lagos, O'Higgins, Ñuble |

\* Cerca del corte: con otros supuestos razonables sería intermedia.

Alta, intermedia y baja son en relación con las otras regiones de Chile. Los cortes son una convención y no etapas de desarrollo.

Metropolitana y Valparaíso son 1.ª y 2.ª en las 33 formas alternativas de calcular el índice, y Biobío es 3.ª en 31. Después el orden es menos firme: Antofagasta es 4.ª en 27 y Los Ríos es 5.ª en 25. Desde ahí conviene leer el rango y no el puesto exacto.

## Cómo usarlo en políticas públicas

El puesto dice poco por sí solo. Lo más útil es ver con qué cuenta cada región, qué hace ya en IA y qué tan firme es esa lectura:

| Perfil | Regiones | Pregunta |
|---|---|---|
| Más base y más actividad | Metropolitana, Valparaíso, Biobío, Antofagasta, Los Ríos | ¿Cómo se conecta lo que ya existe con los problemas de la región? |
| Más base y menos actividad | Magallanes | ¿Qué impide que esa base se convierta en más proyectos de IA? |
| Menos base y más actividad | La Araucanía, Maule | ¿Quiénes sostienen esa actividad y qué necesitan para que dure? |
| Menos base y menos actividad | Aysén, Atacama, Coquimbo, Los Lagos, O'Higgins, Ñuble | ¿Conviene partir por la base o asociarse con una región que ya tenga capacidades? |
| Sin perfil claro | Arica y Parinacota, Tarapacá | Los datos no alcanzan para ubicarla. ¿Qué muestra cada indicador por separado? |

"Más" y "menos" es en comparación con las otras regiones de Chile, no una medida de si las capacidades alcanzan. "Sin perfil claro" significa que la región cambia de lado según los supuestos.

En [FICHAS.md](FICHAS.md) hay una ficha por región con sus fortalezas y brechas frente al país, los casos detrás de los números y una pregunta para partir la conversación.

El índice muestra diferencias. No explica sus causas, no dice qué política funciona y no está hecho para repartir recursos.

## Por qué existe

Chile lidera el ILIA, pero ese índice compara países y no muestra lo que pasa dentro de cada uno. Este lleva la misma idea a las 16 regiones. Hasta donde se pudo revisar, es el primer índice de capacidades en IA por región en Chile. Los trabajos cercanos, como el ICORE y el Índice Regional de Innovación de Villarroel y Albis, están en [DECISIONES.md](DECISIONES.md).

## Qué mide

El índice junta dos cosas que conviene leer por separado, con cinco indicadores cada una:

| Bloque | Qué muestra | Indicadores | Fuente |
|---|---|---|---|
| Base general | Con qué cuenta la región, aunque no sea específico de IA | Internet en los hogares, doctores de todas las áreas, estudiantes de tecnología, gasto en I+D, empresas digitales | Censo 2024, SIES, Ministerio de Ciencia e INE, SII |
| Actividad en IA | Qué está haciendo ya la región en IA | Carreras de IA y datos, becas en IA, proyectos científicos con IA, publicaciones de IA, proyectos aplicados con IA | SIES, ANID, OpenAlex |

| Región | Índice | Rango | Base general | Rango | Actividad en IA | Rango |
|---|---|---|---|---|---|---|
| Metropolitana | 84 | 1 | 83 | 1 | 85 | 1 a 2 |
| Valparaíso | 77 | 2 a 3 | 65 | 2 a 5 | 88 | 1 a 3 |
| Biobío | 63 | 2 a 3 | 63 | 2 a 5 | 62 | 2 a 3 |
| Antofagasta | 52 | 4 a 6 | 65 | 2 a 6 | 38 | 4 a 8 |
| Los Ríos | 48 | 4 a 7 | 55 | 3 a 8 | 40 | 4 a 8 |
| Arica y Parinacota | 41 | 5 a 9 | 61 | 3 a 7 | 21 | 6 a 13 |
| Magallanes | 31 | 6 a 11 | 53 | 3 a 7 | 8 | 8 a 16 |
| La Araucanía | 29 | 5 a 10 | 27 | 8 a 15 | 32 | 4 a 8 |
| Maule | 29 | 5 a 10 | 18 | 10 a 15 | 39 | 4 a 7 |
| Tarapacá | 22 | 9 a 15 | 43 | 7 a 12 | 2 | 11 a 16 |
| Aysén | 21 | 9 a 15 | 29 | 8 a 15 | 13 | 8 a 15 |
| Atacama | 20 | 9 a 15 | 31 | 9 a 14 | 10 | 8 a 15 |
| Coquimbo | 19 | 9 a 14 | 32 | 8 a 12 | 6 | 9 a 16 |
| Los Lagos | 16 | 10 a 15 | 24 | 9 a 14 | 8 | 9 a 16 |
| O'Higgins | 15 | 11 a 16 | 18 | 11 a 16 | 12 | 8 a 16 |
| Ñuble | 9 | 14 a 16 | 10 | 14 a 16 | 7 | 9 a 16 |

El rango muestra entre qué puestos cae la región en 90% de las simulaciones. En actividad en IA los rangos son más anchos, porque varias regiones se apoyan en muy pocos casos.

Arica y Parinacota, Magallanes y Tarapacá tienen un puntaje mucho más alto en base que en actividad. En Maule es al revés: 18 en base y 39 en actividad. Explicar por qué es una buena pregunta para seguir.

## ¿Qué parte de su ciencia es de IA?

El índice mide por habitante. Una región con mucha ciencia puede aparecer alta aunque dedique poco de ella a la IA. Esta tabla muestra esa otra cara y no suma puntaje:

| Región | Publicaciones de IA | % de sus publicaciones | Proyectos de IA | % de sus proyectos ANID |
|---|---|---|---|---|
| Valparaíso | 365 | 2,3% | 79 | 6,9% |
| Maule | 151 | 2,0% | 18 | 4,3% |
| Antofagasta | 89 | 1,5% | 11 | 3,4% |
| Atacama | 19 | 1,3% | 1 | 1,5% |
| Metropolitana | 934 | 1,2% | 307 | 5,7% |
| Biobío | 183 | 1,1% | 51 | 4,8% |
| La Araucanía | 85 | 0,8% | 15 | 2,8% |
| O'Higgins | 9 | 0,7% | 10 | 6,2% |
| Arica | 25 | 0,7% | 2 | 1,6% |
| Aysén | 3 | 0,7% | 1 | 3,3% |
| Tarapacá | 8 | 0,6% | 0 | 0,0% |
| Los Ríos | 36 | 0,6% | 9 | 2,3% |
| Coquimbo | 16 | 0,6% | 2 | 1,4% |
| Los Lagos | 6 | 0,3% | 4 | 3,5% |
| Magallanes | 5 | 0,3% | 1 | 1,3% |
| Ñuble | 1 | 0,2% | 2 | 5,4% |

Los dos casos más claros van en sentido contrario. Los Ríos es 4.ª en actividad en IA por habitante, pero 12.ª en la parte de sus publicaciones que es de IA. O'Higgins es 10.ª por habitante, pero 2.ª en la parte de sus proyectos que es de IA. OpenAlex puede dejar fuera trabajos que aplican IA a bosques, agua o salud, así que el porcentaje real puede ser algo mayor.

En regiones con pocos casos, uno o dos más cambian mucho el porcentaje. Los totales de cada indicador están en `resultados/totales.csv`.

No mide cuánto se usa la IA.

## Gobernanza: primera mirada, sin puntaje

Dos preguntas que se pueden responder con documentos públicos: si la región tiene una estrategia de innovación o de CTCI vigente a diciembre de 2026, y si su Comité Regional de CTCI estaba conformado a diciembre de 2024.

| Región | ¿Estrategia vigente? | Cuál | ¿Comité regional? |
|---|---|---|---|
| Metropolitana | Sí | Política y Estrategia Regional CTI 2025-2035 | Sí |
| Valparaíso | Sin confirmar | Estrategia Regional CTCI en fase final a diciembre de 2024. No se encontró su aprobación | Sí |
| Biobío | Sí | Estrategia Regional CTCI 2023-2033 | Sí |
| Antofagasta | Sí | Estrategia Regional de Innovación 2022-2028 | Sí |
| Los Ríos | Sí | Estrategia Regional CTCI 2026-2037 | Sí |
| Arica | Sí | Estrategia Regional de Innovación 2022-2030 | Sí |
| Magallanes | No | Sin estrategia propia a diciembre de 2024. No se encontró una posterior | Sí |
| La Araucanía | No | Sin estrategia propia a diciembre de 2024. No se encontró una posterior | Sí |
| Maule | Sí | Estrategia Regional CTCI 2026-2036 | Sí |
| Tarapacá | Sí | Estrategia Regional de Innovación 2021-2026 | Sí |
| Aysén | No | Estrategia Regional de Innovación 2014-2020, prorrogada a 2024. No se encontró una posterior | Incompleto |
| Coquimbo | Sí | Estrategia Regional de Innovación 2018-2026 | Sí |
| Atacama | Sin confirmar | Estrategia Regional de Innovación 2020-2025. No se encontró la que la reemplaza | Sí |
| Los Lagos | Sí | Estrategia Regional CTCI 2024-2040 | Sí |
| O'Higgins | Sí | Estrategia Regional de Innovación 2019-2027 | Sí |
| Ñuble | Sí | Estrategia Regional CTCI 2022-2030 | Sí |

"Sin confirmar" significa que no se encontró un documento que lo respalde, no que la estrategia no exista. Si conoces uno, avísame y lo corrijo.

No suma puntaje porque casi todas las regiones tienen comité y la diferencia dependería de una sola respuesta. Al sumarla con el 25% que le da el ILIA, ocho regiones cambiarían de categoría. El detalle está en [DECISIONES.md](DECISIONES.md).

## Cómputo para IA: informativo, sin puntaje

Los centros universitarios de cómputo para IA que se encontraron documentados a diciembre de 2026:

| Región | Universidad y equipo | Tarjetas | Estado |
|---|---|---|---|
| Arica y Parinacota | Universidad de Tarapacá, Centro de supercómputo | 96 | Por abrir (anunciado para enero de 2027) |
| Los Ríos | Universidad Austral de Chile, Patagón | 15 | Funcionando |
| Metropolitana | Universidad de Chile (NLHPC), Leftraru Epu | 12 | Funcionando |
| Biobío | Universidad del Bío-Bío, Pewma | 8 | Funcionando |

La lista parte del análisis de Unholster sobre GPU en Chile (agosto de 2026) y se contrastó con otras fuentes. No suma puntaje porque no cubre a todas las instituciones: varias universidades privadas no aparecen, y eso no significa que no tengan equipos. Las tarjetas son de modelos distintos, así que el número no mide potencia.

Para saber más:

- [FUENTES.md](FUENTES.md): de dónde sale cada dato y qué cuidado tener
- [DECISIONES.md](DECISIONES.md): por qué se hizo así y qué pasa si se cambia
- [METODOLOGIA.md](METODOLOGIA.md): cómo se calcula, paso a paso

## Cómo repetirlo

```bash
pip install -r requirements.txt
python codigo/1_proyectos_ia.py       # descarga la base de ANID y detecta los proyectos con IA
python codigo/2_becas_y_carreras.py   # cuenta becas de ANID y programas de SIES
python codigo/3_indice.py             # calcula el índice, el rango de puestos y las categorías
python codigo/4_robustez.py           # coherencia, otras formas de calcularlo y contraste externo
python codigo/5_grafico.py            # dibuja la tabla, y con el nombre de una región la destaca
python codigo/6_especializacion.py    # totales y qué parte de la ciencia es de IA
python codigo/7_fichas.py             # una ficha por región (FICHAS.md)
python codigo/prueba_estructuras.py   # opcional: compara el índice con versiones de menos indicadores
```

Para probar otros pesos, cambia `datos/pesos.csv` y vuelve a correr los pasos 3, 4 y 5.

## Qué hay en cada carpeta

- `datos/insumos_regionales.csv`: una fila por región con los datos de base
- `datos/proyectos_ia_2021_2025.csv`: los 513 proyectos de IA y los términos que explican cada caso, sin nombres de personas
- `datos/proyectos_totales.csv`: proyectos de ANID de cualquier tema por región, para calcular el porcentaje de IA
- `datos/programas_ia_datos_2026.csv`: los programas de IA o datos de la oferta de SIES
- `datos/becas_y_carreras_ia.csv`: totales por región que genera el paso 2
- `datos/publicaciones_ia.csv`: publicaciones de IA por región, según OpenAlex
- `datos/gasto_id_region.csv`: gasto en I+D por región y qué tan concentrado está
- `datos/iri_2017.csv`: Índice Regional de Innovación de Villarroel y Albis, para contrastar
- `datos/terminos_ia.csv`: términos que usa la regla y el respaldo de cada uno
- `datos/gobernanza.csv`: estrategia y comité de cada región, con su fuente
- `datos/computo.csv`: centros de cómputo para IA documentados, con su fuente
- `datos/universidades.csv`: región de cada universidad, para asignar las becas
- `datos/pesos.csv`: peso de cada indicador
- `datos/diccionario.csv`: qué significa cada columna y de dónde sale
- `codigo/regla_ia.py`: la regla que decide si un proyecto es de IA
- `codigo/extraer_*.py`: cómo se obtuvieron los datos del Censo, la matrícula, las empresas, el gasto en I+D y las publicaciones desde los archivos originales
- `datos/validacion_externa.csv`: datos que el índice no usa y sirven para contrastarlo
- `validacion/`: muestra de 100 proyectos para que dos personas revisen la regla
- `resultados/`: índice con su rango de puestos, indicadores, totales, especialización, sensibilidad, comparaciones y gráfico
- `resultados/referencia_2026.csv`: mínimos y máximos de esta edición, para comparar con las siguientes

## Pendientes

- [ ] Revisión independiente de la regla por dos personas (`validacion/`)
- [ ] Completar la gobernanza: revisar si cada estrategia menciona la IA y si el gobierno regional financia proyectos de IA
- [ ] Separar los proyectos según su tipo: desarrollo de IA, IA aplicada, investigación sobre IA y redes o formación
- [ ] Probar el índice con datos antiguos y ver si anticipa la actividad en IA de los años siguientes
- [ ] Reemplazar empresas digitales por empresas de software y servicios informáticos

## Autoría y licencia

Matías Cifuentes Cifuentes. Es un trabajo personal y no representa la posición de ninguna institución.

El código usa licencia MIT. Los datos y resultados elaborados aquí usan CC BY 4.0. Las fuentes originales mantienen sus propias condiciones.

Si encuentras un error o quieres comentar algo, escríbeme a matiasalejandrocifuentes@gmail.com o abre un "Issue" en este repositorio.
