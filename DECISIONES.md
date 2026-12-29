# Decisiones metodológicas

Qué se decidió, por qué y qué pasa con el resultado si se decide otra cosa. Los números entre corchetes llevan a las referencias del final. Las pruebas están en `resultados/otras_formas_de_calcularlo.csv` (puestos), `otras_formas_puntaje.csv` (puntajes) y `otras_formas_categoria.csv` (categorías).

## 1. ¿Por qué seguir al ILIA?

El Índice Latinoamericano de Inteligencia Artificial, de CENIA y CEPAL, es la referencia en Chile y la región para medir ecosistemas de IA [1]. Compara 20 países y le da a Chile un solo puntaje, así que no muestra las diferencias internas. Este índice toma sus temas y los lleva a las 16 regiones. El orden en dos bloques es propio.

No es parte del ILIA ni está validado por sus autores.

## 2. ¿Por qué estos diez indicadores?

Se partió de los temas del ILIA y se buscó, para cada uno, un dato que cumpliera cinco criterios:

1. Mide una capacidad para desarrollar IA, o una condición para tenerla.
2. Viene de una fuente abierta que cubre a las 16 regiones con la misma regla.
3. La fuente se actualiza, así que se puede repetir en otra edición.
4. Se puede ajustar por el tamaño de la región.
5. No mide lo mismo que otro que ya está.

Los criterios son iguales para todos los datos, los que entraron y los que no. Que una región suba o baje con un indicador no es motivo para incluirlo ni para sacarlo.

Los indicadores se ordenan en dos bloques de cinco. Unos son generales y otros son específicos de IA, y cada bloque responde una pregunta distinta.

### Base general: ¿con qué cuenta la región?

| Indicador | Tema del ILIA | Por qué sirve | Su punto débil |
|---|---|---|---|
| Hogares con internet fija | Infraestructura | Es la conectividad que se puede medir por región | No mide capacidad de cómputo |
| Doctores entre ocupados | Talento humano avanzado | Muestra la capacidad de investigar que ya trabaja en la región | Son de todas las áreas y no solo de IA |
| Estudian tecnología presencial | Formación profesional | Muestra el talento que se está formando en la región | Incluye carreras que no son de IA |
| Gasto en I+D | Innovación y desarrollo | El ILIA también lo usa. Incluye empresas y Estado | No distingue cuánto es de IA |
| Empresas digitales | Innovación y desarrollo | Aproxima la producción de software | Incluye medios y telecomunicaciones |

### Actividad en IA: ¿qué está haciendo ya?

| Indicador | Tema del ILIA | Por qué sirve | Su punto débil |
|---|---|---|---|
| Carreras de IA y datos | Formación profesional | Muestra la oferta específica | Cuenta programas y no estudiantes |
| Becas en IA | Talento humano avanzado | Muestra el talento avanzado que se forma en la región | Usa la casa central de la universidad. No dice dónde trabaja después la persona |
| Ciencia con IA | Investigación | Mide investigación financiada | Solo cuenta lo que se declara en título o palabras clave |
| Publicaciones de IA | Investigación | Mide resultados de investigación | Clasificación automática |
| Proyectos aplicados con IA | Innovación y desarrollo | Mide desarrollo de soluciones | Pocos casos en regiones pequeñas |

### ¿Por qué mezclar datos generales con datos de IA?

Porque desarrollar IA necesita las dos cosas. Sin personas, conexión e inversión, la actividad en IA es difícil de sostener. Y una buena base no dice por sí sola que la región esté trabajando en IA. El ILIA también combina los dos tipos: mide conectividad y gasto en I+D junto con programas y publicaciones de IA.

El costo es que una cosa compensa a la otra. Magallanes, con 53 en base y 8 en actividad, queda sobre Maule, que tiene 18 y 39. Por eso los dos bloques siempre se muestran por separado.

### ¿Por qué los dos bloques pesan lo mismo?

Tener cinco indicadores en cada uno no demuestra que importen igual. Es una decisión: no se encontró un estudio que diga cuánto vale cada parte para la IA en regiones. Para ver cuánto influye se probó con otros pesos:

- Entre 30% y 70% para la base, los seis primeros lugares no cambian.
- El 7.º lugar sí depende del peso: con más peso en la actividad es Maule, y con pesos iguales o más peso en la base es Magallanes.
- Con 60% o más para la base, Magallanes pasa a capacidad intermedia. Con 30%, Arica pasa a baja.

