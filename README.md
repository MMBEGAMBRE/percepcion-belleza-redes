# Percepción de la belleza e influencia de las redes sociales

Proyecto de ciencia de datos con Python, Pandas, Matplotlib y seaborn.

**Aprendiz:** Maileth Begambre · **Ficha:** 3223873 · Tecnólogo en Análisis y Desarrollo de Software (ADSO), SENA

| Evidencia | Contenido | Archivos |
|---|---|---|
| EV06: diagnóstico de calidad de datos | Carga, inspección, faltantes, tipos e inconsistencias | `notebooks/data_quality.ipynb`, `reports/data_quality.md` |
| EV07: preparación, limpieza y estructuración | Limpieza con pipelines, indicadores y datasets procesados | `notebooks/data_preparation.ipynb`, `data/processed/` |
| **EV09: informe analítico con apoyo de IA** | Análisis univariado y bivariado, pruebas de hipótesis, 10 figuras, informe y bitácora de prompts | `notebooks/analytical_report.ipynb`, `reports/analytical_report.md` / `.pdf`, `reports/figures/`, [`prompts.md`](prompts.md) |

## Descripción y pregunta analítica

El proyecto estudia la relación entre tres dimensiones en jóvenes de 18 a 25 años:
- la **exposición** a contenido de belleza en redes sociales;
- la **comparación** de la apariencia con otras personas;
- la **percepción** de la belleza y de la propia apariencia.

> **Pregunta analítica:** ¿Qué relación existe entre la frecuencia de exposición a contenido de belleza en redes sociales, la comparación de la apariencia con otras personas y los cambios que reportan los jóvenes de 18 a 25 años en su percepción de la belleza y sus preferencias de moda o maquillaje?

El análisis es descriptivo y exploratorio. Solo afirma causalidad en el experimento de Engeln, donde la asignación fue aleatoria. Se divide en 5 subpreguntas: uso y comparación, efecto de la exposición, tiempo frente a comparación, experimento y contexto colombiano.

## Resultados (EV09)

**Respuesta corta:** la **comparación** de la apariencia pesa mucho más que el **tiempo** que se pasa en redes.

- **Tiempo de uso:** casi no se relaciona con la presión de los medios ni con la imagen corporal (ρ de Spearman entre 0,07 y 0,11).
- **Comparación:** se relaciona de forma moderada con todas esas dimensiones (ρ entre 0,56 y 0,62; p < 0,001).
- **Experimento de Engeln:** 7 minutos en Instagram bajaron la satisfacción con la apariencia frente a un juego de control (−0,30 puntos en una escala de 1 a 9; Mann-Whitney p = 0,0009). El efecto es pequeño y mayor en quienes más se compararon (−0,42).
- **Género:** las diferencias por nivel de exposición se confunden con el género. El grupo que más usa Instagram es 78,6 % mujeres.
- **Colombia:** el 89,1 % de los jóvenes de 18 a 25 años usa redes sociales (DANE, ENTIC 2024).

| Comparación frente a tiempo de uso | Experimento: antes y después |
|---|---|
| ![Correlaciones](reports/figures/correlation_heatmap.png) | ![Satisfacción antes y después](reports/figures/biss_before_after_by_condition.png) |
| La fila del tiempo en Instagram es casi gris (sin relación); la de la comparación es azul (relación moderada). | Solo en Instagram baja la satisfacción con la apariencia; en el juego de control sube. |

**Recomendaciones principales:**
- centrar la prevención en la comparación social, no solo en limitar el tiempo de pantalla;
- identificar con un tamizaje breve a quienes se comparan mucho;
- aplicar un enfoque de género.

**Limitación central:** ningún dataset mide preferencias de moda o maquillaje. El siguiente paso es aplicar la encuesta propia.

Informe completo: [`reports/analytical_report.md`](reports/analytical_report.md) ([PDF](reports/analytical_report.pdf)).

## Uso de inteligencia artificial

Se usó **Claude** (Anthropic, modelo Claude Opus 5.5), desde Claude Code en VS Code, en los 11 apartados del proyecto. Cada prompt está registrado en la **bitácora [`prompts.md`](prompts.md)** con estos campos:
- la técnica aplicada;
- el texto literal;
- la evidencia;
- la verificación.

La bitácora también incluye los errores de la IA que se detectaron y corrigieron. Toda cifra del informe se puede ver en una salida del cuaderno.

## Fuentes de datos

