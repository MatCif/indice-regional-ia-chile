# Fuentes

De dónde sale cada dato, cómo se calculó y qué hay que tener en cuenta al usarlo. El significado de cada columna está en `datos/diccionario.csv`.

## Resumen

| Indicador | Fuente | Período | Cálculo | ¿Se puede repetir con el código? |
|---|---|---|---|---|
| Hogares con internet fija | INE, Censo 2024 | 2024 | Hogares con internet fija sobre hogares con respuesta válida | Sí, con la base pública |
| Doctores entre ocupados | INE, Censo 2024 | 2024 | Ocupados con doctorado por cada mil ocupados | Sí, con la base pública |
| Estudian tecnología presencial | SIES, matrícula | 2025 | Matrícula presencial del área Tecnología por cada mil habitantes | Sí, con el archivo oficial |
| Carreras de IA y datos | SIES, oferta académica | 2026 | Programas distintos con IA o ciencia de datos en el nombre, por cada 100 mil habitantes | Sí, desde la lista de programas |
| Becas en IA | ANID | 2016 a 2025 | Becas de magíster y doctorado en IA que se estudian en la región, por cada 100 mil habitantes | Sí, completo |
| Ciencia con IA | ANID | 2021 a 2025 | Proyectos científicos con IA por cada 100 mil habitantes | Sí, completo |
| Proyectos aplicados con IA | ANID, base que incluye Corfo | 2021 a 2025 | Proyectos aplicados con IA por cada 100 mil habitantes | Sí, completo |
| Publicaciones de IA | OpenAlex | 2020 a 2024 | Publicaciones con tema principal de IA por cada 100 mil habitantes | Sí, con una copia de OpenAlex |
| Gasto en I+D | Ministerio de Ciencia e INE | 2023 | Miles de pesos por habitante | Sí, con la base pública |
| Empresas digitales | SII | 2024 | Empresas de información y comunicaciones por cada mil empresas | Sí, con el archivo oficial |

La población es la censada en 2024. Todos los indicadores tienen dato para las 16 regiones.

## Detalle

### Censo de Población y Vivienda 2024 (INE)