### ¿Por qué contar las carreras de datos?

Porque la ciencia de datos y la IA comparten buena parte de su formación. Pero no son lo mismo, y no se revisaron las mallas. De los 253 programas, 99 nombran la IA y 154 son de datos. Si se cuentan solo los 99, el orden de los seis primeros y todas las categorías se mantienen. En el bloque de actividad en IA sí hay cambios: Los Ríos baja del 4.º al 7.º, porque sus tres programas son de datos, y Antofagasta sube del 6.º al 4.º.

### ¿Por qué doctores de todas las áreas?

Porque el dato del Censo no trae la especialidad. El ILIA mide el talento avanzado con programas de posgrado en IA, así que esta es una decisión propia. Un doctor en otra área no hace IA necesariamente, pero muestra que la región tiene instituciones que investigan.

Es un indicador discutible. Sin él ninguna región se mueve más de un puesto y ninguna cambia de categoría. Los Ríos y Arica se cambian entre el 5.º y el 6.º lugar.

Al quitar cualquier otro indicador, las cinco primeras regiones son las mismas.

### ¿Por qué las becas se asignan a la universidad?

Una versión anterior usaba la región de origen de la persona. Eso no muestra una capacidad de la región: alguien de Coquimbo puede estudiar y trabajar en Santiago. Ahora cuentan las becas que se estudian en Chile, en la región de la casa central de la universidad. Quedan fuera 92 becas en el extranjero. El cambio no movió los once primeros lugares ni ninguna categoría.

## 3. ¿Pesa demasiado lo académico?

Es la crítica más importante. Cuatro de los diez indicadores son académicos: doctores, becas, ciencia y publicaciones. Al quitar los cuatro a la vez se ve quién depende más de ellos:

- Maule baja del 9.º al 15.º lugar y La Araucanía del 8.º al 12.º
- Los Ríos baja del 5.º al 6.º
- Antofagasta sube al 3.º y pasa a capacidad alta, y Magallanes pasa a intermedia

Si se quitan también las carreras y los estudiantes de tecnología, que dependen de las mismas instituciones, Los Ríos baja al 7.º y La Araucanía al 14.º.

Se mantienen porque el índice mide capacidad para desarrollar IA, y buena parte de esa capacidad está en universidades. Pero el resultado debe leerse así: Maule, La Araucanía y Los Ríos destacan por su ciencia, no por su base productiva.

### ¿Conviene tener menos indicadores?

Becas en IA tiene cero casos en 10 regiones y proyectos científicos en 6. Se probó si juntarlos o sacarlos daba un índice más firme, es decir, con rangos de puestos más angostos (`codigo/prueba_estructuras.py`):

| Estructura | Ancho promedio del rango | Mismas seis primeras |
|---|---|---|
| Actual, diez indicadores | 3,69 puestos | Sí |
| Proyectos científicos y aplicados en un solo indicador | 3,81 puestos | Sí |
| Sin becas | 3,88 puestos | Sí |
| Proyectos en un solo indicador y sin becas | 4,06 puestos | Sí |

No mejora, así que se mantienen los diez. Un cero en estos indicadores es un dato real, porque la fuente está completa: esa región no tiene becas o proyectos de IA.

## 4. ¿Qué quedó fuera?

| Tema del ILIA | Por qué |
|---|---|
| Cómputo | Es una capacidad central para la IA, pero no hay una fuente que cubra a las 16 regiones ni que se actualice. La mejor lista es la de Unholster, de 2026, y no incluye a varias universidades privadas. Se informa aparte, sin puntaje (`datos/computo.csv`) |
| Empresas nuevas de IA | El registro de empresas permite buscar "IA" en el nombre, pero el nombre no dice si la empresa trabaja con IA |
| Avisos de trabajo que piden IA | El Banco Central los mide, pero no publica el dato para cada una de las 16 regiones |
| Datos | El ILIA usa un barómetro que mide países |
| Dispositivos | Los hogares con computador se mueven casi igual que los hogares con internet (correlación de 0,91), así que contarían dos veces lo mismo. Al sumarlos, solo Magallanes cambia de categoría |
| Alfabetización en IA | No se encontró dato comparable en las 16 regiones |
| Adopción | El estudio de Entel y CENIA de 2025 compara a la Metropolitana con el resto del país, con unas 526 respuestas [2]. No alcanza para 16 regiones. Las compras públicas de IA no incluyen a Magallanes y vienen de una clasificación automática |
| Gobernanza | Ver el punto siguiente |

