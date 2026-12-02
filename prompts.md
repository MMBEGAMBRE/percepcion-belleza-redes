# Bitácora de prompts — EV09

Registro del uso de asistentes de inteligencia artificial en la evidencia **GA1-220501094-01-AA1-EV09 — Proyecto final: informe analítico**. Se actualiza mientras avanza el proyecto, no al final.

## Ficha del proyecto

| Campo | Valor |
|---|---|
| Proyecto | Percepción de la belleza e influencia de las redes sociales |
| Aprendiz | Maileth Begambre |
| Programa | Tecnólogo en Análisis y Desarrollo de Software (ADSO), SENA |
| Ficha | 3223873 |
| Evidencia | GA1-220501094-01-AA1-EV09 |
| Pregunta analítica | ¿Qué relación existe entre la frecuencia de exposición a contenido de belleza en redes sociales, la comparación de la apariencia con otras personas y los cambios que reportan los jóvenes de 18 a 25 años en su percepción de la belleza y sus preferencias de moda o maquillaje? |
| Tipo de análisis | Descriptivo y exploratorio (diagnóstico en el experimento de Engeln) |
| Datasets | Pritchard (2021), Engeln et al. (2020) y DANE ENTIC Hogares 2024 (procesados en `data/processed/`) |
| Asistentes de IA | Claude Code (extensión de VS Code), modelo Claude Opus 5.5, Anthropic |

## Catálogo de técnicas

Nombres que se usan en la columna **Técnicas** de cada registro. Se tomaron del material *Fundamentos y técnicas básicas de prompt engineering* y de la guía de la EV09.

| Técnica | En qué consiste | Cuándo conviene |
|---|---|---|
| Zero-shot | Pedir la tarea sin ejemplos | Tareas simples o exploratorias |
| Few-shot | Incluir uno o más ejemplos del resultado esperado | Cuando se necesita un estilo o formato exacto |
| Rol | Asignar un papel al asistente («Eres un analista de datos…») | Para fijar el nivel técnico y el enfoque |
| Instrucción explícita | Verbos de acción claros y pasos concretos | Tareas con varios requisitos |
| Contexto estructurado | Dar el contexto del proyecto organizado (columnas, tipos, objetivo) | Siempre que la respuesta dependa de los datos |
| Delimitadores | Separar instrucciones, datos y ejemplos con `"""`, `---` o etiquetas | Prompts largos o con datos pegados |
| Formato de salida | Indicar la forma de la respuesta (tabla, lista, código, Markdown) | Cuando la salida se pega en el notebook o el informe |
| Restricciones | Límites explícitos (solo pandas, no inventar cifras, máximo N palabras) | Para evitar respuestas genéricas o alucinaciones |
| Paso a paso (chain of thought) | Pedir que razone o resuelva por etapas | Cálculos, depuración e interpretación |
| Encadenamiento de prompts | Usar la salida de un prompt como entrada del siguiente | Tareas largas divididas en partes |
| Refinamiento iterativo | Corregir o mejorar una respuesta anterior con un nuevo prompt | Cuando la primera versión no es suficiente |
| Autoverificación (self-reflection) | Pedir al asistente que revise su propia respuesta contra criterios | Antes de aceptar código, cifras o referencias |

## Cómo se registra cada prompt

| Campo | Descripción |
|---|---|
| Herramienta y modelo | Asistente y versión del modelo |
| Técnicas | Nombres del catálogo |
| Objetivo | Qué se buscaba con el prompt |
| Prompt | Texto completo y literal |
| Evidencia | Commit, celda del notebook, figura o sección del informe |
| Verificación y ajustes | Qué comprobé yo y qué cambié |

---

## Práctica del Momento 1: zero-shot frente a prompt mejorado

### Prompt P.1: versión zero-shot

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Zero-shot |
| Objetivo | Obtener el código que calcula la media de una columna, sin dar contexto |

**Prompt (literal):**

```text
Dame el código para calcular la media de una columna
```

**Respuesta (literal):**

```python
import pandas as pd

df = pd.read_csv("datos.csv")      # carga tus datos
media = df["nombre_columna"].mean()
print(media)
```

**Lo que noté en la respuesta:**
- **Es genérica:** usa nombres inventados (`datos.csv`, `nombre_columna`) y supone un CSV, aunque mis datos están en Parquet.
- **No sirve sin adaptarla:** no se puede copiar y ejecutar tal cual en mi cuaderno.
- **Sí es útil en un punto:** avisa que `mean()` ignora los nulos y que una columna no numérica debe convertirse primero.

### Prompt P.2: versión mejorada

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Rol, Contexto estructurado, Restricciones, Formato de salida |
| Objetivo | El mismo de P.1, pero con rol, contexto (DataFrame, columna, tipo, escala, nulos), restricciones y formato de salida |
| Evidencia | Código ejecutado sobre `data/processed/pritchard_analysis.parquet`; coincide con la sección 4.2 del cuaderno |

**Prompt (literal):**

