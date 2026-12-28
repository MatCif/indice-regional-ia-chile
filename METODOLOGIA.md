# Metodología

## Punto de partida

El índice toma la idea del Índice Latinoamericano de Inteligencia Artificial (ILIA), de CENIA y CEPAL, que compara países, y la adapta a las regiones de Chile. No es parte de ILIA ni usa sus puntajes.

## Indicadores

| Indicador | Cálculo | Período |
|---|---|---|
| Hogares con internet fija | Porcentaje de hogares | 2024 |
| Doctores entre ocupados | Ocupados con doctorado por cada mil ocupados | 2024 |
| Estudian tecnología presencial | Matrícula presencial del área Tecnología por cada mil habitantes | 2025 |
| Carreras de IA y datos | Programas distintos de IA o ciencia de datos por cada 100 mil habitantes | Oferta vigente |
| Ciencia con IA | Proyectos científicos de ANID con IA por cada 100 mil habitantes | 2021 a 2025 |
| Becas en IA | Becas ANID de posgrado con mención de IA por cada 100 mil habitantes | 2016 a 2025 |
| Proyectos aplicados con IA | Proyectos de Startup Ciencia, FONDEF, FONIS y Corfo con IA por cada 100 mil habitantes | 2021 a 2025 |
| Empresas digitales | Empresas de información y comunicaciones por cada mil empresas | 2024 |

## Cómo se detecta un proyecto con IA

Se buscan 22 términos en español e inglés en el título y las palabras clave de cada proyecto, por ejemplo "inteligencia artificial", "machine learning" o "modelos de lenguaje". La lista completa está en `codigo/1_proyectos_ia.py`. Si la columna `revision_manual` dice "no", el proyecto deja de contarse.

## Del dato al índice

1. Cada indicador se lleva a una escala de 0 a 100, donde 0 es la región con el valor más bajo y 100 la más alta.
2. Los indicadores se promedian dentro de su dimensión.
3. Las cuatro dimensiones se promedian con el mismo peso.
4. Si falta un dato, la dimensión se calcula con los indicadores disponibles. Hoy solo ocurre con las carreras de IA de Magallanes.

Un puntaje de 0 no significa que la región no tenga capacidades, solo que es la más baja de las 16.

## Estabilidad y grupos

El cálculo se repite 8.000 veces con otros pesos, otras formas de escalar y, en un tercio de los casos, sin uno de los indicadores. Con eso se definen los grupos:

- Adelantadas: quedan entre los tres primeros lugares en al menos 90% de las pruebas
- En camino: quedan entre los ocho primeros en al menos 70% de las pruebas
- Recién partiendo: el resto

Arica está en el límite, porque queda entre las ocho primeras en 73% de las pruebas.

## Una decisión que cambia puestos

La conexión de los hogares pesa 25%, porque es el único indicador de su dimensión. En `resultados/version_alternativa.csv` está la opción de incluirla en "condiciones habilitantes", como hace ILIA, donde baja a 12,5%. Las siete primeras regiones son las mismas, pero Los Ríos pasa del 6.º al 5.º lugar y Magallanes del 5.º al 6.º.

El autor trabaja en Los Ríos. Por eso las dos versiones se publican juntas y la principal es la menos favorable para esa región.

## Límites

- No mide gobernanza, capacidad de cómputo ni uso de IA en las empresas.
- Puede haber proyectos que usan IA y no lo dicen en el título ni en las palabras clave.
- La región de un proyecto es la de la institución que lo ejecuta, no la del lugar donde se usa.
- La región de una empresa es la que registra el SII, lo que favorece a la Metropolitana, donde están muchas casas matrices.
- La oferta de carreras puede incluir programas en línea.
- En regiones con poca población, un solo proyecto cambia mucho el resultado. Aysén tiene uno.
- Las becas y carreras de IA se clasificaron por su nombre o descripción y entran ya procesadas.

## Fuentes

- INE, Censo de Población y Vivienda 2024
- SIES, Subsecretaría de Educación Superior, matrícula 2025 y oferta académica
- ANID, [Histórico de Proyectos Adjudicados](https://github.com/ANID-GITHUB/Historico-de-Proyectos-Adjudicados), licencia CC0
- ANID, base histórica de becas
- SII, estadísticas de empresas por región y rubro, 2024
- CENIA y CEPAL, [Índice Latinoamericano de Inteligencia Artificial](https://indicelatam.cl)