## 5. ¿Por qué la gobernanza se muestra pero no suma puntaje?

En el ILIA la gobernanza vale 25% y reúne estrategia e institucionalidad, vinculación internacional y regulación [3]. La regulación y los acuerdos internacionales dependen sobre todo del nivel nacional, así que darían casi lo mismo en las 16 regiones. Lo que cambia entre regiones es la estrategia y la institucionalidad.

El punto de partida es el informe del Consejo Nacional de CTCI sobre comités y estrategias regionales, con corte a diciembre de 2024 [4]. Desde entonces cambiaron al menos tres regiones: Metropolitana, Maule y Los Ríos tienen estrategias nuevas. Por eso se buscó una actualización para todas las que aparecían sin estrategia vigente o con una que ya venció. El resultado y la fuente de cada una están en `datos/gobernanza.csv`.

No suma puntaje por tres razones:

- Casi no distingue. Quince regiones tienen su comité conformado, así que la diferencia depende de una sola pregunta: si hay estrategia vigente.
- Mueve demasiado. Con el 25% del ILIA, ocho regiones cambiarían de categoría por esa respuesta (`resultados/prueba_gobernanza.csv`).
- Está incompleta. Dos regiones quedan sin confirmar, los comités están a 2024 y las estrategias a 2026, y tener una estrategia no dice si se cumple ni si considera la IA. Si se confirmara la de Atacama, también cambiaría de categoría.

Para que sume en una segunda versión faltan preguntas propias de IA:

1. ¿La estrategia menciona la IA? Hoy está confirmado en Metropolitana, Biobío y Antofagasta. En las demás falta leer el documento.
2. ¿El gobierno regional ha financiado proyectos de IA?
3. ¿Existe una mesa o un acuerdo regional sobre IA o transformación digital?

Conviene que otra persona revise las respuestas, porque el autor trabaja en Los Ríos y conoce mejor esa región.

## 6. ¿Cómo se decide qué es IA?

Con una regla fija, la que usó la OCDE para proyectos con fondos públicos [5]. Un proyecto es de IA si menciona un término que solo puede ser de IA, o dos conceptos ambiguos distintos. Así nadie decide caso a caso y cualquiera puede repetirlo.

- La OCDE la aplicó a resúmenes. Aquí se aplica al título y las palabras clave, porque la base no trae resúmenes.
- La lista de términos es propia. Cada uno indica si lo respaldan los ejemplos de la OCDE o la lista de AI Watch, de la Comisión Europea [6]. Está en `datos/terminos_ia.csv`.
- Sin los 15 términos propios quedan 500 de los 513 proyectos y las categorías no cambian.
- Contando solo los que mencionan la IA en el título, tampoco cambian.

Las publicaciones usan la clasificación de temas de OpenAlex. El ILIA también usa OpenAlex, con otra clasificación.

## 7. ¿Por qué por habitante?

Porque en cifras totales el índice solo ordenaría a las regiones por tamaño. El ILIA hace lo mismo entre países [3]. Los doctores se comparan con los ocupados y las empresas digitales con el total de empresas, que son sus universos naturales.

El ILIA mide el gasto en I+D en relación con el PIB. Aquí se usa por habitante, porque el PIB de las regiones mineras es muy alto y haría ver baja su inversión.

### ¿Por qué mostrar también el porcentaje?

Porque medir por habitante favorece a las regiones con mucha ciencia y poca población. Los Ríos es 4.ª en actividad en IA por habitante, pero 12.ª de 16 en la parte de sus publicaciones que es de IA (0,6%) y 11.ª en la de sus proyectos (2,3%). Las dos lecturas son ciertas y juntas cuentan mejor la historia. Lo mismo vale al revés: O'Higgins es 10.ª por habitante y 2.ª en la parte de sus proyectos que es de IA. Hay que considerar que OpenAlex puede dejar fuera trabajos que aplican IA a bosques, agua o salud.

## 8. ¿Cómo se llevan a una misma escala?

Con mínimo y máximo, de 0 a 100, igual que el ILIA [3] y el Regional Innovation Scoreboard (RIS) de la Comisión Europea [7]. Con puntaje z, rangos o logaritmo, las cinco primeras regiones son las mismas.