| Dataset | Fuente | Formato | Filas × columnas | ¿En GitHub? | Papel en el proyecto |
|---|---|---|---|---|---|
| Pritchard (2021), *Social Media and Body Image* | [Mendeley Data](https://doi.org/10.17632/49v6fx7ssg.1), CC BY 4.0 | `.sav` | 404 × 246 | ✅ `data/raw/` | Encuesta: uso de Instagram, comparación de la apariencia, interiorización e imagen corporal |
| Engeln et al. (2020), *Instagram vs. Facebook* | [Mendeley Data](https://doi.org/10.17632/w6hwvkc7b7.1), CC BY 4.0 | `.sav` | 308 × 70 | ✅ `data/raw/` | Experimento: 7 minutos en Instagram, Facebook o un juego; satisfacción con la apariencia antes y después |
| DANE ENTIC Hogares 2024 | [Microdatos DANE](https://microdatos.dane.gov.co/index.php/catalog/909) | CSV `;` | 148.700 × 377 | ❌ | Contexto colombiano: uso de redes de los jóvenes |
| Encuesta propia | Instrumento propio | CSV | — | ❌ aún no aplicada | Diseño en [`data/diccionario_datos.md`](data/diccionario_datos.md) |

**¿Por qué el DANE no está en el repositorio?** El CSV pesa unos 110 MB, más que el límite de GitHub, y su ficha no declara una licencia abierta. Por eso solo se publican sus **indicadores agregados**. Las citas, las licencias y los hashes de cada archivo están en [`data/raw/README.md`](data/raw/README.md).

El diccionario de datos de las tablas de análisis está en [`reports/data_dictionary.md`](reports/data_dictionary.md).

## Estructura del repositorio

```text
percepcion-belleza-redes/
├── README.md
├── prompts.md                      ← bitácora de prompts (EV09)
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/                        ← datasets originales, sin modificar (+ README con fuentes)
│   ├── processed/                  ← datasets limpios y estructurados (EV07)
│   ├── diccionarios/               ← código → etiqueta originales (EV06)
│   ├── diccionario_datos.md        ← diseño de la encuesta propia
│   └── plantilla_encuesta.csv
├── notebooks/
│   ├── 00_entorno.ipynb            ← comprobación del entorno
│   ├── data_quality.ipynb          ← diagnóstico de calidad (EV06)
│   ├── data_preparation.ipynb      ← limpieza y estructuración (EV07)
│   └── analytical_report.ipynb     ← análisis, hallazgos y recomendaciones (EV09)
├── reports/
│   ├── data_quality.md             ← informe del diagnóstico (EV06)
│   ├── data_dictionary.md          ← diccionario de datos (EV09)
│   ├── analytical_report.md        ← informe analítico (EV09)
│   ├── analytical_report.pdf
│   └── figures/                    ← 10 figuras del informe (EV09)
└── scripts/
    └── build_report_pdf.py         ← exporta el informe a PDF
```

## Cómo reproducir el análisis

Requisitos: **Python 3.12 o superior** y **Git**. Los comandos son para Windows PowerShell.

1. **Clonar el repositorio y crear el entorno:**

   ```powershell
   git clone https://github.com/MMBEGAMBRE/percepcion-belleza-redes.git
   cd percepcion-belleza-redes
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

2. **Ejecutar el análisis de la EV09:** usa solo los datos procesados de `data/processed/`, así que no hace falta el DANE ni volver a correr la EV07.

   ```powershell
   python -m nbconvert --to notebook --execute --inplace notebooks/analytical_report.ipynb
   ```

   También se puede abrir en **VS Code** (kernel `.venv` → **Run All**) o en **JupyterLab** (`jupyter lab` → **Kernel → Restart Kernel and Run All Cells**). Tarda menos de un minuto y regenera las 10 figuras de `reports/figures/`.

3. **Regenerar el PDF del informe:** necesita Microsoft Edge o Google Chrome.

   ```powershell
   python scripts/build_report_pdf.py
   ```

4. *(Opcional)* **Volver a correr la EV06 y la EV07:** ejecutar `data_quality.ipynb` y `data_preparation.ipynb`. Para el DANE, seguir [`data/raw/README.md`](data/raw/README.md).

**Si Windows bloquea la ejecución** (`WinError 4551` o `DLL load failed … Control de aplicaciones`), es **Smart App Control** de Windows 11, que bloquea binarios sin firma.
- **`jupyter execute`:** el bloqueado es el lanzador `jupyter-execute.exe`. El comando del paso 2 (`python -m nbconvert …`) lo evita y funciona.
- **`pyreadstat`:** también queda bloqueado, así que la EV06 y la EV07, que leen `.sav`, deben correrse en otro equipo, en GitHub Codespaces o en Google Colab.
- **No hace falta desactivar Smart App Control.**

El diagnóstico completo está en el apartado 11 de [`prompts.md`](prompts.md).

### Dependencias principales

| Paquete | Para qué |
|---|---|
| `pandas` | Carga, limpieza, agrupación y tablas dinámicas |
| `matplotlib`, `seaborn` | Figuras del informe |
| `scipy` | Correlación de Spearman y pruebas de hipótesis |
| `pyarrow` | Lectura y escritura de Parquet |
| `pyreadstat` | Lectura de los `.sav` (EV06 y EV07) |
| `nbconvert`, `jupyterlab` | Ejecución de los cuadernos |
| `markdown` | Exportación del informe a PDF |

## Evidencias anteriores (resumen)

### EV06: diagnóstico de calidad

El diagnóstico encontró problemas de significado más que de cantidad:
- en Pritchard, la escala de comparación tenía datos de 0 a 4 con etiquetas de 1 a 5;
- en Engeln, la escala de satisfacción (BISS) tenía etiquetas desordenadas y un total sin fórmula documentada.

Informe: [`reports/data_quality.md`](reports/data_quality.md).

### EV07: preparación, limpieza y estructuración

- **Limpieza:** se usaron pipelines con `pipe()` y validaciones con `assert`. Los textos vacíos pasaron a ser nulos, y se crearon identificadores propios y tipos `Int8`.
- **Escalas corregidas:**
  - se comprobó que `PACSR` es el promedio de 11 ítems de 0 a 4 y se corrigieron sus etiquetas;
  - se encontró que el BISS de los autores invierte los ítems con `9 − x`, en vez de `10 − x`, y se recalculó.
- **Sin imputar faltantes:** cada indicador se calcula sobre quienes debían responder.
- **Población y grupos:**
  - se filtró la población de 18 a 25 años: 392 personas en Pritchard, 307 en Engeln y 17.048 en el DANE;
  - se crearon grupos de exposición y de comparación con `pd.cut()`.
- **Indicadores:** se calcularon los indicadores I1 a I9; los del DANE están ponderados con el factor de expansión.
- **Sin uniones entre datasets**, porque son muestras distintas. Los `merge()` validados solo se usaron para códigos → etiquetas y DIVIPOLA. Además, `melt()`/`pivot()` sirvieron para pasar de *pre/post* a formato largo y volver, y `concat()` apila los indicadores.

## Limitaciones

- **Variables faltantes:** no se miden preferencias de moda o maquillaje ni el tipo de contenido que se ve.
- **Cobertura y diseño:**
  - Pritchard y Engeln son universitarios de EE. UU.;
  - Engeln solo incluye mujeres;
  - Pritchard es transversal, así que muestra correlaciones y no causas;
  - Engeln mide un efecto de 7 minutos.
- **Tamaño de los grupos:** el grupo de exposición alta de Pritchard es pequeño (42 personas).
- **Instrumentos y variables:** la ficha de Pritchard no nombra sus instrumentos, y la variable `physical_attractiveness` no está documentada.

## Metodología y versiones

Se siguió la metodología de las guías: **código → salida → interpretación**. Las ramas son `main`, `develop` y las ramas de trabajo: `feat/*` (EV06), `feature/project-data-preparation` (EV07) y `feature/analytical-report` (EV09).

| Tag | Contenido |
|---|---|
| v0.1 a v0.8 | Estructura, entorno, datasets, diagnóstico e informe (EV06) |
| v1.0 | Entrega de la EV06 |
| **v1.0.0** | **Versión final del proyecto (EV09)** |

Commits de la EV09, en la rama `feature/analytical-report`:

| Avance | Commit |
|---|---|
| Bitácora inicial | `docs: agregar la plantilla de la bitácora de prompts` |
| Diccionario y carga | `feat: agregar el diccionario de datos y cargar los datos procesados` |
| Análisis univariado | `feat: agregar el análisis univariado` |
| Análisis bivariado | `feat: agregar el análisis bivariado y por segmentos` |
| Figuras | `feat: exportar las figuras del informe` |
| Hallazgos | `feat: agregar los hallazgos y las recomendaciones` |
| Informe | `docs: agregar el informe analítico` |
| Depuración | `docs: registrar la depuración del entorno de ejecución` |
| README | `docs: actualizar el README con los resultados y las instrucciones` |
| Bitácora completa | `docs: completar la bitácora de prompts y la reflexión sobre la IA` |
