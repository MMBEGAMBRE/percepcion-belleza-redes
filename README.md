# Percepción de la belleza e influencia de las redes sociales

Proyecto de ciencia de datos con Python y Pandas.

**Aprendiz:** Maileth Begambre · Tecnólogo en Análisis y Desarrollo de Software (ADSO), SENA

| Evidencia | Contenido | Archivos |
|---|---|---|
| EV06: diagnóstico de calidad de datos | Carga, inspección, faltantes, tipos e inconsistencias, sin modificar datos | `notebooks/data_quality.ipynb`, `reports/data_quality.md` |
| **EV07: preparación, limpieza y estructuración** | Limpieza con pipelines, indicadores, combinación y datasets procesados | `notebooks/data_preparation.ipynb`, `data/processed/` |

## Descripción y propósito

El proyecto estudia la relación entre la exposición a contenido de belleza en redes sociales, la comparación de la apariencia física y los cambios que jóvenes de 18 a 25 años reportan en su percepción de la belleza y en sus preferencias de moda o maquillaje. Da continuidad a las evidencias EV02 (pregunta y variables), EV03 (fuentes de datos) y EV06 (diagnóstico de calidad).

En la EV07 se aplicaron a los datos del proyecto las técnicas de las lecciones 2, 3 y 4 del material *Preparar y estructurar datos con Python*:
- limpieza y estandarización;
- filtrado, ordenamiento y agrupación;
- combinación y estructuración.

## Pregunta analítica

> ¿Qué relación existe entre la frecuencia de exposición a contenido de belleza en redes sociales, la comparación de la apariencia con otras personas y los cambios que reportan los jóvenes de 18 a 25 años en su percepción de la belleza y sus preferencias de moda o maquillaje?

El análisis separa tres dimensiones (**exposición**, **comparación** y **resultado percibido**), es descriptivo y exploratorio, y no afirma causalidad, salvo en el experimento de Engeln.

## Fuentes de datos

