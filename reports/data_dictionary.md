# Diccionario de datos — EV09

Variables de los dos datasets de análisis que se usan en el informe analítico. Se construyeron en la EV07 (`notebooks/data_preparation.ipynb`) y contienen solo jóvenes de 18 a 25 años.

**Fuentes de las descripciones:**
- el diccionario de códigos corregido (`data/processed/codebook_clean.csv`);
- las funciones de limpieza de la EV07;
- el diagnóstico de la EV06 (`reports/data_quality.md`).

**Rangos:** son los mínimos y máximos reales de los datos.

## 1. `pritchard_analysis.parquet` — 392 filas × 22 columnas

Encuesta a estudiantes universitarios de EE. UU. (Pritchard, 2021).

| Variable | Descripción | Tipo en Pandas | Tipo estadístico | Unidad o escala |
|---|---|---|---|---|
| `participant_id` | Identificador propio del participante (`P001`…) | `str` | Nominal (identificador) | — |
| `original_id` | Identificador del dataset original | `str` | Nominal (identificador) | — |
| `original_id_repeated` | `True` si el `original_id` aparece en 2 filas (id 10720) | `bool` | Nominal (dicotómica) | Verdadero / falso |
| `age` | Edad | `Int8` | Discreta | Años (18–25) |
| `gender` | Género | `category` | Nominal | Female, Male, Other, Transgender |
| `race` | Grupo étnico autorreportado | `category` | Nominal | 7 categorías |
| `uses_instagram` | ¿Usa Instagram? | `category` | Nominal (dicotómica) | Yes / No |
| `instagram_time_code` | Código del tiempo diario en Instagram | `Int8` | Ordinal | Código 1–12 (en los datos: 1–8 y 12) |
| `instagram_time` | Tiempo diario en Instagram, con etiqueta | `category` | Ordinal | Intervalos: 0-15 min … 5-6 hr |
| `instagram_visits` | Veces al día que entra a Instagram | `category` | Ordinal | Hardly ever … More times than I can count |
| `exposure_group` | Exposición a Instagram, agrupada con `pd.cut()` sobre `instagram_time_code` | `category` | Ordinal | baja (≤ 30 min), media (1-3 h), alta (≥ 3 h) |
| `edits_photos` | ¿Edita sus fotos antes de publicarlas en Instagram? | `category` | Nominal (dicotómica) | Yes / No |
| `appearance_comparison` | Comparación de la apariencia (PACS-R): promedio de 11 ítems | `float64` | Continua | Puntaje 0–4 (0 = nunca, 4 = siempre) |
| `comparison_level` | Nivel de comparación, agrupado con `pd.cut()` | `category` | Ordinal | baja (< 1), media (1–< 2), alta (≥ 2) |
| `media_pressure` | Presión de los medios por la apariencia (SATAQ-4) | `float64` | Continua | Puntaje 1–5 |
| `peer_pressure` | Presión de los pares por la apariencia (SATAQ-4) | `float64` | Continua | Puntaje 1–5 |
| `family_pressure` | Presión de la familia por la apariencia (SATAQ-4) | `float64` | Continua | Puntaje 1–5 |
| `thin_ideal` | Interiorización del ideal delgado (SATAQ-4) | `float64` | Continua | Puntaje 1–5 |
| `muscular_ideal` | Interiorización del ideal musculoso (SATAQ-4) | `float64` | Continua | Puntaje 1–5 |
| `body_surveillance` | Vigilancia corporal (OBCS): promedio de 8 ítems | `float64` | Continua | Puntaje 1–5 |
| `body_shame` | Vergüenza corporal (OBCS) | `float64` | Continua | Puntaje 1–5 |
| `physical_attractiveness` | Columna `PA` del dataset original. **Por verificar:** no está documentada en el codebook | `float64` | Continua | 11–55 (posible suma de 11 ítems de 1 a 5) |

## 2. `engeln_analysis.parquet` — 307 filas × 15 columnas

Experimento con mujeres universitarias de EE. UU. (Engeln et al., 2020): 7 minutos en Instagram, en Facebook o en un juego de control.

