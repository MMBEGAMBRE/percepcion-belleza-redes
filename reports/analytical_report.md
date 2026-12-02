<div class="portada">

# Percepción de la belleza e influencia de las redes sociales

## Informe analítico del proyecto de ciencia de datos

*1. Portada*

**Aprendiz:** Maileth Begambre

**Programa:** Tecnólogo en Análisis y Desarrollo de Software (ADSO)

**Ficha:** 3223873

**Evidencia:** GA1-220501094-01-AA1-EV09

**Institución:** Servicio Nacional de Aprendizaje (SENA)

**Fecha:** 2 de diciembre de 2026

**Repositorio:** https://github.com/MMBEGAMBRE/percepcion-belleza-redes

</div>

<div class="salto"></div>

## 2. Resumen ejecutivo

**Pregunta.** ¿Qué relación existe entre la exposición a contenido de belleza en redes sociales, la comparación de la apariencia y los cambios en la percepción de la belleza de los jóvenes de 18 a 25 años?

**Respuesta.** La **comparación** de la apariencia pesa mucho más que el **tiempo** de uso:
- **Encuesta (392 universitarios):** el tiempo diario en Instagram casi no se relaciona con la presión de los medios ni con la imagen corporal (ρ entre 0,07 y 0,11). La comparación sí, de forma moderada (ρ entre 0,56 y 0,62; p < 0,001).
- **Experimento (307 mujeres):** 7 minutos en Instagram bajaron la satisfacción con la apariencia frente a un juego de control (−0,30 puntos en una escala de 1 a 9; p = 0,0009). El efecto es pequeño y mayor en quienes más se compararon (−0,42).
- **Colombia:** el 89,1 % de los jóvenes usa redes sociales, así que casi todos están expuestos.

**Hallazgos principales:**
- la comparación, y no el tiempo, se asocia con la presión y la imagen corporal;
- Instagram tiene un efecto causal pequeño sobre la satisfacción con la apariencia;
- las diferencias por exposición se confunden con el género (el grupo de mayor uso es 78,6 % mujeres).

**Recomendaciones.** Centrar la prevención en la comparación social y no solo en limitar el tiempo de pantalla. Identificar a quienes se comparan mucho con un tamizaje breve. Diseñar las intervenciones con enfoque de género.

**Limitación central.** Ningún dataset mide preferencias de moda o maquillaje, así que esa parte de la pregunta no se puede responder.

## 3. Contexto y pregunta analítica

**Problema.** Las redes sociales exponen a los jóvenes a imágenes de belleza idealizadas y, con frecuencia, editadas. Interesa saber si esa exposición cambia la forma en que los jóvenes perciben la belleza y su propia apariencia, y qué papel tiene la comparación con otras personas.

**Propósito.** Ofrecer evidencia a quienes trabajan con jóvenes (bienestar universitario o del SENA, docentes y orientadores) para orientar acciones de prevención.

**Pregunta analítica (EV02).** ¿Qué relación existe entre la frecuencia de exposición a contenido de belleza en redes sociales, la comparación de la apariencia con otras personas y los cambios que reportan los jóvenes de 18 a 25 años en su percepción de la belleza y sus preferencias de moda o maquillaje?

**Subpreguntas:**

| # | Subpregunta | Dataset |
|---|---|---|
| SP1 | ¿Cuánto usan Instagram los jóvenes y qué tan común es que se comparen? | Pritchard |
| SP2 | ¿Cómo varían la comparación, la presión de los medios y el ideal delgado según el nivel de exposición? | Pritchard |
| SP3 | ¿Qué pesa más en la presión y la imagen corporal: el tiempo de uso o la comparación? | Pritchard |
| SP4 | ¿Cambia la satisfacción con la apariencia después de 7 minutos en Instagram, en Facebook o en el juego de control? | Engeln |
| SP5 | ¿Qué tan extendido está el uso de redes entre los jóvenes colombianos? | DANE |

**Tipo de análisis.** Descriptivo y exploratorio. En el experimento de Engeln la asignación fue aleatoria, así que ahí sí se puede hablar de un efecto causal de corto plazo.

## 4. Datos

### 4.1 Fuentes y confiabilidad