```text
Eres un analista de datos que usa pandas. Tengo el DataFrame pritchard con la columna
media_pressure (float64, escala 1 a 5, 1 nulo). Escribe el código para calcular su media
ignorando los nulos, redondeada a 2 decimales. Restricción: solo pandas, sin bucles.
Formato: un bloque de código y una línea que explique el resultado.
```

**Respuesta (literal):**

```python
media = pritchard["media_pressure"].mean(skipna=True).round(2)
media
```

> `mean(skipna=True)` promedia los 391 valores válidos sin contar el nulo, y `round(2)` deja el resultado con 2 decimales.

**Verificación y ajustes:**
- **Ejecución:** ejecuté el código con mis datos y dio `3.21`, con 391 valores válidos y 1 nulo. Es la misma media que muestra el cuaderno (sección 4.2).
- **Documentación:** `Series.mean(skipna=True)` y el método `round()` existen en la documentación oficial de pandas.

### Comparación de las dos respuestas

| Aspecto | P.1: zero-shot | P.2: mejorado |
|---|---|---|
| Nombres | Inventados (`df`, `datos.csv`, `nombre_columna`) | Los míos (`pritchard`, `media_pressure`) |
| Carga de datos | Supone un CSV que no existe | No la repite: usa el DataFrame que ya tengo |
| Nulos | Lo menciona como nota | Explícito en el código (`skipna=True`) y cuenta cuántos valores usa (391) |
| Formato | Libre | El pedido: un bloque de código y una línea de explicación |
| ¿Se ejecuta tal cual en mi cuaderno? | **No**, hay que adaptarlo | **Sí**, dio 3,21 a la primera |

**Conclusión:** el modelo y la tarea fueron los mismos. Lo que cambió fue la calidad del prompt. Al agregar rol, contexto de mis columnas, restricciones y formato de salida, la respuesta pasó de genérica a directamente utilizable y verificable.

---

## 1. Planteamiento

### Prompt 1.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Contexto estructurado, Delimitadores |
| Objetivo | Darle al asistente la guía completa de la EV09 como contexto, dentro del repositorio del proyecto |
| Evidencia | Respuesta en la conversación; sirvió de base para el prompt 1.2 |

**Prompt (literal):**

```text
[Texto completo de la guía de aprendizaje «GA1-220501094-01-AA1-EV09 - Proyecto final:
informe analítico de la idea de proyecto de ciencia de datos con apoyo de inteligencia
artificial» (GFPI-F-135 V04), pegado sin cambios como contenido delimitado.]
```

**Verificación y ajustes:** el asistente revisó el repositorio (ramas, commits, archivos de `data/processed/` y tipos de datos de `pritchard_analysis` y `engeln_analysis`) antes de proponer algo. No respondió de forma genérica sino a partir del estado real del proyecto.

### Prompt 1.2

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Zero-shot, Encadenamiento de prompts |
| Objetivo | Saber qué falta en el repositorio para cumplir la EV09 y obtener una propuesta de subpreguntas |
| Evidencia | Subpreguntas de la sección 3 del informe y del notebook (`notebooks/analytical_report.ipynb`, Momento 2) |

**Prompt (literal):**

```text
para la actividad 9 que me falta, que tengo que cambiar
```

**Respuesta resumida:** una lista de 11 pendientes (rama, bitácora, diccionario de datos, matplotlib y seaborn, notebook, figuras, informe, README, commits, fusión y etiqueta `v1.0.0`, borrar `untitled.txt`), una advertencia y 5 subpreguntas:

1. ¿Cuánto usan Instagram los jóvenes y qué tan común es que se comparen?
2. ¿Cómo varían la comparación, la presión de los medios y el ideal delgado según el nivel de exposición? (Pritchard)
3. ¿Qué pesa más en la presión y la imagen corporal: el tiempo de uso o la comparación? (correlaciones)
4. ¿Cambia la satisfacción con la apariencia después de 7 minutos en Instagram, en Facebook o en el juego de control? (Engeln)
5. ¿Qué tan extendido está el uso de redes entre los jóvenes colombianos? (DANE, como contexto)

La advertencia: ningún dataset mide «preferencias de moda o maquillaje», así que esa parte de la pregunta debe quedar como limitación y no se pueden inventar datos.

**Verificación y ajustes:**

- Comprobé que cada subpregunta se puede responder con columnas que existen:
  - `instagram_time`, `exposure_group`, `appearance_comparison`, `media_pressure`, `thin_ideal` y `body_surveillance` en Pritchard;
  - `condition_group` y `biss_change` en Engeln;
  - `project_indicators.csv` para el DANE.
- Acepté que la parte de moda y maquillaje queda como limitación, porque es coherente con lo que se concluyó en la EV07.
- El prompt fue zero-shot y muy corto. Funcionó porque el prompt 1.1 ya había dado el contexto; sin él, la respuesta habría sido genérica.

---

## 2. Diccionario de datos

### Prompt 2.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Rol, Encadenamiento de prompts |
| Objetivo | Elaborar el diccionario de datos de `pritchard_analysis` y `engeln_analysis` con variable, descripción, tipo en Pandas, tipo estadístico y unidad |
| Evidencia | [`reports/data_dictionary.md`](reports/data_dictionary.md), commit `feat: agregar el diccionario de datos y cargar los datos procesados` |

