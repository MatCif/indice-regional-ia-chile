# Índice Regional de Capacidades en IA de Chile

Mide qué tan preparada está cada región de Chile para crear y usar inteligencia artificial, con datos abiertos y un cálculo que cualquiera puede repetir.

> **Estado: piloto.** Los resultados pueden cambiar. Revisa los pendientes antes de citarlo.

![Índice por región](resultados/indice_regional_ia.png)

## Resultado

| Grupo | Regiones |
|---|---|
| Adelantadas | Metropolitana, Valparaíso, Biobío |
| En camino | Antofagasta, Magallanes, Los Ríos, Arica y Parinacota |
| Recién partiendo | Tarapacá, Maule, Coquimbo, La Araucanía, Atacama, O'Higgins, Aysén, Los Lagos, Ñuble |

Conviene leer los grupos y no los puestos exactos. Al cambiar los pesos, Los Ríos se mueve entre el 4.º y el 8.º lugar, y Arica entre el 6.º y el 11.º.

## Qué mide

| Dimensión | Indicadores | Fuente |
|---|---|---|
| Conexión | Hogares con internet fija | Censo 2024 |
| Talento | Doctores entre ocupados, estudiantes presenciales de tecnología, carreras de IA y datos | Censo 2024, SIES |
| Investigación | Proyectos científicos con IA, becas de posgrado en IA | ANID |
| Innovación | Proyectos aplicados con IA, empresas digitales | ANID, SII 2024 |

El detalle del cálculo está en [METODOLOGIA.md](METODOLOGIA.md).

## Cómo repetirlo

```bash
pip install -r requirements.txt
python codigo/1_proyectos_ia.py   # descarga la base de ANID y detecta los proyectos con IA
python codigo/2_indice.py         # calcula indicadores, índice y estabilidad
python codigo/3_grafico.py        # dibuja la tabla
```

Para probar otros pesos, cambia `datos/pesos.csv` y vuelve a correr los pasos 2 y 3.

## Qué hay en cada carpeta

- `datos/insumos_regionales.csv`: una fila por región con los datos de base
- `datos/proyectos_ia_2021_2025.csv`: los 491 proyectos detectados, sin nombres de personas
- `datos/pesos.csv`: peso de cada indicador
- `datos/diccionario.csv`: qué significa cada columna y de dónde sale
- `resultados/`: índice, indicadores, versión alternativa y gráfico

## Pendientes

- [ ] Revisar a mano una muestra de los proyectos con IA (columna `revision_manual`)
- [ ] Completar las carreras de IA de Magallanes
- [ ] Sumar publicaciones de IA por región (OpenAlex)
- [ ] Publicar el código que genera las becas y las carreras de IA, que hoy entran ya procesadas
- [ ] Decidir el peso de la conexión de los hogares
- [ ] Agregar la dimensión de gobernanza

## Autoría y licencia

Matías Cifuentes Cifuentes. Es un trabajo personal y no representa la posición de ninguna institución.

El código usa licencia MIT. Los datos y resultados elaborados aquí usan CC BY 4.0. Las fuentes originales mantienen sus propias condiciones.
