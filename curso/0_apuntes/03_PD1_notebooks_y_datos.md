# PD1: notebooks y datasets

[← Índice](../../README.md)

Carpeta: `curso/3_PD1/PD1_Materiales/`, extraída de `PD1 - Materiales-20261203.zip`. Cada notebook sirve de **plantilla** para una pregunta de la PC1.

| Notebook | Sirve para | Datos |
|---|---|---|
| `1_practica_optimizacion_regularizacion.ipynb` | PC1, pregunta 1 | Ninguno (función matemática) |
| `2_preprocesamiento_desercion.ipynb` | PC1, pregunta 2 | `universidad_desercion.csv` → genera `universidad_desercion_limpia.csv` |
| `3_ejemplos_clasificacion_regresion.ipynb` | PC1, pregunta 3 | `universidad_desercion_limpia.csv` + Advertising.csv (descargado de GitHub) |

---

## Notebook 1: Descenso de gradiente

El nombre dice "regularización", pero el notebook **solo trata descenso de gradiente**; no tiene Ridge ni Lasso. Usa numpy y matplotlib.

- **Función:** f(x,y) = x² + 2y² − 2xy + 2x − 8y + 10.
  - Gradiente: ∇f = [2x − 2y + 2, 4y − 2x − 8].
  - Mínimo en (2, 3), con f = 0.
- `descenso_gradiente(punto_inicial, alpha, n_iteraciones)` aplica `p = p − α·∇f` y guarda la trayectoria.
- Grafica las curvas de nivel con la trayectoria en flechas.
- **Resultados** (inicio en (−5, 10), 50 iteraciones):

| α | Punto final | f final | ¿Converge? |
|---|---|---|---|
| 0.1 | (1.964, 2.978) | 0.0007 | Sí |
| 0.3 | (2.000, 3.000) | 0.0000 | Sí, más rápido (aquí no diverge) |
| 0.01 | (0.337, 2.742) | 2.04 | No; con α bajo avanza muy lento |

---

## Notebook 2: Preprocesamiento (deserción universitaria)

Usa pandas, numpy, matplotlib y seaborn. No entrena ningún modelo.

1. **Análisis inicial:**
   - 20,000 filas × 11 columnas y 0 duplicados.
   - Nulos: `promedio_acumulado` 2% e `ingresos_familiares` 0.5%.
   - `colegio_procedencia` tiene 11,067 valores únicos.
   - `nivel_ingles` tiene 1,158 NaN y las categorías raras "Bilingue_*".
   - `region` tiene el valor basura "999XX".
2. **Preprocesamiento:**
   - Borrar las filas con nulos en las numéricas: quedan 19,503.
   - `nivel_ingles_agrupado`: las categorías Bilingue pasan a "Avanzado".
   - `trabaja_bin`: se recodifica {1, 2} a {0, 1}.
   - Borrar los NaN de `nivel_ingles` y filtrar las 5 regiones válidas: quedan **18,354**.
   - Quitar `id_estudiante` (identificador) y `colegio_procedencia` (cardinalidad alta).
   - `ingresos_familiares_log = np.log1p(...)`, por el sesgo a la derecha.
3. **EDA:**
   - Univariado: histogramas, boxplots y barras.
   - Bivariado: tasa de deserción por quintiles y por categoría. La tasa base es 15.1%, y **todas las variables quedan planas (14–16%)**, es decir, casi no discriminan.
   - Correlaciones: elimina `beca_descuento`. No lo justifica en el texto, pero su r con `cuota_mensual` es 0.9997.
4. Guarda `universidad_desercion_limpia.csv`.

Detalles a tener en cuenta:
- El CSV limpio **conserva** `nivel_ingles` y `trabaja` originales; no hay que usarlos junto a sus versiones transformadas.
- Hay edades no plausibles (mínimo 2; 1,312 filas con edad < 15) que **no se trataron**. En la PC1 hay que tratar este tipo de casos.

---

## Notebook 3: Clasificación y regresión

Sigue el flujo datos → X/y → split → modelo → fit → predict → evaluación.

### Ejemplo 1: Clasificación de la deserción (`LogisticRegression`)