| Variable | Descripción | Tipo en Pandas | Tipo estadístico | Unidad o escala |
|---|---|---|---|---|
| `participant_id` | Identificador propio del participante (`E001`…) | `str` | Nominal (identificador) | — |
| `condition` | Código de la condición experimental | `Int8` | Nominal | 1 = Facebook, 2 = Instagram, 3 = juego |
| `condition_group` | Condición experimental, con etiqueta | `category` | Nominal | Facebook, Instagram, Control (game) |
| `age` | Edad | `Int8` | Discreta | Años (18–22 en los datos) |
| `biss_pre` | Satisfacción con la apariencia antes de la tarea (BISS corregido) | `float64` | Continua | Puntaje 1–9 (más alto = más satisfacción) |
| `biss_post` | Satisfacción con la apariencia después de la tarea (BISS corregido) | `float64` | Continua | Puntaje 1–9 |
| `biss_change` | Cambio en la satisfacción: `biss_post − biss_pre` | `float64` | Continua | Puntos BISS (negativo = baja la satisfacción) |
| `negative_affect_pre` | Afecto negativo antes de la tarea (PANAS) | `float64` | Continua | Puntaje 1–5 |
| `negative_affect_post` | Afecto negativo después de la tarea | `float64` | Continua | Puntaje 1–5 |
| `positive_affect_pre` | Afecto positivo antes de la tarea (PANAS) | `float64` | Continua | Puntaje 1–5 |
| `positive_affect_post` | Afecto positivo después de la tarea | `float64` | Continua | Puntaje 1–5 |
| `comparison_during_task` | Comparación de la apariencia durante la tarea. Vacía en el grupo de control (por diseño) | `float64` | Continua | Escala 1–7 |
| `appearance_thoughts` | Cuánto pensó en su apariencia durante la tarea | `Int8` | Ordinal | 1 = nada … 7 = mucho |
| `pct_time_images_people` | Porcentaje del tiempo que vio imágenes de personas. Vacía en el grupo de control | `float64` | Continua | % (0–100) |
| `task_incomplete` | `True` si hizo la tarea en redes pero le falta algún porcentaje | `boolean` | Nominal (dicotómica) | Verdadero / falso |

## 3. Notas para el análisis

- **Promedios de escalas Likert:** las escalas que son promedio de varios ítems (PACS-R, SATAQ-4, OBCS, BISS, PANAS) se tratan como **continuas**, con su rango. Los códigos ordinales sueltos (`instagram_time_code`, `appearance_thoughts`) **no se promedian**: se resumen con frecuencias y medianas. Fue una decisión de la EV06.
- **Faltantes:** no se imputó ningún valor, y cada análisis informa su número de casos.
- **Sin variables de moda o maquillaje:** ninguna variable mide preferencias de moda o maquillaje. Esa parte de la pregunta queda como limitación.
- **DANE:** sus indicadores agregados están en `project_indicators.csv` y `dane_youth_indicators.csv`. Solo se usan como contexto.

## 4. Clasificaciones con dudas (autoverificación)

| Variable | Duda | Decisión |
|---|---|---|
| `physical_attractiveness` | El codebook no la describe; solo se conoce su rango (11–55) | No se usa en el análisis hasta verificarla |
| `appearance_comparison`, `media_pressure` y las demás escalas | Son promedios de ítems ordinales; tratarlas como continuas es una convención, no un hecho | Se tratan como continuas, reportando también la mediana |
| `instagram_time_code` | Los códigos son intervalos de ancho desigual (15 min frente a 1 h) | Se trata como ordinal y no se promedia |
| Nombres de instrumentos (SATAQ-4, OBCS, PANAS) | Se deducen de los nombres de las columnas (`PressureMedia`, `IntlThin`, `BodySurv`, `BodySham`, `PA1…`/`NA10…`) y de los rangos; el codebook no nombra el instrumento | Confirmarlos con la ficha de Mendeley o el artículo antes de citarlos en el informe |
| `comparison_during_task` | Su escala (1–7) viene del rango de los datos, no de una etiqueta del codebook | Se interpreta solo en relativo (más alto = más comparación) |