| Fuente | Contenido | Población analizada | Confiabilidad |
|---|---|---|---|
| Pritchard (2021), Mendeley Data | Encuesta sobre uso de redes, comparación de la apariencia, interiorización y autoobjetivación | 392 universitarios de EE. UU. de 18 a 25 años | Repositorio académico con DOI y licencia CC BY 4.0 |
| Engeln et al. (2020), Mendeley Data | Experimento: 7 min en Instagram, Facebook o un juego; satisfacción con la apariencia antes y después | 307 mujeres universitarias de EE. UU. de 18 a 22 años | Datos de un artículo revisado por pares (*Body Image*); CC BY 4.0 |
| DANE (2025), ENTIC Hogares 2024 | Uso de TIC e internet en los hogares colombianos | 17.048 jóvenes de 18 a 25 años (unos 6,4 millones con la ponderación) | Fuente oficial; indicadores ponderados con el factor de expansión |

La encuesta propia del proyecto está diseñada (`data/diccionario_datos.md`), pero **no se ha aplicado**. No se usaron datos inventados.

### 4.2 Diccionario de datos

El diccionario completo está en [`reports/data_dictionary.md`](data_dictionary.md): 37 variables con descripción, tipo en Pandas, tipo estadístico y unidad. Estas son las variables principales:

| Variable | Descripción | Tipo en Pandas | Tipo estadístico | Unidad o escala |
|---|---|---|---|---|
| `instagram_time` | Tiempo diario en Instagram | `category` | Ordinal | Intervalos: 0-15 min … 10 h o más |
| `exposure_group` | Exposición agrupada | `category` | Ordinal | Baja (≤ 30 min), media (1-3 h), alta (≥ 3 h) |
| `appearance_comparison` | Comparación de la apariencia (promedio de 11 ítems) | `float64` | Continua | 0 (nunca) – 4 (siempre) |
| `media_pressure` | Presión de los medios por la apariencia | `float64` | Continua | 1 – 5 |
| `thin_ideal` | Interiorización del ideal delgado | `float64` | Continua | 1 – 5 |
| `body_surveillance`, `body_shame` | Vigilancia y vergüenza corporal | `float64` | Continua | 1 – 5 |
| `edits_photos` | Edita sus fotos antes de publicarlas | `category` | Nominal | Sí / No |
| `gender` | Género | `category` | Nominal | 4 categorías |
| `condition_group` | Condición del experimento | `category` | Nominal | Instagram, Facebook, control |
| `biss_pre`, `biss_post` | Satisfacción con la apariencia (BISS) antes y después | `float64` | Continua | 1 – 9 |
| `biss_change` | Cambio en la satisfacción (después − antes) | `float64` | Continua | Puntos BISS |
| `comparison_during_task` | Comparación durante la tarea | `float64` | Continua | 1 – 7 |

**Nombres de los instrumentos.** La ficha de Pritchard en Mendeley nombra los constructos (comparación de la apariencia, interiorización y autoobjetivación), pero no los instrumentos. Los nombres PACS-R, SATAQ-4 y OBCS se deducen de los nombres de las columnas y de sus rangos. En la EV07 se comprobó que el puntaje de comparación reproduce el promedio de sus 11 ítems.

### 4.3 Preparación y limpieza (EV05 a EV07)

- **Diagnóstico (EV05/EV06):** se detectaron cuatro problemas:
  - textos vacíos que no se contaban como nulos;
  - un identificador repetido;
  - códigos de la escala de comparación (0-4) que no coincidían con sus etiquetas (1-5);
  - un puntaje de satisfacción (BISS) con una fórmula no documentada.
- **Limpieza (EV07):**
  - los textos vacíos pasaron a ser nulos;
  - se creó un identificador propio;
  - se corrigieron las etiquetas de la escala de comparación;
  - se recalculó el BISS invirtiendo correctamente los ítems (`10 − x`);
  - los códigos se convirtieron a `Int8` y se normalizaron los nombres de las columnas.

  **No se imputó ningún valor faltante:** cada análisis informa su número de casos.