Antes se revisan los valores extremos con la regla que aplicó el Centro Común de Investigación (JRC) al Global Innovation Index: asimetría mayor que 2 y curtosis mayor que 3,5 [8]. Solo la cumple empresas digitales, por la Metropolitana. Ese valor se reemplaza por el de la segunda región. Sin hacerlo los seis primeros puestos se mantienen, y la única categoría que cambia es la de Biobío, que queda apenas bajo el corte de 60.

Con el tratamiento más fuerte del RIS, La Araucanía y Maule pasarían a capacidad intermedia. Las categorías del medio dependen en parte de esta decisión.

## 9. ¿Por qué todos pesan igual?

Porque no hay un estudio que diga cuánto vale cada indicador para la IA en regiones, y decidirlo a mano sería más discutible. El RIS también promedia sin pesos [7]. Con los pesos de dimensión del ILIA o con pesos estadísticos, los cinco primeros lugares no cambian. Con un voto por cada tema del ILIA, Los Ríos y Arica se cambian de lugar y Magallanes pasa a capacidad intermedia.

## 10. ¿De dónde salen las categorías?

Son tres niveles relativos: capacidad alta, intermedia y baja. Describen la posición de una región frente a las otras de Chile.

- Los cortes de 60 y 35 puntos son una convención. Se tomaron del ILIA 2026, páginas 19 y 28 [1], para no elegirlos mirando el resultado.
- No se usan los nombres del ILIA (Pioneros, Adoptantes y Exploradores), porque sugieren etapas de adopción y este índice no mide adopción.
- Una región está en el límite cuando su categoría se mantiene en menos de dos tercios de las simulaciones. También es una convención propia. Hoy es el caso de Magallanes y La Araucanía.

## 11. ¿Cómo se calcula el rango de puestos?

El índice se recalcula 20.000 veces, cambiando a la vez los datos con incertidumbre y las decisiones de método. El rango cubre 90% de los resultados, igual que en las auditorías del JRC al Global Innovation Index [9]. Los pesos varían hasta 25%, como en la auditoría al European Skills Index [10].

En las regiones pequeñas, uno o dos casos más cambian mucho la tasa. Eso se simula con un modelo gamma-Poisson, usado en salud pública para tasas de zonas pequeñas [11]. Se aplica a becas, proyectos y publicaciones, que varían de un año a otro. No se aplica a las carreras, porque dependen de decisiones de las instituciones y la lista está completa. Ahí se prueba otra cosa: qué programas cuentan.

El gasto en I+D varía más donde pocas unidades lo concentran. No es porque el dato esté mal medido, sino porque basta que una de ellas cambie para mover el total de la región.

Los sorteos son los mismos para todas las reglas de IA. Así, al cambiar de regla se ve solo el efecto de la regla.

No es un intervalo de confianza. Resume cuánto cambia el puesto con los supuestos que se decidió probar.

## 12. ¿Qué años se usan?

El dato más reciente disponible para cada fuente. Los proyectos y publicaciones suman cinco años, para que una región pequeña no dependa de un solo caso. Las becas suman diez, porque son 229 en todo el período. Con solo los años recientes, los seis primeros lugares y todas las categorías se mantienen.

## 13. Lo que sigue siendo decisión propia

- Los años que cubre cada dato
- Ordenar los indicadores en base general y actividad en IA
- Usar doctores de todas las áreas
- Usar empresas de información y comunicaciones como aproximación a la producción de software
- Los dos subcampos de OpenAlex que cuentan como IA
- Medir el gasto en I+D por habitante y no sobre el PIB
- Los cortes de 60 y 35 puntos, y el de dos tercios para decir que una región está en el límite o a qué perfil pertenece
- Que los dos bloques pesen lo mismo
- Contar las carreras de datos junto con las de IA

## 14. ¿Cómo se arman las fichas por región?

Un puntaje solo no orienta una decisión. Por eso cada región tiene una ficha en `FICHAS.md`, generada desde los datos con las mismas reglas.

- El perfil cruza los dos bloques. Una región está arriba si queda entre las 8 primeras en al menos dos tercios de las simulaciones, y abajo si eso pasa en un tercio o menos. Entre medio queda sin perfil claro. Los nombres dicen "más" y "menos" porque el perfil es relativo: siempre habrá regiones en la mitad de abajo, y eso no significa que no tengan capacidades.
- Las fortalezas son indicadores entre los 8 primeros puestos y las brechas están bajo el 8.º. Se muestran hasta tres de cada una. Así un 2.º lugar nacional no aparece como debilidad.
- La firmeza depende de cuántos puestos abarca el rango: hasta 3 es alta, de 4 a 6 es media y más de 6 es baja. Es una convención propia.
- Cada perfil trae una pregunta y no una recomendación, porque el índice muestra diferencias y no explica sus causas.