**Prompt (literal):**

```text
Actúa como analista de datos senior que documenta datasets y el commit haslos en español
```

**Contexto del encadenamiento:** el asistente me había propuesto un prompt más largo, con contexto, delimitadores, formato de salida, restricciones y autoverificación. Envié una versión corta que conserva solo el **rol**, porque el resto del contexto ya estaba en la conversación. El asistente usó como especificación el formato y las restricciones del prompt propuesto: tabla por dataset, no inventar descripciones, marcar "por verificar" y revisar sus propias dudas.

**Verificación y ajustes:**

- **Tipos y rangos:** el asistente sacó los `dtypes`, nulos, mínimos y máximos con código, en vez de suponerlos. Comparé la tabla con esas salidas.
- **Etiquetas:** las de `instagram_time`, `instagram_visits`, `condition` y `appearance_thoughts` coinciden con `codebook_clean.csv`.
- **`physical_attractiveness`:** quedó "por verificar", porque ninguna fuente del proyecto la describe. No se usará en el análisis.
- **Nombres de instrumentos (SATAQ-4, OBCS, PANAS):** el asistente advirtió que los dedujo de los nombres de las columnas. Quedan pendientes de confirmar con la ficha de Mendeley antes de citarlos en el informe.
- **Ajuste:** pedí que los commits se escriban en español.

## 3. Carga y validación

### Prompt 3.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Encadenamiento de prompts, Instrucción explícita |
| Objetivo | Crear `notebooks/analytical_report.ipynb`, cargar los datasets procesados con rutas relativas y validar la carga contra el diccionario de datos |
| Evidencia | `notebooks/analytical_report.ipynb`, secciones 3.1 a 3.5; commit `feat: agregar el diccionario de datos y cargar los datos procesados` |

**Prompt (literal):**

```text
Siguiente paso: apartado 3
```

**Contexto del encadenamiento:** el prompt remite al que me había propuesto el asistente en su respuesta anterior. Ese prompt tenía rol, pasos numerados (importar, cargar con `pathlib`, validar con `shape`, `dtypes` e `info()`, y comparar con el diccionario usando `assert`), la restricción de no modificar los datos y una interpretación después de cada salida.

**Verificación y ajustes:**

- **Ejecución:** ejecuté el cuaderno completo. `shape` da 392 × 22 en Pritchard y 307 × 15 en Engeln, y los 37 tipos coinciden con el diccionario.
- **Funciones:** comprobé en la documentación oficial que `pd.read_parquet`, `DataFrame.info` y `Series.between` existen.
- **Error detectado (ver 12.2):** la primera versión del `assert` de rangos fallaba. Usaba `stack().between(...)`, y en pandas 3 `stack()` ya no descarta los nulos, así que `NaN.between()` daba `False`. Se corrigió con `stack().dropna()`.
- **Entorno:** el Control de aplicaciones de Windows bloquea el comando `jupyter execute`. El cuaderno se ejecutó con `nbclient` desde Python, y también corre con **Run All** en VS Code.
- **`requirements.txt`:** se actualizó con `matplotlib`, `seaborn` y `scipy`.

## 4. Análisis univariado

### Prompt 4.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Encadenamiento de prompts, Few-shot, Restricciones, Formato de salida |
| Objetivo | Calcular las medidas de tendencia central y de dispersión y las frecuencias, graficar cada variable según su tipo e interpretar cada resultado |
| Evidencia | `notebooks/analytical_report.ipynb`, Momento 4 (4.1 a 4.4) y Figuras 1 a 4; commit `feat: agregar el análisis univariado` |

**Prompt (literal):**

```text
Siguiente paso: apartado 4
```

**Contexto del encadenamiento:** el prompt remite al que me había propuesto el asistente. Ese prompt incluía:
- la lista de variables cuantitativas (con `describe()` y las medidas de tendencia y dispersión) y cualitativas (con `value_counts()` y `value_counts(normalize=True)`);
- el tipo de gráfica para cada tipo de variable;
- **un ejemplo de interpretación** (few-shot): *"La mediana de presión de los medios es 3,25 sobre 5…"*;
- la restricción: *"No inventes cifras: toda cifra de la interpretación debe salir de una salida del notebook"*.

**Verificación y ajustes:**

- **Cifras:** comparé cada cifra de las interpretaciones con las salidas del cuaderno. Por ejemplo, PACS-R tiene media 1,80 y mediana 1,82, y el 47,7 % usa Instagram 1-2 h.
- **Cifras sin salida:** donde una cifra no tenía salida propia, se agregó código que la imprime. Así pasó con el % de personas con PACS-R = 0 o 4, el % que baja la satisfacción y la mediana de `body_shame`, que no estaba en la tabla.
- **Bins de los histogramas:** en la primera versión de las Figuras 2 y 4 se veían huecos que no existen en los datos, porque los bins (0,25) no coincidían con los pasos de las escalas: PACS-R avanza de 1/11 en 1/11 y BISS de 1/6 en 1/6. Se cambiaron para que coincidan con esos pasos.
- **Atípicos:** antes de afirmar "2 atípicos" se contaron con la regla de 1,5 RIC, porque en el boxplot varias personas con el mismo valor se ven como un solo punto. El conteo confirmó 2 personas.
- **Funciones:** comprobé en la documentación oficial que existen `Series.value_counts(normalize=True)`, `Series.quantile`, `Series.skew`, `Axes.bar_label` y el parámetro `tick_labels` de `Axes.boxplot` (matplotlib ≥ 3.9).
- **Ejemplo few-shot:** la mediana de 3,25 del ejemplo resultó coincidir con la salida real de `media_pressure`.