- **X:** edad, promedio, cuota, `ingresos_familiares_log`, `trabaja_bin` + dummies de `region` y `nivel_ingles_agrupado` (`drop_first=True`). En total, 11 variables.
- **Split:** 80/20, `stratify=y`, `random_state=42`. Train 14,683 y test 3,671.
- **Resultados:**
  - Accuracy **0.849**; Precision, Recall y F1 = **0**.
  - Matriz de confusión: TN = 3116, FN = 555, TP = FP = 0.
  - El modelo predice siempre "No deserta".
- **Lección:** con clases desbalanceadas, la accuracy engaña, porque sale igual a la proporción de la clase mayoritaria. Hay que mirar recall y F1.
- El markdown dice 19,503 filas, pero en realidad son 18,354.

**Métricas de clasificación** (explicadas en este notebook):

| Métrica | Fórmula |
|---|---|
| Accuracy | (TP + TN) / total |
| Precision | TP / (TP + FP) |
| Recall | TP / (TP + FN) |
| F1 | 2·P·R / (P + R) |

### Ejemplo 2: Regresión de ventas (`LinearRegression`, Advertising)

- **Variables:** X = TV, Radio, Newspaper; y = Sales. 200 filas, split 80/20.
- **Coeficientes:** TV 0.0447, Radio 0.1892, Newspaper 0.0028; intercepto 2.979.
- **Métricas:** MSE **3.174** y R² **0.899**.

---

## Diccionario de datos

### `empleo_informalidad_peru.csv` (PC1): 15,060 × 16

Hay dos copias (`pc1/` y `curso/3_PD1/PD1_Materiales/`) y son idénticas.

- **Objetivos:**
  - `empleo_formal`: 0 = 10,397 y 1 = 4,663, es decir, **31% formal**.
  - `ingreso_laboral`, para la regresión.

| Columna | Tipo | Nulos | Problemas detectados |
|---|---|---|---|
| id_persona | int | 0 | Solo 15,000 únicos: **60 filas duplicadas** |
| ubigeo | int | 0 | Código geográfico; en realidad es **categórico** |
| edad | float | 0 | Rango 2–135: 13 casos < 14 y 12 casos > 90 |
| sexo | int | 0 | 1/2; en realidad es **categórico** → `mujer` |
| jefe_hogar | int | 0 | 1/2; en realidad es **categórico** → `jefe_hogar_bin` |
| lengua_materna | str | 0 | Castellano, Quechua, Aimara, Otra |
| nivel_educativo | str | **753** | Categorías raras: Maestria (14), Doctorado (8), Posgrado (7) |
| anios_experiencia | float | 0 | Rango 0–66 |
| horas_trabajadas | float | **150** | **226 valores = 999**, un código de valor faltante |
| miembros_hogar | float | **75** | Rango 1–12 |
| area | str | 0 | Urbano / Rural |
| region_natural | str | 0 | Valores basura: "XX99" (18) y "NN" (12) |
| sector | str | 0 | 6 sectores |
| tamano_empresa | str | 0 | Ordinal: "1 a 5", "6 a 10", "11 a 50", "51 a mas" |
| ingreso_laboral | float | **302** | Rango 55.9–83,348; muy sesgado (21 valores > 20,000) → log1p |
| empleo_formal | int | 0 | Objetivo binario |

### `universidad_desercion.csv` (crudo): 20,000 × 11

- **Objetivo:** `desercion`, con 15.07% de casos = 1.
- **Columnas:** id_estudiante, edad, ingresos_familiares (100 nulos), promedio_acumulado (400 nulos), cuota_mensual, beca_descuento, nivel_ingles (1,158 nulos), region ("999XX" ×10), trabaja (1/2), colegio_procedencia, desercion.

### `universidad_desercion_limpia.csv`: 18,354 × 10

- Sin nulos ni duplicados; `desercion` = 1 en el 15.11%.
- **Columnas:** edad, promedio_acumulado, cuota_mensual, nivel_ingles, region, trabaja, desercion, nivel_ingles_agrupado, trabaja_bin, ingresos_familiares_log.
- **Filas eliminadas respecto del crudo:**
  - −497 por nulos numéricos.
  - −1,139 por NaN en nivel_ingles.
  - −10 por la región inválida.