## 15. ¿En qué se diferencia de lo que ya existe?

Hasta donde se pudo revisar, es el primer índice de capacidades en IA para las 16 regiones de Chile. Hay trabajos cercanos:

- ICORE, de la Universidad del Desarrollo: mide competitividad regional en Chile, con una dimensión de innovación, ciencia y tecnología [12].
- Índice Regional de Innovación, de Villarroel y Albis: adapta el índice europeo de innovación a 15 regiones de Chile, con datos de 2017 [13]. El orden se parece al de este índice (correlación de 0,64). Difiere sobre todo en Los Lagos y Atacama, que allá están en la mitad superior.
- Boletín de Regiones en CTCI, del Ministerio de Ciencia: reúne indicadores regionales sin combinarlos en un índice [14].
- Índices de IA dentro de otros países, como las provincias de China [15] y los estados de India [16].

Lo que agrega este trabajo es el foco en IA, los datos de proyectos, becas y publicaciones de IA por región, y un rango de puestos para cada región con código abierto.

## Referencias

1. CENIA y CEPAL (2026). [Índice Latinoamericano de Inteligencia Artificial 2026](https://repositorio.cepal.org/entities/publication/c02adc89-b42b-45ed-9eec-b11235063f29)
2. Entel Digital y CENIA (2025). [Adopción de IA en las empresas chilenas](https://www.enteldigital.cl/blog/estudio-sobre-adopcion-de-ia-en-chile)
3. CENIA y CEPAL (2025). [ILIA 2025: fichas de país y aspectos metodológicos](https://indicelatam.cl/wp-content/uploads/2026/03/ILIA-2025.-Fichas-de-pais-y-aspectos-metodologicos.pdf)
4. Consejo Nacional de CTCI (2025). [Sistematización y caracterización de estrategias regionales](https://docs.consejoctci.cl/wp-content/uploads/2025/04/Sistematizacion-y-Caracterizacion-de-Estrategias-Regionales.pdf)
5. Yamashita y otros (2021). [Measuring the AI content of government-funded R&D projects](https://doi.org/10.1787/7b43b038-en). OCDE
6. Samoili y otros (2020). [AI Watch. Defining Artificial Intelligence](https://publications.jrc.ec.europa.eu/repository/handle/JRC118163). Comisión Europea
7. Comisión Europea (2023). [Regional Innovation Scoreboard 2023, Methodology Report](https://research-and-innovation.ec.europa.eu/system/files/2023-07/ec_rtd_ris-2023-methodology-report.pdf)
8. JRC (2012). [Statistical Tests on the Global Innovation Index](https://www.wipo.int/edocs/pubdocs/en/wipo_pub_gii_2012-annex3.pdf)
9. JRC (2025). [Statistical audit of the 2025 Global Innovation Index](https://publications.jrc.ec.europa.eu/repository/handle/JRC144311)
10. JRC (2018). [Statistical audit of the European Skills Index](https://www.cedefop.europa.eu/files/jrc_ppt_audit_of_european_skills_index_2018.pdf)
11. Clayton y Kaldor (1987). Empirical Bayes estimates of age-standardized relative risks for use in disease mapping. Biometrics, 43(3)
12. Universidad del Desarrollo. [Índice de Competitividad Regional, nota metodológica](https://negocios.udd.cl/beta-ceen/files/2021/02/ICORE-Metodología_vf.pdf)
13. Villarroel y Albis (2024). [Medición de las capacidades de innovación territoriales en Chile](https://doi.org/10.29393/RAN-Prc-3MCJN20003). Revista Academia & Negocios, 10(1), 202-204
14. Ministerio de Ciencia (2023). [Boletín de Regiones en CTCI](https://api.observa.minciencia.gob.cl/api/datosabiertos/download/?uuid=34ea6d57-eaff-40bb-89e8-20d1b26277ff&filename=2023+BOLETIN+REGIONES+CTCI.pdf)
15. Li y Yin (2025). [Quantifying the AI Gap: A Comparative Index of Development in the United States and Chinese Regions](https://arxiv.org/abs/2510.21832)
16. Gilbert (2026). [Governing the Ungoverned: AI Governance Readiness Across Indian States](https://data.mendeley.com/datasets/wg8tmwtfdj/1)