- Qué se usa: población, ocupados, ocupados con doctorado, y hogares con internet fija y con computador. En la base de hogares son las variables `p15d_serv_internet_fija` y `p15b_serv_compu`. En la de personas, los ocupados tienen `sit_fuerza_trabajo` igual a 1 y el doctorado es `cine11` igual a 11.
- Dónde está: [censo2024.cl](https://www.censo2024.cl). El INE publicó la [base de datos](https://www.ine.gob.cl/sala-de-prensa/prensa/general/noticia/2025/12/04/ine-publica-base-de-datos-del-censo-de-poblaci%C3%B3n-y-vivienda-2024) en diciembre de 2025.
- Comprobación: `codigo/extraer_censo.py` repite los cinco datos desde las bases del INE y coinciden en las 16 regiones. La suma da 18.480.432 personas, igual que la cifra oficial.
- Cuidado: internet fija es menos frecuente que el acceso total, porque muchos hogares solo usan internet móvil. El doctorado se cuenta en la región donde vive la persona.

### Matrícula y oferta académica (SIES, Subsecretaría de Educación Superior)

- Qué se usa: matrícula 2025 del área del conocimiento Tecnología en modalidad presencial, y los programas de la oferta 2026.
- Dónde está: [mifuturo.cl](https://www.mifuturo.cl), sección de bases de datos.
- Tratamiento: la matrícula se asigna a la región de la sede. En la oferta, el mismo programa de una institución cuenta una vez por región. La lista está en `datos/programas_ia_datos_2026.csv`.
- Comprobación: `codigo/extraer_matricula.py` repite la matrícula desde el archivo del SIES publicado en julio de 2025 y coincide en las 16 regiones.
- Cuidado: cuenta programas y no estudiantes. No revisa las mallas y puede incluir programas en línea.

### Proyectos adjudicados (ANID)

- Qué se usa: título, palabras clave, programa, año y región de ejecución de los proyectos de 2021 a 2025.
- Dónde está: [Histórico de Proyectos Adjudicados](https://github.com/ANID-GITHUB/Historico-de-Proyectos-Adjudicados), licencia CC0. El paso 1 descarga la versión exacta que usa esta edición, aunque ANID actualice la base después.
- Tratamiento: se aplica la regla de IA y cada código de proyecto cuenta una vez. Son aplicados los de Startup Ciencia, FONDEF, FONIS y Corfo, y científicos los demás.
- Cuidado: la base no trae resúmenes. La región es donde ANID registra la ejecución.

### Becas (ANID)

- Qué se usa: becas de magíster y doctorado de 2016 a 2025, con programa, palabras clave, destino y universidad.
- Dónde está: [base histórica de becas](https://github.com/ANID-GITHUB/Becas), licencia CC0. El paso 2 descarga la versión exacta que usa esta edición.
- Tratamiento: se aplica la misma regla de IA. Cuentan las que se estudian en Chile, en la región de la casa central de la universidad (`datos/universidades.csv`). Un programa conjunto cuenta en la región de cada universidad. Por eso las 229 becas suman 230 por región: una es del Doctorado en Comunicación que dictan la Universidad de La Frontera y la Universidad Austral. Solo se publica el total por región.
- Cuidado: una universidad puede dictar el programa en otra sede, y la persona puede trabajar después en otra región.

### Publicaciones (OpenAlex)

- Qué se usa: artículos, revisiones y ponencias de 2020 a 2024 con autores en Chile, según una copia de noviembre de 2026.
- Dónde está: [openalex.org](https://openalex.org), licencia CC0. La extracción está en `codigo/extraer_publicaciones_openalex.py`.
- Tratamiento: cuentan las que tienen su tema principal en los subcampos "Artificial Intelligence" o "Computer Vision and Pattern Recognition". Una publicación con autores de dos regiones cuenta en ambas.
- Cuidado: la clasificación es automática. Un trabajo que usa IA en salud o bosques puede quedar en esas áreas y no contarse.

### Encuesta sobre Gasto y Personal en I+D (Ministerio de Ciencia e INE)

- Qué se usa: gasto total que cada unidad ejecutó en 2023 y el porcentaje que hizo en cada región. Incluye Estado, universidades, empresas e instituciones sin fines de lucro.
- Dónde está: [INE](https://www.ine.gob.cl/estadisticas-por-tema/ciencia-y-tecnologia/encuesta-sobre-gasto-y-personal-en-investigacion-y-desarrollo) y plataforma Observa del Ministerio de Ciencia. La extracción está en `codigo/extraer_gasto_id.py`.
- Tratamiento: gasto por porcentaje regional por factor de expansión.
- Comprobación: con el mismo método, el personal suma 21.199 jornadas completas, igual que la cifra oficial. El 98,9% del gasto tiene región.
- Cuidado: los resultados de 2023 son preliminares. Mide toda la I+D y no solo la de IA. En Arica, tres unidades concentran el 76% del gasto. En Aysén, el 72%. El rango de puestos toma en cuenta esa concentración.

### Estadísticas de empresas (SII)

- Qué se usa: número de empresas por región y rubro, año comercial 2024. Empresas digitales son las del rubro J, Información y comunicaciones.
- Dónde está: [Estadísticas de Empresa](https://www.sii.cl/sobre_el_sii/estadisticas_de_empresas.html), archivo por región y rubro.
- Comprobación: `codigo/extraer_empresas_sii.py` confirma que los datos coinciden con el archivo oficial.
- Cuidado: el rubro incluye radio, televisión, editoriales y telecomunicaciones. La región es la del domicilio o casa matriz, lo que favorece a la Metropolitana.

### Estrategias y comités regionales (sin puntaje)

- Qué se usa: si la región tiene una estrategia de innovación o de CTCI vigente, y si su comité está conformado.
- Dónde está: informe del [Consejo Nacional de CTCI](https://docs.consejoctci.cl/wp-content/uploads/2025/04/Sistematizacion-y-Caracterizacion-de-Estrategias-Regionales.pdf), con corte a diciembre de 2024. Se actualizó con documentos de la [Región Metropolitana](https://www.gobiernosantiago.cl/wp-content/uploads/2026/12/CIENCIA-SANTIAGO-2035.pdf), [Maule](https://www.goremaule.cl/goremauleVII/estrategia-regional-de-ciencia-tecnologia-conocimiento-e-innovacion-ctci/) y [Los Ríos](https://corporacionlosrios.cl/noticias/se-entrego-el-libro-de-la-estrategia-regional-ctci-2025-2037-que-proyecta-el-desarrollo-de-los-rios/).
- Cuidado: los comités no se actualizaron después de 2024. Atacama y Valparaíso quedan sin confirmar. La lectura de los documentos se hizo con apoyo de un asistente de IA.

## Datos que no entran al índice y sirven para contrastarlo

| Dato | Fuente | Período |
|---|---|---|
| Publicaciones de cualquier tema (artículos, revisiones y ponencias) | OpenAlex | 2020 a 2024 |
| Jornadas académicas completas | SIES, personal académico | 2024 |
| Órdenes de compra clasificadas como IA | Mercado Público, clasificación automática del autor, sin Magallanes | 2016 a 2025 |
| Índice Regional de Innovación | Villarroel y Albis (2024), 15 regiones | 2017 |

## Cómputo para IA (informativo)

- Fuente principal: Unholster, "La política de IA chilena avanza sin inversión estatal en GPU", DecideChile, agosto de 2026. https://www.decidechile.cl/estado/gpu
- Contraste: especificaciones del Patagón (Universidad Austral), sitio de Pewma (Universidad del Bío-Bío) y prensa sobre el centro de la Universidad de Tarapacá.
- Cuidado: el análisis de Unholster lista el centro de Arica junto a los que ya existen, pero a diciembre de 2026 todavía no abre. La lista no incluye a varias universidades privadas.