- **Estructuración (EV07):**
  - se filtró la población de 18 a 25 años;
  - se crearon los grupos de exposición y de comparación con `pd.cut()`;
  - se calcularon los indicadores ponderados del DANE.

  Los tres datasets no se unen entre sí, porque son muestras distintas sin una clave común.
- **Validación (EV09):** el cuaderno `notebooks/analytical_report.ipynb` comprueba con `assert` que los tipos y los rangos coinciden con el diccionario antes de analizar.

## 5. Metodología

**Herramientas:** Python 3.14, pandas 3.1.1, Matplotlib 3.11.2, seaborn 0.13.2 y SciPy 1.18.1, en Jupyter (VS Code).

**Técnicas:**
- **Análisis univariado:** media, mediana, desviación estándar, rango, cuartiles y rango intercuartílico (`describe()`, `quantile()`), y frecuencias absolutas y relativas (`value_counts()`).
- **Análisis bivariado:** `groupby()` + `agg()`, `crosstab()` y `pivot_table()`.
- **Correlación de Spearman:** para la relación entre variables ordinales o escalas promediadas.
- **Pruebas de hipótesis no paramétricas (α = 0,05):**
  - Kruskal-Wallis para 3 grupos;
  - Mann-Whitney U para 2 grupos, con la prueba t de Welch como contraste;
  - Wilcoxon para comparar antes y después.
- **Valores atípicos:** regla de 1,5 veces el rango intercuartílico, comparando los resultados con y sin ellos.
- **Visualización:** el tipo de gráfica se eligió según el tipo de variable (tabla de la EV08). Las 10 figuras se guardaron en `reports/figures/`.

**Uso de inteligencia artificial.** Se usó Claude (Anthropic, modelo Claude Opus 5.5), desde la extensión de Claude Code para VS Code, en los 11 apartados del proyecto:
- planteamiento y diccionario de datos;
- código de carga, análisis y gráficas;
- redacción de hallazgos y del informe;
- verificación de referencias.

Se aplicaron técnicas de ingeniería de prompts: rol, contexto estructurado, delimitadores, formato de salida, restricciones, few-shot, paso a paso, encadenamiento de prompts y autoverificación. Cada prompt, su evidencia y su verificación están en la bitácora [`prompts.md`](../prompts.md).

Todo lo generado se verificó:
- el código se ejecutó completo;
- las cifras del texto se contrastaron con las salidas del cuaderno;
- se comprobó que las funciones existen en la documentación oficial;
- cada referencia se buscó en internet.

La IA no recibió datos personales: los datasets son públicos y anonimizados.

## 6. Resultados

### 6.1 Análisis univariado

**Uso de Instagram y comparación (SP1).**
- **Uso de Instagram:** el 95,2 % lo usa, y casi la mitad entre 1 y 2 horas diarias (47,7 %). La exposición alta (≥ 3 h) solo incluye al 11,3 % (42 personas) (Figura 1).
- **Comparación de la apariencia:** media 1,80 y mediana 1,82 sobre 4. Se reparte en toda la escala: el 8,6 % nunca se compara y el 8,9 % siempre lo hace (Figura 2).
- **Comparación alta:** el 46,7 % tiene un nivel alto (PACS-R ≥ 2).
- **Edición de fotos:** el 67,9 % edita sus fotos antes de publicarlas.

![Figura 1](figures/instagram_time_distribution.png)

*Figura 1. Tiempo diario en Instagram (n = 373). La mayoría lo usa entre 15 minutos y 2 horas; pocos superan las 4 horas.*

![Figura 2](figures/appearance_comparison_histogram.png)

*Figura 2. Distribución de la comparación de la apariencia (n = 383). La comparación varía mucho entre personas: hay jóvenes que nunca se comparan y otros que siempre lo hacen.*

**Presión e imagen corporal.**
- **Medianas:** la presión de los medios y el ideal delgado tienen mediana 3,25 sobre 5, y la vigilancia corporal, 3,38. La vergüenza corporal es la más baja (2,62).
- **Dispersión:** la presión de los medios es la escala más dispersa (rango intercuartílico de 2,00 a 4,25).
- **Atípicos:** solo hay 2, de vigilancia corporal muy baja. Son respuestas válidas y se conservan (Figura 3).

![Figura 3](figures/body_image_scales_boxplot.png)