## 5. Análisis bivariado

### Prompt 5.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Encadenamiento de prompts, Paso a paso (chain of thought), Autoverificación |
| Objetivo | Responder SP2 a SP5 con `groupby()`, `agg()`, `crosstab()` y `pivot_table()`, correlaciones, pruebas de hipótesis y análisis de atípicos |
| Evidencia | `notebooks/analytical_report.ipynb`, Momento 5 (5.1 a 5.4); commit `feat: agregar el análisis bivariado y por segmentos` |

**Prompt (literal):**

```text
Siguiente paso: apartados 5 y 6
```

**Contexto del encadenamiento:** el prompt remite al que me había propuesto el asistente. Ese prompt pedía cuatro pasos numerados (uno por subpregunta), que explicara qué prueba estadística usaba y por qué, y una **autoverificación**: *"Antes de interpretar, revisa que los n de cada grupo y las cifras coincidan con las salidas, y dime si algún resultado es débil (grupo pequeño, correlación baja o p > 0,05)"*.

**Verificación y ajustes:**

- **Coincidencia con la EV07:** se agregó un `assert` que compara los porcentajes de la SP2 con los indicadores I1 a I4 guardados en `project_indicators.csv`. Coinciden.
- **La autoverificación cambió la conclusión de la SP2.** Las barras (Figura 5) sugerían que la exposición alta aumenta la presión, pero:
  - Kruskal-Wallis no es significativo (p = 0,31 y p = 0,33);
  - el grupo alto es 78,6 % mujeres;
  - dentro de cada género, la presión no cambia con la exposición.

  Esto no aparecía en el README de la EV07 y lo registré como hallazgo.
- **Resultados débiles señalados:** Instagram frente a Facebook (Mann-Whitney p = 0,12), el control al límite (p = 0,049), el ideal delgado por exposición (p = 0,065) y el grupo de exposición alta pequeño (n = 42).
- **Elección de pruebas:** contrasté en la documentación de SciPy que `stats.kruskal`, `stats.spearmanr`, `stats.wilcoxon`, `stats.mannwhitneyu(alternative="less")` y `stats.ttest_ind(equal_var=False)` existen y hacen lo que se dice. Elegí pruebas no paramétricas porque las escalas son promedios de ítems ordinales.
- **Atípicos:** se comprobó que la dirección del efecto de Instagram no depende de los atípicos (mediana −0,17 y Mann-Whitney basada en rangos). Su media, en cambio, sí es sensible (de −0,18 a −0,08 sin atípicos), y eso quedó escrito en la interpretación.

## 6. Visualización

### Prompt 6.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Encadenamiento de prompts, Instrucción explícita, Restricciones |
| Objetivo | Graficar cada relación con el tipo de gráfica adecuado (tabla de la EV08), con título, ejes con unidad, leyenda y fuente, y guardar cada figura con `plt.savefig()` en `reports/figures/` |
| Evidencia | Figuras 1 a 10 en `reports/figures/`; commit `feat: exportar las figuras del informe` |

**Prompt (literal):** el mismo del prompt 5.1:

```text
Siguiente paso: apartados 5 y 6
```

**Figuras producidas:** 10 figuras de 7 tipos (la guía pide al menos 5 figuras de 3 tipos):

| Tipo | Figuras |
|---|---|
| Barras | 1 y 10 |
| Histograma | 2 y 4 |
| Boxplot | 3 y 8 |
| Barras agrupadas | 5 |
| Mapa de calor | 6 |
| Dispersión | 7 |
| Líneas | 9 |

**Verificación y ajustes:**

- **Revisión visual:** abrí cada PNG antes de interpretarla y verifiqué que tuviera título, ejes con unidad, leyenda cuando hay más de una serie y fuente.
- **Escala de la Figura 9:** en la primera versión el eje y iba de 4,83 a 5,17, y eso hacía ver enorme un cambio de 0,18 puntos. Se fijó en 4,5–5,5 para no exagerar.
- **Leyenda de la Figura 8:** tapaba un punto atípico y se movió por encima del gráfico.
- **Colores:** la exposición, que es ordinal, usa un solo tono de azul de claro a oscuro. Las condiciones, que son nominales, usan colores distintos y fijos. Las correlaciones usan una paleta divergente, con gris en 0.
- **Gráfico de líneas:** el dataset no tiene una variable de tiempo, así que el gráfico de líneas se usó para la medición antes y después de Engeln (Figura 9).

## 7. Hallazgos

