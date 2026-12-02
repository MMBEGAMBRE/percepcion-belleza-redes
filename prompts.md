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

> *Pendiente:* comparar un prompt zero-shot que pide calcular la media de una columna con una versión mejorada que agrega rol, contexto (nombres y tipos de las columnas), restricciones y formato de salida.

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

*Pendiente.*

## 3. Carga y validación

*Pendiente.*

## 4. Análisis univariado

*Pendiente.*

## 5. Análisis bivariado

*Pendiente.*

## 6. Visualización

*Pendiente.*

## 7. Hallazgos

*Pendiente.*

## 8. Informe analítico

*Pendiente.*

## 9. Versionamiento y documentación

*Pendiente.*

## 10. Sustentación

*Pendiente.*

## 11. Depuración

*Pendiente.* Se registran aquí los errores de código resueltos con ayuda de la IA.

---

## 12. Cierre

### 12.1 Matriz de técnicas por apartado

*Pendiente.*

### 12.2 Errores de la IA detectados

*Pendiente.*

### 12.3 Reflexión final

*Pendiente.*

### 12.4 Declaración de uso responsable

*Pendiente.*