*Figura 3. Presión, interiorización e imagen corporal. La mitad de los jóvenes está por encima del punto medio de la escala en presión, ideal delgado y vigilancia corporal.*

**Satisfacción con la apariencia (Engeln).** En el total del experimento, el cambio medio es casi nulo: −0,03, con mediana 0. El 43,8 % baja su satisfacción, el 17,1 % no cambia y el 39,1 % la sube (Figura 4). Ese promedio mezcla las tres condiciones, así que hay que separarlas (SP4).

![Figura 4](figures/biss_change_histogram.png)

*Figura 4. Cambio en la satisfacción con la apariencia (n = 299). En el total, el cambio se concentra alrededor de 0.*

### 6.2 Análisis bivariado y por segmentos

**SP2: exposición.**
- **Indicadores:** el grupo de exposición alta tiene porcentajes más altos en los cuatro indicadores (Figura 5):
  - presión alta de los medios: 51,2 % frente a 32,5 % en exposición baja;
  - ideal delgado interiorizado: 52,6 % frente a 26,1 %;
  - edición de fotos: 84,6 % frente a 64,2 %.
- **Significancia:** las diferencias **no son significativas** (Kruskal-Wallis: p = 0,31 en comparación y p = 0,33 en presión; p = 0,065 en ideal delgado). Solo la vigilancia corporal lo es (p = 0,036).
- **Género:** el grupo alto es 78,6 % mujeres, frente a 49,6 % en el bajo. Dentro de cada género, la mediana de la presión de los medios no aumenta con la exposición: es 4,00 en las mujeres en los tres grupos, y en los hombres 2,5, 2,5 y 2,12.

![Figura 5](figures/indicators_by_exposure.png)

*Figura 5. Indicadores según la exposición a Instagram. El grupo alto (n = 42) destaca, pero las diferencias no son significativas y se confunden con el género.*

**SP3: tiempo frente a comparación.**
- **Tiempo de uso:** casi no se relaciona con las escalas de resultado (ρ entre 0,07 y 0,11). Solo la relación con la presión de los medios es significativa (p = 0,031), y es muy débil.
- **Comparación:** se relaciona de forma moderada con todas (p < 0,001):
  - presión de los medios: ρ = 0,59;
  - ideal delgado: ρ = 0,56;
  - vigilancia corporal: ρ = 0,61;
  - vergüenza corporal: ρ = 0,62.
- **Tiempo y comparación:** son casi independientes (ρ = 0,07) (Figura 6).
- **Pendiente:** por cada punto de comparación, la presión de los medios sube en promedio 0,65 puntos (Figura 7).

![Figura 6](figures/correlation_heatmap.png)

*Figura 6. Correlaciones de Spearman. La fila del tiempo en Instagram es casi gris (sin relación); la de la comparación es azul (relación moderada).*

![Figura 7](figures/comparison_vs_media_pressure.png)

*Figura 7. Comparación de la apariencia frente a presión de los medios (n = 383). A más comparación, más presión, con una dispersión amplia.*

**SP4: experimento de Engeln.** Los resultados se ven en las Figuras 8 y 9.

| Condición | n | Cambio medio | % que baja su satisfacción | Wilcoxon p |
|---|---|---|---|---|
| Instagram | 99 | −0,18 | 53,5 % | 0,020 |
| Facebook | 96 | −0,03 | 49,0 % | 0,43 |
| Control (juego) | 104 | +0,12 | 29,8 % | 0,049 |

- **Instagram frente al control:** −0,30 puntos (Mann-Whitney p = 0,0009; Welch p = 0,0004).
- **Facebook frente al control:** −0,15 (Mann-Whitney p = 0,023).
- **Instagram frente a Facebook:** el resultado **no es concluyente** (Mann-Whitney p = 0,12).
- **Comparación durante la tarea:** en Instagram fue mayor que en Facebook (3,55 frente a 2,75 sobre 7). Dentro de Instagram, quienes más se compararon perdieron más satisfacción: −0,42 en el nivel alto (n = 26) frente a −0,00 en el bajo (n = 35).
- **Atípicos:** hay 13 cambios extremos. Sin ellos, la media de Instagram pasa de −0,18 a −0,08, pero la mediana (−0,17) y la prueba de Mann-Whitney no dependen de ellos. La dirección del efecto se mantiene.

