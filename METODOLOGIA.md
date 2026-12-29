# Metodología

El índice sigue los pasos que recomiendan la OCDE y el Centro Común de Investigación de la Comisión Europea para construir índices compuestos ([Handbook on Constructing Composite Indicators, 2008](https://www.oecd.org/en/publications/handbook-on-constructing-composite-indicators-methodology-and-user-guide_9789264043466-en.html)). Todo el cálculo está en `codigo/` y se puede repetir. El porqué de cada decisión, y qué pasa si se toma otra, está en [DECISIONES.md](DECISIONES.md). El origen de los datos está en [FUENTES.md](FUENTES.md).

## 1. Qué mide y qué no

Mide las capacidades de cada región de Chile para desarrollar inteligencia artificial: las condiciones que lo permiten y la investigación e innovación que ya existe. No mide cuánto se usa la IA ni la calidad de lo que se hace.

Los temas vienen del Índice Latinoamericano de Inteligencia Artificial (ILIA), de CENIA y CEPAL. No es parte del ILIA ni usa sus puntajes. La gobernanza se informa aparte y no suma puntaje.

Los indicadores se ordenan en dos bloques propios. La base general muestra con qué cuenta la región para desarrollar IA, aunque el dato no sea específico de IA. La actividad en IA muestra lo que ya hace.

## 2. Indicadores

| Bloque | Indicador | Cálculo | Período | Tema del ILIA |
|---|---|---|---|---|
| Base general | Hogares con internet fija | Porcentaje de hogares | 2024 | Infraestructura |
| Base general | Doctores entre ocupados | Ocupados con doctorado por cada mil ocupados | 2024 | Talento humano avanzado |
| Base general | Estudian tecnología presencial | Matrícula presencial del área Tecnología por cada mil habitantes | 2025 | Formación profesional |
| Base general | Gasto en I+D | Miles de pesos ejecutados en la región por habitante, de Estado, universidades, empresas e instituciones sin fines de lucro | 2023 | Innovación y desarrollo |
| Base general | Empresas digitales | Empresas de información y comunicaciones por cada mil empresas | 2024 | Innovación y desarrollo |
| Actividad en IA | Carreras de IA y datos | Programas distintos por cada 100 mil habitantes | Oferta 2026 | Formación profesional |
| Actividad en IA | Becas en IA | Becas ANID de magíster y doctorado en IA que se estudian en Chile, por cada 100 mil habitantes, según la región de la universidad | 2016 a 2025 | Talento humano avanzado |
| Actividad en IA | Ciencia con IA | Proyectos científicos de ANID con IA por cada 100 mil habitantes | 2021 a 2025 | Investigación |
| Actividad en IA | Publicaciones de IA | Artículos, revisiones y ponencias con tema principal de IA y autores de la región, por cada 100 mil habitantes | 2020 a 2024 | Investigación |
| Actividad en IA | Proyectos aplicados con IA | Proyectos de Startup Ciencia, FONDEF, FONIS y Corfo con IA por cada 100 mil habitantes | 2021 a 2025 | Innovación y desarrollo |

Se buscó, para cada tema del ILIA, un dato público en las 16 regiones que no repitiera a otro. Todos se miden en relación con el tamaño de la región, para no premiar solo a las más grandes. No hay datos faltantes en las 16 regiones.

## 3. Cómo se decide si un proyecto es de IA

Lo decide una regla fija, sin que una persona evalúe proyecto por proyecto. Es la que usó la OCDE para medir la IA en proyectos con fondos públicos ([Yamashita y otros, 2021](https://doi.org/10.1787/7b43b038-en)). Un proyecto es de IA si en el título o las palabras clave menciona:

- al menos un término central, que solo puede referirse a IA, como "inteligencia artificial", "machine learning" o "visión por computador"
- o al menos dos conceptos ambiguos distintos, que también se usan en otras áreas, como "redes neuronales" en biología o "aprendizaje profundo" en educación

La OCDE aplicó la regla a resúmenes en inglés. Aquí se usan títulos y palabras clave, porque la base de ANID no trae resúmenes, y la lista de términos en español e inglés es propia. Está completa en `datos/terminos_ia.csv`, con el respaldo de cada término: los ejemplos que publica la OCDE, la lista de AI Watch de la Comisión Europea o ninguno. Esa comparación se hizo con apoyo de un asistente de IA. Sin los 15 términos propios, 500 de los 513 proyectos siguen siendo de IA. Cada código de proyecto se cuenta una sola vez.

La lista indica qué términos explican cada caso. Un proyecto cuenta aunque la IA no sea su tema principal. La columna `ia_en_titulo` separa los 343 proyectos que la mencionan en el título de los 170 que solo la mencionan en las palabras clave.

Las becas usan la misma regla sobre el nombre del programa y las palabras clave. Son 321 de 16.131. El índice usa las 229 que se estudian en Chile, asignadas a la región de la casa central de la universidad. Por región suman 230, porque un programa conjunto cuenta en las dos regiones que lo dictan. Solo se publica el total por región, sin datos de personas. Las carreras se cuentan si llevan IA o ciencia de datos en el nombre, a partir de la oferta 2026 de SIES. Son 253, y 99 nombran la IA. Las otras 154 son de datos: no se revisaron sus mallas, así que su contenido de IA es un supuesto. La sigla LLM no basta por sí sola, porque además de los modelos de lenguaje es el nombre del magíster en Derecho.

Las publicaciones no usan esta regla, sino la clasificación de temas de OpenAlex. Cuentan las que tienen su tema principal en los subcampos "Artificial Intelligence" o "Computer Vision and Pattern Recognition". Son 1.935 participaciones regionales. Una publicación con autores de dos regiones cuenta en ambas. El código de extracción está en `codigo/extraer_publicaciones_openalex.py`.

### Cuánto se equivoca la regla

Con apoyo de un asistente de IA se leyeron los títulos de los 513 proyectos aceptados, y también las palabras clave cuando el término solo aparece ahí. Ninguno usa los términos en otro sentido. También se leyeron unos 500 rechazados con palabras cercanas, como "algoritmo", "inteligente" o "predicción". Unos 15 parecen ser de IA y quedaron fuera, la mayoría porque solo dicen "redes neuronales". Casi todos son de la Metropolitana y Valparaíso, así que la concentración real puede ser algo mayor.

Falta la revisión independiente de dos personas. La muestra de 100 proyectos está en `validacion/muestra_regla.csv` y el acuerdo se calcula con `codigo/validar_regla.py`.

## 4. Del dato al índice

1. Se revisa si algún indicador tiene un valor extremo que distorsione la escala. Solo ocurre en empresas digitales (asimetría de 2,8 y curtosis de 9,6), donde la Metropolitana casi duplica a la región que sigue. Ese valor se reemplaza por el de la segunda región. La tabla muestra siempre el dato original (`resultados/valores_extremos.csv`).
2. Cada indicador se lleva a una escala de 0 a 100, donde 0 es la región con el valor más bajo y 100 la más alta. Un 0 no significa que la región no tenga capacidades.
3. El índice es el promedio de los diez indicadores, todos con el mismo peso.
4. El puntaje es relativo: una región puede mejorar y bajar puntos si otra mejora más. Por eso se guardan los mínimos, máximos y topes de esta edición en `resultados/referencia_2026.csv`, para medir las próximas con la misma vara.
5. Los dos bloques se informan como promedio de sus indicadores. Como tienen cinco cada uno, el índice es también el promedio de los dos bloques.

## 5. Coherencia interna

Esta sección es descriptiva. El índice reúne capacidades distintas, y una región puede tener buena infraestructura y poca investigación sin que eso sea un problema. Por eso un alfa alto no es una meta ni una prueba de calidad, y también puede ser señal de datos repetidos.

Los diez indicadores apuntan en la misma dirección. El alfa de Cronbach es 0,91, y 0,87 sin la Metropolitana. Ningún indicador domina: cada uno aporta entre 7% y 13% de las diferencias entre regiones. Los que menos se relacionan con el resto son el gasto en I+D (0,45) e internet (0,49). Los cinco de actividad en IA son muy parecidos entre sí (alfa de 0,93) y los de la base son más diversos (0,75). El detalle está en `resultados/coherencia.csv`.

Que los indicadores se muevan juntos no prueba que midan IA. También puede significar que varios reflejan lo mismo, como el tamaño de las universidades de la región.

## 6. Rango de puestos

El índice se recalcula 20.000 veces. En cada vuelta cambian a la vez siete cosas:

- el azar de los datos: con uno o dos proyectos o publicaciones, la tasa de una región pequeña podría haber sido otra. También varía el gasto en I+D, y más donde pocas unidades lo concentran, porque ahí basta que una cambie para mover el dato de la región
- la escala: mínimo y máximo con tres tratamientos de valores extremos, puntaje z, rangos o logaritmo
- la forma de promediar: aritmética o geométrica, que castiga a quien tiene un indicador muy bajo
- los pesos: iguales, un voto por tema del ILIA o por componente principal, con variaciones de 25% hacia arriba y abajo
- el indicador que se quita: ninguno o uno de los diez
- la regla de IA: todos los proyectos, solo los que la mencionan en el título o solo los que usan términos con respaldo externo
- las carreras que cuentan: las de IA y datos, o solo las que nombran la IA. Este indicador no lleva azar, porque la oferta de SIES es una lista completa

El rango de puestos es donde cae la región en 90% de las vueltas. No es un intervalo de confianza: depende de los supuestos que se decidió probar, y si se prueban otros puede cambiar.

Para saber cuánto influye cada supuesto se cambia uno solo y se dejan iguales los demás, incluido el azar (`resultados/sensibilidad.csv`):

| Supuesto | Puestos que se mueve una región en promedio |
|---|---|
| Azar de los datos | 0,87 |
| Indicador que se quita | 0,63 |
| Pesos | 0,54 |
| Forma de promediar | 0,46 |
| Escala | 0,42 |
| Qué carreras cuentan | 0,15 |
| Regla de IA | 0,14 |

Hasta la versión 0.9.0 este cálculo tenía un error. Cada regla de IA usaba su propio azar, y por eso la regla parecía mover 0,66 puestos. Con el mismo azar para todas mueve 0,14. El puntaje y el orden de las regiones no cambiaron con la corrección.

## 7. Categorías

- Capacidad alta: más de 60 puntos
- Capacidad intermedia: de 35 a 60 puntos
- Capacidad baja: menos de 35 puntos

Son categorías relativas a las otras regiones de Chile. Los cortes son una convención, tomada de los que usa el ILIA, y no describen etapas de desarrollo ni de adopción.

La categoría de cada región se revisa en las vueltas que usan escala de mínimo y máximo y promedio aritmético, que son las que tienen puntajes comparables con los cortes:

| Región | Puntaje | Capacidad | Se mantiene en |
|---|---|---|---|
| Metropolitana | 84 | Alta | 100% |
| Valparaíso | 77 | Alta | 100% |
| Biobío | 63 | Alta | 82% |
| Antofagasta | 52 | Intermedia | 77% |
| Los Ríos | 48 | Intermedia | 86% |
| Arica y Parinacota | 41 | Intermedia | 79% |
| Magallanes | 31 | Baja, en el límite | 52% |
| La Araucanía | 29 | Baja, en el límite | 66% |
| Maule | 29 | Baja | 72% |
| Tarapacá, Aysén, Atacama, Coquimbo, Los Lagos, O'Higgins y Ñuble | 9 a 22 | Baja | 97% o más |

Estos porcentajes dependen de los supuestos que se prueban. No son la probabilidad de que la región esté en esa categoría.

Magallanes y La Araucanía no deben presentarse como claramente bajas: su categoría se mantiene en menos de dos tercios de las vueltas. Arica es intermedia por su gasto en I+D, que depende de pocas unidades. Sin ese indicador tendría 34 puntos y sería baja.

Lo que se puede afirmar:

- Metropolitana y Valparaíso ocupan el 1.º y el 2.º lugar en las 33 formas alternativas de calcular el índice. Biobío ocupa el 3.º en 31.
- Antofagasta ocupa el 4.º lugar en 27, el 5.º en 4 y el 3.º en 2.
- Los Ríos ocupa el 5.º lugar en 25, el 4.º en 4, el 6.º en 3 y el 7.º en una. Es intermedia en las 29 formas que permiten comparar categorías.
- Biobío es alta en 27 de esas 29 formas. En las otras dos queda bajo el corte de 60.
- El corte entre alta e intermedia cae donde hay una diferencia clara: Biobío supera a Antofagasta en 99% de las vueltas.
- Dentro de una categoría el orden no es firme. Por ejemplo, Antofagasta supera a Los Ríos en 73% de las vueltas (`resultados/comparacion_entre_regiones.csv`).

### Los dos bloques por separado

El rango también se calcula para cada bloque (`resultados/indice.csv`). El de actividad en IA es menos firme que el índice, porque varias regiones se apoyan en pocos casos. Estos son los cambios de dos puestos o más al usar otra definición:

| Si se cambia | Regiones que se mueven dos puestos o más en actividad en IA |
|---|---|
| Solo carreras que nombran la IA | Los Ríos del 4.º al 7.º, Antofagasta del 6.º al 4.º, Ñuble del 14.º al 12.º |
| Solo proyectos con la IA en el título | Los Ríos del 4.º al 6.º, Antofagasta del 6.º al 4.º, O'Higgins del 10.º al 13.º |
| Solo proyectos con términos respaldados | Magallanes del 12.º al 15.º |
| Tasas suavizadas | Maule del 5.º al 7.º, O'Higgins del 10.º al 12.º, Magallanes del 12.º al 10.º |
| Un proyecto aplicado menos en la región | Los Ríos del 4.º al 6.º, Aysén del 9.º al 15.º, Atacama del 11.º al 14.º |
| Solo años recientes | Ninguna |
| Sin proyectos para crear redes (FOVI) | Ninguna |

El detalle está en `resultados/actividad_otras_definiciones.csv`. Los tres primeros lugares no cambian en ninguna definición.

## 8. Contraste con otros datos

| Variable | Correlación de rangos | Sin la Metropolitana |
|---|---|---|
| Publicaciones de IA 2020 a 2024 por habitante, comparadas con el índice sin ese indicador | 0,87 | 0,88 |
| Publicaciones de cualquier tema 2020 a 2024 por habitante | 0,81 | 0,83 |
| Jornadas académicas completas 2024 por habitante | 0,86 | 0,83 |
| Índice Regional de Innovación 2017, de Villarroel y Albis, en 15 regiones | 0,64 | 0,56 |
| Órdenes de compra públicas clasificadas como IA, por habitante | -0,05 | -0,21 |

La primera fila es la prueba más exigente: los otros nueve indicadores, que no usan OpenAlex, ya ordenan a las regiones de forma muy parecida a sus publicaciones de IA. El índice también se parece a la capacidad científica general de cada región y, en menor medida, a un índice de innovación hecho por otros autores con datos más antiguos. No se relaciona con las compras públicas de IA. Eso es coherente con lo que declara: mide capacidad para desarrollar y no uso.

### ¿Cuánto agrega frente a una medida más simple?

Se comparó cada medida con las publicaciones de IA por habitante (`resultados/aporte_del_indice.csv`):

| Medida | Correlación de rangos |
|---|---|
| Doctores entre ocupados | 0,49 |
| Jornadas académicas por habitante | 0,69 |
| Publicaciones de cualquier tema por habitante | 0,70 |
| Solo base general | 0,71 |
| Solo actividad en IA, sin publicaciones | 0,73 |
| Índice completo, sin publicaciones | 0,87 |

El índice completo se parece más a las publicaciones de IA que cualquiera de las medidas simples, y más que cada bloque por separado. Son datos de los mismos años y de solo 16 regiones, así que no prueba que el índice pueda predecir.

## 9. Límites

- No incluye en el puntaje la gobernanza, ni la capacidad de cómputo, y no mide uso de IA en empresas o servicios públicos.
- Parte de lo que mide es capacidad científica en general y no solo de IA. Sin los cuatro indicadores académicos, Maule baja del 9.º al 15.º lugar, La Araucanía del 8.º al 12.º y Los Ríos del 5.º al 6.º, y Antofagasta sube al 3.º.
- Los cinco indicadores de la base general no son específicos de IA. Los doctores son de todas las áreas, porque el dato del Censo no trae la especialidad.
- La clasificación de temas de OpenAlex es automática. Un trabajo que aplica IA a salud o a bosques puede quedar en esas áreas y no contarse.
- Puede haber proyectos que usan IA y no lo dicen en el título ni en las palabras clave.
- La región de un proyecto es la de ejecución que registra ANID, que puede ser distinta del lugar donde se usa.
- Las fuentes ven mejor a las universidades que a las empresas. La IA que una empresa desarrolla con fondos propios, sin publicar ni pedir financiamiento público, no aparece. Un puntaje bajo en actividad no prueba que la industria de esa región esté atrasada en IA.
- La región de una empresa es la de su casa matriz, lo que favorece a la Metropolitana.
- La región de una beca es la de la casa central de la universidad. Los programas que se dictan en otra sede, como los de Chillán, no se ven en Ñuble.
- Magallanes, Tarapacá, Atacama y Aysén no tienen programas con IA o ciencia de datos en el nombre.
- Los datos son de años distintos, entre 2016 y 2026.
- La regla dice si un proyecto tiene relación con la IA, no de qué tipo. Desarrollar un modelo, aplicarlo a incendios, estudiar sus efectos sociales o crear una red internacional cuentan igual.
- La lista de proyectos todavía no tiene una revisión humana independiente.
- Con 16 regiones, las correlaciones son una referencia y no una prueba.
- El autor trabaja en Los Ríos. Por eso se publica cómo queda esa región en cada versión alternativa: 5.ª en 25, 4.ª en 4, 6.ª en 3 y 7.ª en una.

El detalle de cada fuente está en [FUENTES.md](FUENTES.md) y el porqué de cada decisión en [DECISIONES.md](DECISIONES.md).