### Prompt 7.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Encadenamiento de prompts, Delimitadores, Formato de salida, Restricciones, Autoverificación |
| Objetivo | Responder cada subpregunta y la pregunta analítica, redactar 3 a 5 hallazgos, al menos 3 recomendaciones, y las limitaciones y próximos pasos, **solo con los resultados reales** |
| Evidencia | `notebooks/analytical_report.ipynb`, Momento 6 (6.1 a 6.6); commit `feat: agregar los hallazgos y las recomendaciones` |

**Prompt (literal):**

```text
Siguiente paso: apartado 7
```

**Contexto del encadenamiento:** el prompt remite al que me había propuesto el asistente, que cumple la indicación de la guía de entregarle a la IA los resultados reales:
- **Delimitadores:** un bloque `"""` con las cifras reales de SP2 a SP5, copiadas de las salidas del cuaderno.
- **Formato de salida:** respuesta por subpregunta, un párrafo para la pregunta principal, hallazgos con *qué / evidencia / implicación*, recomendaciones, y limitaciones y próximos pasos.
- **Restricción:** *"No agregues cifras que no estén en el bloque o en las salidas del notebook"*.
- **Autoverificación:** *"verifica que cada recomendación esté ligada a un hallazgo concreto"*.

**Verificación y ajustes:**

- **Tabla de evidencias (6.1):** se agregó una tabla que reúne con código las cifras citadas en los hallazgos (porcentajes, ρ, cambios en BISS y p-valores) a partir de los objetos ya calculados. Comparé cada cifra del texto con esa tabla. Por ejemplo, 95,15 % se redondea a 95,2 % y −0,4231 a −0,42.
- **Recomendaciones:** las 5 tienen una columna «Hallazgo» que las liga a H1–H5. Revisé que ninguna dependa de datos de moda o maquillaje, que no se midieron, ni de efectos a largo plazo, que no se probaron.
- **Límites de la respuesta:** la respuesta a la pregunta analítica deja explícito lo que **no** se puede responder (preferencias de moda o maquillaje) y que el efecto de Instagram es pequeño y de corto plazo.
- **Ajuste:** en H2, la idea de que "repetido a diario puede acumularse" se marcó como **hipótesis no probada**, para no presentarla como un resultado.

## 8. Informe analítico

### Prompt 8.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Encadenamiento de prompts, Rol, Formato de salida, Restricciones, Autoverificación |
| Objetivo | Redactar `reports/analytical_report.md` con los 10 apartados de la guía, exportarlo a PDF y comprobar que cada referencia APA 7 exista |
| Evidencia | [`reports/analytical_report.md`](reports/analytical_report.md), `reports/analytical_report.pdf` y `scripts/build_report_pdf.py`; commit `docs: agregar el informe analítico` |

**Prompt (literal):**

```text
Siguiente paso: apartado 8
```

**Contexto del encadenamiento:** el prompt remite al que me había propuesto el asistente:
- **rol:** *"analista de datos que redacta un informe ejecutivo para directivos de bienestar universitario"*;
- **formato de salida:** la estructura de 10 apartados de la guía;
- **restricciones:** *"cada cifra debe estar en una salida del notebook; no inventes referencias: busca y confirma cada una (DOI o URL) antes de incluirla, e incluye a Claude como asistente de IA"*.

**Verificación y ajustes:**

- **Cifras:** cada cifra del informe sale de la tabla de evidencias (sección 6.1 del cuaderno) o de las salidas del Momento 5. El informe no tiene cifras propias.
- **Referencias verificadas en internet una por una (búsqueda web del asistente):**
  - **Engeln, Loach, Imundo y Zola (2020):** artículo en *Body Image, 34*, 38–45, doi:10.1016/j.bodyim.2020.04.007. Se confirmó que el artículo existe y que es distinto del conjunto de datos (que tiene otro orden de autores y otro título).
  - **Hunter (2007):** *Computing in Science & Engineering, 9*(3), 90–95, doi:10.1109/MCSE.2007.55. Coincide con la página «Citing Matplotlib».
  - **Waskom (2021):** *JOSS, 6*(60), 3021, doi:10.21105/joss.03021.
  - **Virtanen et al. (2020):** *Nature Methods, 17*, 261–272. La primera búsqueda mostró listas de autores distintas, así que se consultó la página oficial «Citing SciPy». Los 19 primeros autores y el autor colectivo final (SciPy 1.0 Contributors) coinciden con el formato APA (19 autores, puntos suspensivos y el último).
  - **pandas:** DOI de concepto 10.5281/zenodo.3509134, recomendado en la página oficial «Citing pandas». Se cita sin año (s. f.), porque es el registro general y no el de la versión 3.1.1.
  - **Claude:** formato APA para modelos de lenguaje (empresa, año, nombre y versión, descriptor entre corchetes y URL), según el blog de estilo APA.