![Figura 8](figures/biss_change_by_condition.png)

*Figura 8. Cambio en la satisfacción por condición. Instagram es la única condición con la mediana por debajo de 0.*

![Figura 9](figures/biss_before_after_by_condition.png)

*Figura 9. Satisfacción media antes y después (n = 299). Instagram baja, Facebook se mantiene y el control sube.*

**SP5: Colombia.**
- **Uso de redes:** el 89,1 % de los jóvenes de 18 a 25 años usa redes sociales. Casi no hay diferencia por sexo (mujeres 89,4 %, hombres 88,8 %), pero sí por zona: cabeceras 91,7 % y rural disperso 79,0 % (Figura 10).
- **Usos:** de los usuarios, el 84,5 % usa las redes para entretenimiento o para seguir influenciadores.

![Figura 10](figures/colombia_social_media_use.png)

*Figura 10. Jóvenes colombianos que usan redes sociales (DANE, ENTIC 2024, ponderado). La exposición es casi universal.*

## 7. Respuesta a la pregunta analítica y hallazgos clave

**Respuesta.** En los datos analizados, **la comparación de la apariencia se relaciona con la percepción de la belleza mucho más que la frecuencia de exposición**:
- **Tiempo de uso:** casi no se asocia con la presión de los medios, el ideal delgado ni la imagen corporal (ρ entre 0,07 y 0,11). Las diferencias entre grupos de exposición no son significativas y se confunden con el género.
- **Comparación:** se asocia de forma moderada con todas esas dimensiones (ρ entre 0,56 y 0,62).
- **Experimento:** confirma el mecanismo. Una exposición breve a Instagram reduce la satisfacción con la apariencia frente a una actividad neutra (−0,30 puntos; p = 0,0009), sobre todo en quienes se comparan más (−0,42). El efecto es pequeño.
- **Colombia:** como el 89,1 % de los jóvenes usa redes, lo que importa no es si se usan, sino cómo se usan y cuánto se compara cada persona.

La parte de la pregunta sobre **preferencias de moda o maquillaje no se puede responder** con estos datos.

| # | Hallazgo | Evidencia | Implicación |
|---|---|---|---|
| H1 | La comparación, no el tiempo, se asocia con la presión y la imagen corporal | ρ de 0,56 a 0,62 frente a 0,07 a 0,11 (Figuras 6 y 7) | Limitar el tiempo de pantalla no basta para identificar a quién está en riesgo |
| H2 | Una exposición breve a Instagram baja la satisfacción con la apariencia | −0,30 frente al control, p = 0,0009; 53,5 % baja su satisfacción frente a 29,8 % (Figuras 8 y 9) | El efecto es causal, pero pequeño y de corto plazo |
| H3 | El efecto es mayor en quienes se comparan mucho | −0,42 con comparación alta frente a −0,00 con comparación baja | La comparación es el mejor punto de intervención |
| H4 | Las diferencias por exposición se confunden con el género | Grupo alto: 78,6 % mujeres; presión de 4,00 en mujeres frente a 2,5 en hombres en todos los niveles (Figura 5) | Los análisis y las intervenciones deben separarse por género |
| H5 | La exposición a redes y la edición de fotos son la norma | 89,1 % usa redes; 84,5 % sigue entretenimiento o influenciadores; 67,9 % edita sus fotos (Figura 10) | El público expuesto es casi toda la juventud, no un grupo pequeño |

## 8. Recomendaciones

| # | Recomendación | Se deriva de | Acción concreta |
|---|---|---|---|
| R1 | Centrar la prevención en la **comparación social**, no solo en el tiempo de pantalla | H1, H3 | Talleres de alfabetización mediática para reconocer la comparación "hacia arriba" y cuestionar el contenido idealizado |
| R2 | Identificar a quienes se comparan mucho | H1, H3 | Incluir 3 a 5 preguntas de comparación de la apariencia en las encuestas de bienestar y ofrecer orientación a quienes puntúen alto |
| R3 | Promover el **uso consciente del feed** | H2, H3 | Campañas para dejar de seguir las cuentas que provocan comparación y hacer pausas al navegar contenido de apariencia |
| R4 | Aplicar un **enfoque de género** | H4 | Priorizar a las mujeres jóvenes en los programas de imagen corporal y reportar los indicadores por género |
| R5 | Educar sobre la **edición de fotos** y los filtros | H5 | Contenido que muestre el antes y el después de las fotos editadas, y uso de la etiqueta "foto editada" en las campañas institucionales |