| Dataset | Fuente | Formato | Filas × columnas | ¿En GitHub? | Papel en el proyecto |
|---|---|---|---|---|---|
| Pritchard (2021), *Social Media and Body Image* | [Mendeley Data](https://doi.org/10.17632/49v6fx7ssg.1), CC BY 4.0 | `.sav` | 404 × 246 | ✅ `data/raw/` | Encuesta: tiempo en Instagram, comparación de apariencia (PACS-R), presión de los medios e imagen corporal |
| Engeln et al. (2020), *Instagram vs. Facebook* | [Mendeley Data](https://doi.org/10.17632/w6hwvkc7b7.1), CC BY 4.0 | `.sav` | 308 × 70 | ✅ `data/raw/` | Experimento: 7 minutos de Instagram, Facebook o un juego; satisfacción con la apariencia (BISS) antes y después |
| DANE ENTIC Hogares 2024 | [Microdatos DANE](https://microdatos.dane.gov.co/index.php/catalog/909) | CSV `;` | 148.700 × 377 | ❌ (ver abajo) | Contexto colombiano: uso de redes sociales de los jóvenes |
| Encuesta propia | Instrumento propio | CSV | — | ❌ aún no aplicada | Fuente principal prevista. Diseño en [`data/diccionario_datos.md`](data/diccionario_datos.md) |

Las citas, licencias y hashes SHA-256 de cada archivo están en [`data/raw/README.md`](data/raw/README.md).

**¿Por qué el DANE no está en el repositorio?** Su CSV pesa unos 110 MB (GitHub no acepta archivos de más de 100 MB) y la ficha del catálogo no declara una licencia abierta. Por la misma razón tampoco se publican los microdatos del DANE ya procesados (`dane_clean.parquet`, `dane_youth.parquet`); sí se publican sus **indicadores agregados**. Los cuadernos funcionan sin el CSV: si no lo encuentran, omiten esas celdas y lo indican.

## Estructura del repositorio

```text
percepcion-belleza-redes/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/                        ← datasets originales, sin modificar
│   │   ├── README.md               ← fuentes, licencias e instrucciones del DANE
│   │   ├── pritchard_2021_social_media_body_image.sav
│   │   ├── engeln_2020_instagram_facebook.sav
│   │   └── dane/                   ← (ignorada por Git) CSV del DANE
│   ├── processed/                  ← datasets limpios y estructurados (EV07)
│   ├── diccionarios/               ← código → etiqueta originales (EV06)
│   ├── diccionario_datos.md        ← diseño de la encuesta propia
│   └── plantilla_encuesta.csv
├── notebooks/
│   ├── 00_entorno.ipynb            ← comprobación del entorno
│   ├── data_quality.ipynb          ← diagnóstico de calidad (EV06)
│   └── data_preparation.ipynb      ← limpieza, análisis y estructuración (EV07)
└── reports/
    ├── data_quality.md             ← informe técnico del diagnóstico (EV06)
    ├── tabla_estructural.csv
    └── tabla_calidad.csv
```

En la EV07, `diagnostico_calidad.ipynb` e `informe_diagnostico.md` se renombraron a `data_quality.ipynb` y `data_quality.md` (con `git mv`, que conserva su historial) para seguir la estructura en inglés de la guía.

## Cómo ejecutar

Requisitos: **Python 3.12 o superior** y **Git**. Comandos para Windows PowerShell.

1. Clonar el repositorio y entrar a la carpeta:

   ```powershell
   git clone https://github.com/MMBEGAMBRE/percepcion-belleza-redes.git
   cd percepcion-belleza-redes
   ```

2. Crear y activar el entorno virtual, e instalar las dependencias:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

   Si PowerShell bloquea la activación, ejecuta una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

3. *(Opcional)* Descargar el DANE siguiendo [`data/raw/README.md`](data/raw/README.md) y dejar el CSV en `data/raw/dane/`.

4. Ejecutar los cuadernos en orden: `00_entorno.ipynb`, `data_quality.ipynb` y `data_preparation.ipynb`.
   - **JupyterLab:** `jupyter lab`, abrir el cuaderno y usar **Kernel → Restart Kernel and Run All Cells**.
   - **VS Code:** elegir el kernel `.venv` y usar **Run All**.
   - **Sin abrir Jupyter:**

     ```powershell
     python -m jupyter execute --inplace notebooks/data_preparation.ipynb
     ```

`data_preparation.ipynb` tarda menos de un minuto y regenera todos los archivos de `data/processed/`.

### Dependencias principales

| Paquete | Para qué |
|---|---|
| `pandas` | Limpieza, filtrado, agrupación y combinación |
| `pyreadstat` | Lectura de los archivos SPSS `.sav` y de sus etiquetas |
| `pyarrow` | Lectura y escritura de archivos Parquet |
| `openpyxl` | Lectura del diccionario oficial del DANE (`.xlsx`) |
| `jupyterlab` | Ejecución de los cuadernos |

## Transformaciones realizadas (EV07)

### Lección 2: limpieza y estandarización

Cada dataset pasa por un pipeline con `pipe()` de funciones reutilizables. `anotar()` registra el estado después de cada paso (`cleaning_log.csv`), y una función de validación con `assert` comprueba el resultado.

| Problema del diagnóstico | Transformación | Validación |
|---|---|---|
| Pritchard: 6.041 respuestas abiertas vacías (`""`) que `isna()` no contaba | `limpiar_texto()`: quita espacios sobrantes y convierte `""` en nulo | 0 textos vacíos; los nulos pasan de 3.130 a 9.164 |
| Pritchard: el `id` 10720 está en 2 filas con respuestas distintas | `participant_id` propio (`P001`…) y marca `original_id_repeated`; no se elimina ninguna fila | Clave única; 2 filas marcadas |
| Pritchard: `Q65` (comparación) tiene datos 0-4 y etiquetas 1-5 | Se demostró que `PACSR` es el promedio de 11 ítems con valores 0-4 (escala PACS-R): los datos son correctos y **las etiquetas se corrigieron** (`0 = Never` … `4 = Always`). Igual con `Q64` y los ítems del EAT-26 | `PACSR`, `BodySurv` y `Eat_26` se reproducen con error 0 |
| Engeln: no se sabía cómo se calculó `BISSTotal` y las etiquetas BISS estaban desordenadas | Se encontró la fórmula: invierte los ítems 2, 4 y 6 con `9 − x`, cuando debe ser `10 − x`. Se calcularon `biss_pre`/`biss_post` corregidos y se ordenaron las etiquetas | `biss` = total de los autores + 0,5 en todas las filas |
| Códigos guardados como `float64` | Conversión a `Int8` nullable | Pritchard: de 221 a 20 columnas `float64`; memoria de 1,15 a 0,69 MB |
| Columnas redundantes (`filter_$`, `GenderRE`) y nombres con símbolos | Se eliminan; nombres en minúscula con `_` (`Q15_1.0` → `q15_1_0`) | Nombres únicos |
| DANE: factor de expansión con coma decimal y códigos sin ceros iniciales | Factor numérico; códigos DIVIPOLA de 2 y 5 dígitos (`5` → `05`); códigos de respuesta a categorías con etiqueta | Suma del factor: 52.933.447; cada municipio dentro de su departamento |
| Etiquetas con tabuladores (`'\t1-2 times'`) | Diccionario de códigos limpio y corregido (`codebook_clean.csv`) | Todo código usado en el análisis tiene etiqueta |

**Faltantes:** no se imputó ninguno. Son preguntas condicionadas (Twitter, Snapchat), el diseño del experimento (el grupo control no hizo la tarea) o saltos del cuestionario del DANE (menores de 5 años, personas sin internet). Cada indicador se calcula sobre quienes debían responder.

### Lección 3: filtrado, ordenamiento y agrupación

- **Población:** jóvenes de 18 a 25 años, filtrados con `between()`: 392 en Pritchard, 307 en Engeln y 17.048 en el DANE.
- **Categorías con `pd.cut()`:**
  - exposición a Instagram: baja (< 30 min), media (1-3 h) y alta (≥ 3 h);
  - nivel de comparación: baja, media y alta.
- **Técnicas:** `query()`, `isin()`, `sort_values()`, `nlargest()`, `groupby()` + `agg()`, `crosstab()` y `pivot_table()`.
- **Ponderación:** los porcentajes del DANE se ponderan con el factor de expansión.

| Indicador | Resultado |
|---|---|
| I1 % con comparación alta, por exposición baja / media / alta (Pritchard) | 46,1 % / 46,4 % / 55,0 % |
| I2 % con presión alta de los medios, por exposición | 32,5 % / 41,1 % / 51,2 % |
| I3 % que interioriza el ideal delgado, por exposición | 26,1 % / 27,2 % / 52,6 % |
| I4 % que edita sus fotos, por exposición | 64,2 % / 66,7 % / 84,6 % |
| I5 Cambio en la satisfacción con la apariencia tras 7 min, Instagram / Facebook / control (Engeln) | −0,18 / −0,03 / +0,12 |
| I6 % con comparación alta durante la tarea, Facebook / Instagram | 20,2 % / 25,5 % |
| I7 % de jóvenes colombianos que usan redes sociales (DANE) | 89,1 % |
| I8 % de usuarios de redes que las usan para entretenimiento o influenciadores | 84,5 % |
| I9 % de usuarios de redes que crean contenido propio | 32,2 % |

**Lectura:** la exposición a redes es casi universal entre los jóvenes colombianos. En Pritchard, la **comparación** se relaciona con la presión de los medios, la interiorización del ideal delgado y la vigilancia corporal (Spearman ≈ 0,6) mucho más que el tiempo de uso (≈ 0,1). En el experimento de Engeln, Instagram baja la satisfacción con la apariencia, sobre todo en quienes más se comparan (−0,42). El género modifica los patrones: el grupo de exposición alta es casi todo femenino.

### Lección 4: combinación y estructuración

- **Sin uniones entre datasets:** Pritchard, Engeln y el DANE son muestras distintas, sin una clave en común, así que **no se unen sus filas**, porque sería una combinación artificial.
- **`merge()` validados:** solo donde hay una relación real, siempre con `validate` e `indicator=True` y comprobando las filas antes y después:
  - códigos → etiquetas del diccionario (`m:1`);
  - departamentos del DANE → nombres DIVIPOLA (`1:1` y `m:1`).
- **`melt()`:** pasa las mediciones *pre*/*post* de Engeln a formato largo; `pivot()` comprueba que se reconstruyen.
- **`concat()`:** apila los indicadores de los tres datasets en una tabla común (`project_indicators.csv`).
- **Validaciones de integridad:** claves únicas, rangos de las escalas, población de 18 a 25 años y coherencia entre variables.

## Archivos generados en `data/processed/`

| Archivo | Contenido | En GitHub |
|---|---|---|
| `cleaning_log.csv` | Filas, nulos, textos vacíos, tipos y memoria en cada paso de limpieza | Sí |
| `codebook_clean.csv` | Diccionario de códigos limpio y corregido de Pritchard y Engeln | Sí |
| `codebook_corrections.csv` | Etiquetas corregidas y evidencia de cada corrección | Sí |
| `pritchard_clean.parquet` | Pritchard limpio completo (404 × 246) | Sí |
| `engeln_clean.parquet` | Engeln limpio completo con BISS corregido (308 × 74) | Sí |
| `pritchard_analysis.csv` / `.parquet` | Tabla de análisis: 392 personas de 18 a 25 años, 22 variables con nombre en inglés y etiquetas | Sí |
| `engeln_analysis.csv` / `.parquet` | Tabla de análisis: 307 participantes, una fila por persona | Sí |
| `engeln_long.csv` | Mediciones *pre*/*post* en formato largo (1.842 filas) | Sí |
| `dane_youth_indicators.csv` | Indicadores ponderados del DANE: total, por sexo y por zona | Sí |
| `dane_department_indicators.csv` | Indicadores ponderados por departamento, con nombre DIVIPOLA | Sí |
| `project_indicators.csv` | Indicadores I1 a I9 de los tres datasets en formato largo | Sí |
| `quality_comparison.csv` | Calidad de cada dataset: original, limpio y estructurado | Sí |
| `dane_clean.parquet`, `dane_youth.parquet` | Microdatos del DANE procesados | No (licencia) |

## Limitaciones

- Ningún dataset mide preferencias de moda o maquillaje, ni representa a jóvenes de Medellín (solo 186 en la muestra del DANE).
- Pritchard y Engeln son universitarios de EE. UU.; el grupo de exposición alta de Pritchard es pequeño (42 personas).
- Los ítems `q23` de Pritchard no se pudieron verificar con ningún puntaje y no se usan.
- El siguiente paso es aplicar la encuesta propia y procesarla con las mismas funciones de `data_preparation.ipynb`.

## Metodología y versiones

Se siguió la metodología de las guías del programa: **código → salida → interpretación** en cada paso. Instacart solo fue la referencia de método; sus datos no se usan en este proyecto. Ramas: `main`, `develop` y ramas de trabajo (`feat/*` en la EV06 y `feature/project-data-preparation` en la EV07).

| Tag | Contenido |
|---|---|
| v0.1 a v0.4 | Estructura, entorno virtual, dependencias, JupyterLab y `00_entorno.ipynb` |
| v0.5 a v0.8 | Datasets, inspección, diagnóstico de calidad e informe |
| v1.0 | Entrega de la EV06 (`develop` integrado en `main`) |

Commits de la EV07, en la rama `feature/project-data-preparation`:

| Avance | Commit |
|---|---|
| Limpieza | `feat: limpiar y estandarizar los datos del proyecto` |
| Análisis | `feat: implementar el filtrado y la agrupación de datos` |
| Estructuración | `feat: preparar y validar los datasets procesados` |
| Documentación | `docs: actualizar el README del proyecto` |