- **Instrumentos:** la ficha de Pritchard en Mendeley se leyó completa. Menciona los constructos (autoobjetivación, interiorización y comparación de la apariencia), pero **no nombra los instrumentos**. Por eso el informe aclara que SATAQ-4, OBCS y PACS-R se deducen de las columnas.
- **PDF:** no hay pandoc, así que se convirtió el Markdown a HTML con la librería `markdown` y se imprimió a PDF con Edge en modo headless. La primera versión mostraba las listas pegadas al párrafo anterior y la portada sin formato, porque esa librería exige una línea en blanco antes de cada lista y 4 espacios de sangría. Se corrigió con una función de adaptación en el script, revisando capturas de pantalla.

## 9. Versionamiento y documentación

### Prompt 9.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Encadenamiento de prompts, Formato de salida, Restricciones |
| Objetivo | Actualizar el `README.md` con la descripción y la pregunta, el resumen de resultados con 2 figuras, la estructura del repositorio, las instrucciones de reproducción y el enlace a la bitácora |
| Evidencia | [`README.md`](README.md); commit `docs: actualizar el README con los resultados y las instrucciones` |

**Prompt (literal):**

```text
Siguiente paso: apartado 9
```

**Contexto del encadenamiento:** el prompt remite al que me había propuesto el asistente. Pedía las cinco secciones de la guía, incluir el problema de Smart App Control con su solución, conservar más cortas las secciones de la EV06 y la EV07, y la restricción: *"No pongas cifras que no estén en el informe"*.

**Verificación y ajustes:**

- **Cifras:** cada cifra del resumen de resultados (ρ 0,07–0,11 y 0,56–0,62, −0,30, p = 0,0009, −0,42, 78,6 % y 89,1 %) aparece en el informe y en la tabla de evidencias del cuaderno.
- **Instrucciones:** comprobé que el comando del paso 2 (`python -m nbconvert …`) es el mismo que funcionó en el apartado 11, y que las rutas de las 2 figuras existen en `reports/figures/`.
- **Etiquetas:** con `git tag` comprobé que en el repositorio existen `v0.1` a `v0.8` y `v1.0` antes de describirlas en la tabla de versiones.
- **Orden de los commits:** la tabla sigue el orden real del historial. El README se hizo antes de completar la bitácora, porque la reflexión final la escribo yo al cierre.
- **Cierre del versionamiento:**
  - se fusionó `feature/analytical-report` en `develop` (commit `chore: integrar feature/analytical-report en develop`) y `develop` en `main` (`release: entrega EV09 - informe analítico con apoyo de IA`);
  - se creó la etiqueta anotada `v1.0.0` sobre `main`;
  - las tres ramas y la etiqueta se publican en GitHub con `git push`.

## 10. Sustentación

### Prompt 10.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Encadenamiento de prompts, Rol, Formato de salida, Few-shot, Restricciones |
| Objetivo | Preparar 6 a 8 diapositivas con guion de 8 a 10 min, un ejemplo de la bitácora (prompt inicial → refinamiento → verificación) y las preguntas probables del instructor con su respuesta y la sección del cuaderno que la respalda |
| Evidencia | Presentación de 8 diapositivas con notas del orador (Claude, descargable en PPTX o PDF); [`docs/sustentacion.md`](docs/sustentacion.md); commit `docs: preparar la sustentación` |

**Prompt (literal):**

```text
Siguiente paso: apartado 10
```

**Contexto del encadenamiento:** el prompt remite al que me había propuesto el asistente:
- **rol:** *"instructor del SENA que evalúa sustentaciones"*;
- **formato de salida:** diapositivas, guion y lista de preguntas;
- **few-shot:** un ejemplo de pregunta y respuesta: *"¿Por qué usaste Spearman y no Pearson? → Porque instagram_time_code es ordinal… (sección 5.2)"*;
- **restricción:** *"Usa solo cifras del informe"*.

**Verificación y ajustes:**

- **Cifras:** cada cifra de las diapositivas (ρ ≈ 0,1 y ≈ 0,6, −0,30, p = 0,0009, −0,42, p = 0,12, 89,1 %, 78,6 %, p = 0,33, n = 42) está en el informe y en la tabla de evidencias.
- **Error corregido:** la diapositiva del ejemplo decía «12 técnicas», pero el catálogo tiene 12 y en la bitácora se usaron 11, porque «Refinamiento iterativo» no se registró en ningún apartado. Se corrigió a 11.
- **Respuestas:** para cada una de las 12 preguntas revisé que la sección del cuaderno indicada contenga el código o la salida que la respalda. Por ejemplo, `alternative="less"` en 5.3 y `bins=[0, 2, 4, 12]` en la función de agrupación de la EV07.
- **Para practicar:** debo ensayar las respuestas con mis palabras, en especial qué significa un p-valor y por qué Spearman, porque la guía dice que lo que no pueda explicar no se tendrá en cuenta como logrado.

## 11. Depuración

### Prompt 11.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Encadenamiento de prompts, Contexto estructurado, Delimitadores, Paso a paso (chain of thought), Restricciones |
| Objetivo | Entender por qué Windows bloquea `jupyter execute` y `pyreadstat`, y encontrar una forma de ejecutar el cuaderno de principio a fin **sin desactivar la seguridad del equipo** |
| Evidencia | Instrucciones de ejecución del `README.md`; cuaderno reejecutado con `nbconvert` (35/35 celdas, 0 errores); commit `docs: registrar la depuración del entorno de ejecución` |