## 9. Limitaciones y próximos pasos

**Limitaciones:**
- **Variables faltantes:** no se miden preferencias de moda o maquillaje, ni el tipo de contenido que se ve. El tiempo de uso es un indicador indirecto de la exposición a contenido de belleza.
- **Cobertura:**
  - Pritchard y Engeln son universitarios de EE. UU., no jóvenes colombianos;
  - Engeln solo incluye mujeres de 18 a 22 años;
  - el DANE no mide la percepción de la belleza.
- **Diseño:**
  - Pritchard es transversal, así que muestra correlaciones y no causas;
  - Engeln mide un efecto de 7 minutos, no de meses de uso.
- **Tamaño y fuerza de los resultados:**
  - el grupo de exposición alta tiene solo 42 personas;
  - Instagram frente a Facebook (p = 0,12) y el ideal delgado por exposición (p = 0,065) no son concluyentes;
  - la media del cambio en Instagram es sensible a 6 valores atípicos.
- **Calidad de los datos:**
  - las escalas son autorreportadas;
  - los nombres de los instrumentos no están confirmados por la fuente;
  - la variable `physical_attractiveness` no está documentada y no se usó.

**Próximos pasos:**
1. Aplicar la encuesta propia a jóvenes colombianos de 18 a 25 años, con preguntas sobre preferencias de moda o maquillaje, tipo de contenido y comparación.
2. Estimar un modelo de regresión que controle el género.
3. Confirmar los instrumentos de Pritchard con el artículo original.
4. Repetir este análisis con los datos propios y compararlos con los de Pritchard y Engeln.

## 10. Referencias

Anthropic. (2026). *Claude* (versión Opus 5.5) [Modelo de lenguaje grande]. https://claude.ai

Departamento Administrativo Nacional de Estadística. (2025). *Encuesta de Tecnologías de la Información y las Comunicaciones en Hogares – ENTIC Hogares 2024* [Microdatos]. https://microdatos.dane.gov.co/index.php/catalog/909

Engeln, R., Loach, R., Imundo, M., & Zola, A. (2020). Compared to Facebook, Instagram use causes more appearance comparison and lower body satisfaction in college women. *Body Image, 34*, 38–45. https://doi.org/10.1016/j.bodyim.2020.04.007

Engeln, R., Zola, A., Imundo, M., & Loach, R. (2020). *Data for: Compared to Facebook, Instagram use causes more appearance comparison and greater body dissatisfaction in college women* (Versión 1) [Conjunto de datos]. Mendeley Data. https://doi.org/10.17632/w6hwvkc7b7.1

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95. https://doi.org/10.1109/MCSE.2007.55

McKinney, W. (2022). *Python for data analysis: Data wrangling with pandas, NumPy, and Jupyter* (3.ª ed.). O'Reilly Media.

Pritchard, M. (2021). *Social media and body image* (Versión 1) [Conjunto de datos]. Mendeley Data. https://doi.org/10.17632/49v6fx7ssg.1

The pandas development team. (s. f.). *pandas-dev/pandas: Pandas* [Software]. Zenodo. https://doi.org/10.5281/zenodo.3509134

Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M., Reddy, T., Cournapeau, D., Burovski, E., Peterson, P., Weckesser, W., Bright, J., van der Walt, S. J., Brett, M., Wilson, J., Millman, K. J., Mayorov, N., Nelson, A. R. J., Jones, E., Kern, R., Larson, E., … SciPy 1.0 Contributors. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods, 17*(3), 261–272. https://doi.org/10.1038/s41592-019-0686-2

Waskom, M. L. (2021). seaborn: Statistical data visualization. *Journal of Open Source Software, 6*(60), 3021. https://doi.org/10.21105/joss.03021
