# Sustentación EV09: guion y preguntas de preparación

**Duración:** 8 a 10 minutos.

**Diapositivas:** 8, publicadas como presentación de Claude (se puede descargar en PPTX o PDF).

**Respaldo:** si algo falla, se presenta recorriendo [`reports/analytical_report.md`](../reports/analytical_report.md).

## Guion

| # | Diapositiva | Tiempo | Idea central |
|---|---|---|---|
| 1 | Portada | 0,5 min | Tema y orden de la presentación |
| 2 | El problema y la pregunta | 1 min | Tres dimensiones (exposición, comparación y percepción) y 5 subpreguntas; análisis descriptivo, con causalidad solo en el experimento |
| 3 | Los datos y su preparación | 1,5 min | Pritchard, Engeln y DANE; las correcciones de la escala de comparación y del BISS; sin imputar faltantes; validación con `assert` |
| 4 | Visualización clave 1 (Figura 6) | 1,5 min | Correlación con el tiempo de uso: ρ ≈ 0,1. Con la comparación: ρ ≈ 0,6. El género confunde la Figura 5 |
| 5 | Visualización clave 2 (Figura 9) | 1,5 min | Instagram frente al control: −0,30 (p = 0,0009); −0,42 en quienes se comparan más; efecto pequeño |
| 6 | Respuesta y recomendaciones | 1,5 min | Lo que importa es la comparación; recomendaciones de prevención, tamizaje y enfoque de género |
| 7 | Limitaciones y próximos pasos | 1 min | Moda y maquillaje sin medir, cobertura, diseño, tamaño; aplicar la encuesta propia |
| 8 | Ejemplo de la bitácora | 1,5 min | Prompt inicial → autoverificación → la Figura 5 se reinterpretó por el género |

Cada diapositiva tiene el guion completo en las notas del orador.

## Preguntas probables del instructor

| # | Pregunta | Respuesta corta | Evidencia en `analytical_report.ipynb` |
|---|---|---|---|
| 1 | ¿Por qué usaste Spearman y no Pearson? | `instagram_time_code` es ordinal y sus intervalos tienen anchos distintos (15 min frente a 1 h). Las escalas son promedios de ítems ordinales. Spearman trabaja con rangos y no supone relación lineal ni normalidad | 5.2 |
| 2 | ¿Qué significa p = 0,0009 en Instagram frente al control? | Si Instagram no bajara la satisfacción más que el control, la probabilidad de observar una diferencia igual o mayor sería de 0,09 %. Como es menor que 0,05, se rechaza H₀ | 5.3, tabla `pruebas_sp4` |
| 3 | ¿De dónde sale −0,30? | Es la diferencia entre el cambio medio de Instagram (−0,18) y el del control (+0,12): `x.mean() - y.mean()` en la tabla de pruebas | 5.3 y 6.1 |
| 4 | ¿Por qué la prueba es unilateral (`alternative="less"`)? | Porque la hipótesis tiene dirección: Instagram **baja** más la satisfacción. Como contraste se repitió con la prueba t de Welch, y las dos dan p < 0,001 | 5.3 |
| 5 | ¿Cómo sabes que el género confunde la exposición? | `crosstab(..., normalize="index")`: el grupo alto es 78,6 % mujeres y el bajo, 49,6 %. Con `pivot_table`, la mediana de la presión en las mujeres es 4,00 en los tres grupos | 5.1 |
| 6 | ¿Por qué el grupo de exposición alta tiene solo 42 personas? | `pd.cut` con `bins=[0, 2, 4, 12]` sobre el código de tiempo: alta = 3 h o más diarias, y pocos jóvenes usan Instagram tanto (11,3 %). Por eso sus resultados se leen con cautela | 4.3 |
| 7 | ¿Qué hace `pct_cumple`? | Devuelve una función que calcula el % de valores **no nulos** que cumplen una condición. Se usa dentro de `agg()` para cada indicador | 5.1 |
| 8 | ¿Por qué no imputaste los faltantes? | Son preguntas condicionadas o faltan por diseño (el grupo de control no hizo la tarea en redes). Imputarlos inventaría respuestas, así que cada análisis informa su n | 3.5 |
| 9 | ¿Cómo trataste los valores atípicos? | Con la regla de 1,5 RIC, y una tolerancia de 1e-9 para el límite exacto (−4/3). Se compararon las medias con y sin ellos: la de Instagram pasa de −0,18 a −0,08, pero la mediana (−0,17) y Mann-Whitney no dependen de ellos. Se conservaron porque son respuestas válidas | 4.4 y 5.3 |
| 10 | ¿Por qué los histogramas tienen bins de 2/11 y 1/6? | PACS-R es el promedio de 11 ítems y avanza en pasos de 1/11; BISS promedia 6 ítems y avanza en pasos de 1/6. Con bins de 0,25 salían huecos falsos | 4.4 |
| 11 | ¿Por qué Wilcoxon descarta los cambios iguales a 0? | La prueba de rangos con signo compara los cambios positivos con los negativos, y un cambio de 0 no tiene signo. Por eso se filtra con `cambio[cambio != 0]` | 5.3 |
| 12 | ¿Cómo verificaste lo que generó la IA? | Ejecuté el cuaderno completo; comparé cada cifra con la tabla de evidencias (6.1); comprobé las funciones en la documentación de pandas, SciPy y Matplotlib; y busqué en internet cada referencia y su DOI. Los errores detectados están en la sección 12.2 de `prompts.md` | 6.1 y `prompts.md` |