**Prompt (literal):**

```text
Siguiente paso: apartado 11
```

**Contexto del encadenamiento:** el prompt remite al que me había propuesto el asistente. Incluía:
- los mensajes de error exactos entre `"""` (`[WinError 4551] Una directiva de Control de aplicaciones bloqueó este archivo` y `ImportError: DLL load failed while importing _readstat_parser`);
- el contexto (Windows 11, Python 3.14, `.venv`);
- la petición de explicar paso a paso;
- la restricción de no desactivar la seguridad.

**Diagnóstico (paso a paso):**
1. **Qué dice el error:** `WinError 4551` significa que la política de integridad de código de Windows impidió cargar un archivo.
2. **Qué política es:** se leyó el registro `HKLM\SYSTEM\CurrentControlSet\Control\CI\Policy`. `VerifiedAndReputablePolicyState = 1` indica que **Smart App Control está activo en modo de aplicación**: bloquea binarios sin firma digital y sin reputación conocida.
3. **Qué archivos bloquea:** se leyeron los eventos 3033/3077 del registro `Microsoft-Windows-CodeIntegrity/Operational`. Bloqueó `jupyter-execute.exe` (un lanzador que pip genera en cada instalación, por eso no tiene firma), `pyreadstat\_readstat_parser.pyd` y algunas DLL opcionales de `pyarrow` y `scipy`.
4. **Qué funciona:** se probaron los imports uno por uno. `scipy.stats`, `scipy.sparse` y `pyarrow.parquet` cargan bien. `pyreadstat` sigue bloqueado.
5. **Solución:** `python -m nbconvert --to notebook --execute --inplace notebooks/analytical_report.ipynb` ejecuta el cuaderno dentro de `python.exe`, que está firmado, sin usar el lanzador bloqueado. **Resultado: 35 de 35 celdas ejecutadas y 0 errores.** En VS Code, **Run All** también funciona, porque usa el kernel `ipykernel` con `python.exe`.

**Verificación y ajustes:**

- **Diagnóstico con evidencia:** no se aceptó una explicación genérica; el diagnóstico salió del registro y de los eventos reales de Windows.
- **Sin desactivar la seguridad:** se descartó apagar Smart App Control, porque baja la seguridad del equipo y Windows no permite volver a encenderlo sin reinstalar el sistema.
- **Notebooks de la EV06/EV07:** como leen `.sav` con `pyreadstat`, en este equipo no se pueden reejecutar. Se documentó la alternativa: otro equipo, GitHub Codespaces o Google Colab. **No afecta a la EV09**, que lee los `.parquet` procesados.
- **Comprobación del cuaderno:** después de reejecutarlo con `nbconvert`, se comparó con la versión anterior. El `git diff` solo mostró marcas de tiempo de ejecución: las salidas son las mismas.

---

## 12. Cierre

### Prompt 12.1

| Campo | Registro |
|---|---|
| Herramienta y modelo | Claude Code (extensión de VS Code) · Claude Opus 5.5 |
| Técnicas | Zero-shot, Encadenamiento de prompts, Restricciones |
| Objetivo | Redactar un borrador de la reflexión final (12.3) a partir de lo ocurrido en el proyecto |
| Evidencia | Sección 12.3; commit `docs: completar la bitácora de prompts y la reflexión sobre la IA` |

**Prompt (literal):**

```text
Reflexión final de la sección 12 de la bitácora, de 5 a 8 líneas hazlo tu
```

**Restricción del encadenamiento:** el mensaje anterior del asistente pedía 5 a 8 líneas y daba cuatro preguntas guía: en qué ayudó la IA, qué error sorprendió, qué se aprendió sobre los prompts y qué se haría distinto.

**Verificación y ajustes:** el asistente advirtió que la reflexión debe ser mía, porque el instructor puede preguntar por ella. Por eso la redactó solo con hechos registrados en esta bitácora: los errores de la sección 12.2 y la forma real en que se escribieron los prompts. Revisé que cada afirmación corresponda a un registro: el género (5.1), el eje de la Figura 9 (6.1), los bins (4.1) y la tabla de evidencias (7.1).

### 12.1 Matriz de técnicas por apartado

| Técnica | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Zero-shot | ✔ | | | | | | | | | | | ✔ | 2 |
| Few-shot | | | | ✔ | | | | | | ✔ | | | 2 |
| Rol | | ✔ | | | | | | ✔ | | ✔ | | | 3 |
| Instrucción explícita | | | ✔ | | | ✔ | | | | | | | 2 |
| Contexto estructurado | ✔ | | | | | | | | | | ✔ | | 2 |
| Delimitadores | ✔ | | | | | | ✔ | | | | ✔ | | 3 |
| Formato de salida | | | | ✔ | | | ✔ | ✔ | ✔ | ✔ | | | 5 |
| Restricciones | | | | ✔ | | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | 8 |
| Paso a paso (chain of thought) | | | | | ✔ | | | | | | ✔ | | 2 |
| Encadenamiento de prompts | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | 12 |
| Refinamiento iterativo | | | | | | | | | | | | | 0 |
| Autoverificación (self-reflection) | | | | | ✔ | | ✔ | ✔ | | | | | 3 |

**Técnicas distintas aplicadas:** 11 de las 12 del catálogo (la guía pide al menos 6).

**Lectura de la matriz:**
- **Encadenamiento de prompts:** está en todos los apartados, porque la mayoría de mis prompts fueron cortos («Siguiente paso: apartado N») y remitían a un prompt detallado que el asistente proponía.
- **Refinamiento iterativo:** no lo apliqué como prompt propio. Las correcciones las hizo el asistente tras mis verificaciones y quedaron en 12.2.

### 12.2 Errores de la IA detectados

| # | Apartado | Error | Cómo se detectó | Corrección |
|---|---|---|---|---|
| 1 | 3. Carga y validación | El código usaba `DataFrame.stack().between(1, 5)` para validar rangos. En pandas 3, `stack()` conserva los nulos y la validación fallaba aunque los datos estuvieran bien | Al ejecutar el cuaderno: `AssertionError` | Agregar `.dropna()` antes de `between()` |
| 2 | 4. Análisis univariado | Histogramas con bins de 0,25 que no coincidían con los pasos de las escalas (1/11 en PACS-R, 1/6 en BISS): mostraban huecos y picos falsos | Al revisar visualmente las Figuras 2 y 4 | Bins alineados con el paso de cada escala |
| 3 | 4. Análisis univariado | El ejemplo few-shot del prompt propuesto traía una cifra (mediana 3,25) antes de calcularla | Al contrastar con la salida: coincidió, pero pudo no hacerlo | Regla: los ejemplos few-shot se marcan como ilustrativos y toda cifra se toma de la salida |
| 4 | 5. Análisis bivariado | La regla de atípicos marcaba −1,33 como atípico, aunque está justo en el límite (−4/3), por la precisión de los decimales en la computadora | La lista de atípicos incluía un valor igual al límite | Tolerancia de 1e-9 en la comparación |
| 5 | 5. Análisis bivariado | La primera lectura de la Figura 5 («más exposición, más presión») no tenía en cuenta la composición por género | Autoverificación: Kruskal-Wallis no significativo y tabla de género por exposición | La interpretación se reescribió señalando el género como variable de confusión |
| 6 | 6. Visualización | El eje y de la Figura 9 (4,83–5,17) exageraba una diferencia de 0,18 puntos | Revisión visual de la figura | Eje fijado en 4,5–5,5 |

### 12.3 Reflexión final

> *Borrador redactado con Claude a partir de mi prompt 12.1, basado en los hechos de esta bitácora. Lo revisé antes de entregarlo.*

Usar Claude en todo el proyecto me mostró que la IA acelera mucho el código, las gráficas y la redacción, pero que su valor depende de verificar lo que entrega. Los errores más importantes no fueron de sintaxis, sino de interpretación:
- la primera lectura de la Figura 5 sugería que más exposición daba más presión, y solo la autoverificación (Kruskal-Wallis y la tabla por género) mostró que la diferencia se confundía con el género;
- el eje de la Figura 9 exageraba un cambio de 0,18 puntos;
- los histogramas mostraban huecos que no existían en los datos.

Aprendí que un prompt corto como «Siguiente paso: apartado 5» funcionó porque se encadenaba a un prompt detallado, con rol, restricciones y autoverificación: la técnica estaba en el contexto, no en la longitud. También vi que pedir «no inventes cifras» no basta: hay que construir una tabla de evidencias que conecte cada número con una salida. Mi principal límite fue escribir pocos prompts propios y apoyarme en los que me proponía el asistente. La próxima vez redactaría yo los prompts completos y avanzaría por pasos más pequeños, para entender mejor cada decisión.

### 12.4 Declaración de uso responsable

Declaro que:

1. **Asistente utilizado:** usé Claude (Anthropic, modelo Claude Opus 5.5), desde Claude Code en VS Code, como apoyo en los 11 apartados del proyecto. Lo cité en APA 7 en las referencias del informe.
2. **Registro:** los prompts registrados en esta bitácora son los textos literales que envié. Cuando un prompt fue corto y remitía a una propuesta del asistente, lo indiqué en «Contexto del encadenamiento».
3. **Datos compartidos:** no compartí datos personales, sensibles ni con restricciones de distribución. Pritchard y Engeln son datasets públicos y anonimizados (CC BY 4.0). Del DANE solo se usaron indicadores agregados, y sus microdatos no se publican.
4. **Verificación:**
   - el código se ejecutó completo, de principio a fin;
   - cada cifra del informe se puede ver en una salida del cuaderno (tabla de evidencias 6.1);
   - las funciones se contrastaron con la documentación oficial;
   - cada referencia bibliográfica se buscó en internet y se confirmó con su DOI o URL.
5. **Errores de la IA:** los que detecté están documentados en la sección 12.2, con su corrección.
6. **Responsabilidad:** soy responsable de las decisiones, el código, las cifras y las conclusiones que entrego, y puedo explicarlas en la sustentación.
