# Curso, cronograma y evaluaciones

[← Índice](../../README.md)

## 1. Datos del curso (sílabo)

- **Curso:** Introducción a Machine Learning para Ciencias Sociales. Facultad de Ciencias Sociales, PUCP / QLAB. 2 créditos, 3 h de teoría.
- **Profesor:** Pavel Coronado Castellanos (pavel.coronado@pucp.edu.pe).
- **Asistente:** Anderson Aguila. El sílabo da a20215872@pucp.edu.pe y la PC1 da ajaguila@pucp.edu.pe.
- **Horario:** miércoles de 7 a 10 pm; sábado y domingo de 8 a 11 am.
- **Metodología:** sesiones sincrónicas, ejercicios y laboratorios calificados, y un proyecto final.
- **Plagio:** nota cero más proceso disciplinario.

### Unidades y lecturas

| Unidad | Tema | Lecturas |
|---|---|---|
| 1 | Introducción a la IA. Econometría vs. ML. Predicción vs. causalidad. Repaso de estadística y optimización | DFS cap. 5.1–5.3; ISL cap. 1–2; Athey & Imbens (2019); Breiman (2001) "Two Cultures" |
| 2 | Supervisado, modelos lineales: under/overfitting, regularización, CV, Ridge, Lasso | ISL cap. 3, 5, 6; Derenoncourt (2020); Mullainathan & Spiess (2017); Ward et al. (2010) |
| 3 | Supervisado, modelos no lineales: árboles, boosting, bootstrap, ensembles | ISL cap. 8; Ash et al. (2020); Raval et al. (2019); Kleinberg et al. (2017) |
| 4 | Redes neuronales y deep learning (MLP, CNN, RNN) | ISL cap. 10; Khachiyan et al. (2021) |
| 5 | No supervisado: PCA, K-means, t-SNE | ISL cap. 12 |

### Bibliografía base

- **ISL:** James, Witten, Hastie y Tibshirani (2021), *An Introduction to Statistical Learning*, 2.ª ed. El sílabo dice "with Applications in Python" en una sección y "in R" en otra.
- **DFS:** Deisenroth, Faisal y Ong (2020), *Mathematics for Machine Learning*.
- **Coronado (2026):** *Machine Learning para las Ciencias Sociales con Aplicaciones en Python*, Departamento de Economía PUCP.

## 2. Cronograma

| Fecha | Tema | Hitos |
|---|---|---|
| 18 nov | Introducción. IA, econometría vs. ML, predicción vs. causalidad | |
| 21 nov | — Sin clases — | |
| 22 nov | Repaso de estadística y optimización 2 | |
| 25 nov | **PD1:** Python, simulaciones de overfitting y gradient descent | Se publica la PC1 |
| 28 nov | Modelos lineales: capacidad, under/overfitting, regularización, CV | |
| 29 nov | Remuestreo: CV y bootstrap. Ridge y Lasso, parte 1 | |
| 2 dic | **PD2:** Lasso, Ridge y árboles | Entrega PC2 |
| 5 dic | Ridge y Lasso, parte 2 | |
| 6 dic | No lineales: árboles, boosting y bootstrap, parte 1 | **Entrega PC1 (11:59 pm)** |
| 9 dic | — Feriado — | |
| 12 dic | Deep learning: MLP, CNN, RNN | |
| 13 dic | Deep learning + no supervisado (K-means, PCA) | |
| **15 dic** | | **Entrega de la idea general** |
| 16 dic | **PD3:** redes neuronales y no supervisado | Entrega PC3, devolución PC2 |
| 27 dic | | Devolución PC3 |
| 6, 9 y 10 ene | Presentaciones 1, 2 y 3 | Exposición |
| **17 ene** | | **Entrega del trabajo final** |

## 3. Evaluación

| Componente | Peso |
|---|---|
| Lista de ejercicios y laboratorios (LE) | 20% |
| Presentación de la idea general (15 dic) | 10% |
| Exposición en clase (6, 9 y 10 ene) | 40% |
| Propuesta de proyecto (PP, 17 ene) | 20% |
| Participación continua (PC) | 10% |

⚠️ El sílabo también trae la fórmula `Nota Final = 0.3*LE + 0.6*PP + 0.1*PC`, que **no coincide** con la tabla. Conviene preguntar al profesor cuál vale.

## 4. PC1: Práctica Calificada 1 (20 pts)

- **Publicada:** 25 nov 2026.
- **Entrega:** **6 dic 2026, 11:59 pm**, en Paideia.
- **Formato:** grupos de 4. Un solo `.ipynb` con código, gráficos y respuestas en celdas Markdown, y los nombres de todos los integrantes. Lo sube un solo integrante.
- **Consultas:** ajaguila@pucp.edu.pe.

### P1. Descenso de gradiente (6 pts)

Función: f(x,y) = 2x² + 3y² + 2xy + 2x − 14y + 23. Mínimo teórico en **(−2, 3)**. Gradiente: ∇f = (4x + 2y + 2, 2x + 6y − 14).

- **1.1** Implementar `f(punto)` (0.5) y `grad_f(punto)` (0.5).
- **1.2** Implementar `descenso_gradiente(punto_inicial, alpha, n_iteraciones)`, que devuelve la trayectoria (1.5).
- **1.3** Correr con el punto inicial `[5.0, 5.0]`, α = 0.1 y 50 iteraciones.
  - Gráfico de contorno con la trayectoria en flechas (1).
  - Pregunta: ¿converge al mínimo? (0.5).
- **1.4** Repetir con otras tasas:
  - α = 0.25: ¿qué pasa y por qué? (1).
  - α = 0.01: comparar la distancia recorrida y decir la desventaja de una tasa baja (1).
- Plantilla resuelta con otra función: notebook 1 de la PD1 (ver [03](03_PD1_notebooks_y_datos.md)).

### P2. Informalidad laboral: preprocesamiento y EDA (8 pts)

Dataset: `empleo_informalidad_peru.csv`. Toda decisión de limpieza lleva una **justificación escrita**.

- **2.1 Estadística inicial**
  - Dimensiones y tipos; separar numéricas y categóricas (0.25).
  - Descriptivos con percentiles 1/5/10/25/50/75/90/95/99 y % de faltantes (0.5).
  - Cardinalidad y frecuencias de las categóricas, con nulos (0.25).
  - ¿Qué dtypes engañan? (0.5).
- **2.2 Calidad**
  - Duplicados (0.25).
  - Valores no plausibles o códigos de faltante (0.75).
  - Categorías inválidas o raras (0.5).
  - Tabla resumen con variable, problema, evidencia y tratamiento (0.5).
- **2.3 Preprocesamiento**
  - Quitar duplicados y tratar los no plausibles y los códigos (0.5).
  - Tratar los nulos y reportar las filas que quedan (0.5).
  - Crear `nivel_educativo_agrupado`, `mujer` y `jefe_hogar_bin` (0.5).
  - Filtrar `region_natural` y quitar las variables sin valor predictivo (0.5).
  - Crear `ingreso_log = np.log1p(ingreso_laboral)` y explicar por qué (0.5).
- **2.4 EDA**
  - Univariado: comparar el ingreso antes y después del log (0.5).
  - Bivariado: tasa de formalidad por categoría y por quintiles, con la línea de la tasa global (0.5).
  - Correlaciones: quitar una variable del par más colineal (0.5).
  - Pregunta: ¿cuáles son las **3 variables más asociadas** a la formalidad y qué implican para la focalización? (0.5).
- Plantilla resuelta con otro dataset: notebook 2 de la PD1.

### P3. Modelos (6 pts)

Usar solo las variables transformadas (`nivel_educativo_agrupado`, `mujer`, `jefe_hogar_bin`, `ingreso_log`).

- **3.1 Clasificación de `empleo_formal`**
  - `get_dummies(drop_first=True)`, **sin `ingreso_log`**; explicar por qué no se incluye (0.5).
  - Split 80/20 con `random_state=2026` y `stratify=y` (0.5).
  - `LogisticRegression(max_iter=1000, random_state=2026)` (0.5).
  - Tabla de las 10 primeras observaciones con real, predicción y `predict_proba` (0.5).
  - Accuracy, Precision, Recall, F1, `classification_report` y matriz de confusión (1).
  - Preguntas (0.5):
    - ¿Qué accuracy tiene un modelo ingenuo que siempre predice "informal"? Con el 69% de informales en los datos crudos, ronda 0.69.
    - Si el programa apunta a los predichos como informales, ¿es más costoso un FP o un FN?
    - ¿Qué métrica conviene priorizar?
- **3.2 Regresión de `ingreso_log`**
  - Mismos X + `empleo_formal`, split 80/20 con `random_state=2026` (0.5).
  - `LinearRegression` y tabla de real vs. predicho (0.5).
  - Gráfico con la línea de 45°, MSE y R² (1).
  - Interpretar el R². El MSE está en unidades de log al cuadrado (0.5).
- Plantilla resuelta: notebook 3 de la PD1.

## 5. Proyecto final: propuesta de investigación

- **Objetivo:** proponer el uso de una técnica de predicción del curso para predecir una variable relevante para política pública, con **datos reales**. Solo se pide la propuesta, no la ejecución.
- **Grupos:** de hasta 2 personas.
- **Entregas:**
  1. 15 dic: idea general (1 cara).
  2. 6, 9 y 10 ene: presentación en clase. **Todos deben asistir** a las presentaciones.
  3. 17 ene: propuesta final (máximo 3,000 palabras / 10 páginas).
- **Estructura y puntaje:**
  1. **Introducción (5):** relevancia para la política o el bienestar, contribución, resumen del método de ML y de los datos.
  2. **Revisión de literatura (5):** trabajos sobre el mismo tema o con la misma estrategia.
  3. **Metodología y datos (10):** que los datos **existan**, con fuentes claras y la unidad de análisis definida, y que se justifique por qué ese método de ML.
- La propuesta debe convencer de que es **"relevante y sobre todo viable"**.

## 6. Inconsistencias detectadas entre documentos

1. La fórmula de la nota final (0.3/0.6/0.1) no coincide con la tabla de pesos (20/10/40/20/10).
2. Fecha de la PC1: el cronograma pone "Entrega PC1" el 25 nov y "Devolución" el 6 dic. El PDF de la PC1 fija la entrega el **6 dic, 11:59 pm**.
3. ISL aparece como edición "Python" en una sección del sílabo y como "R" en otra.
4. Hay dos correos distintos para el asistente.
5. La PC1 es en grupos de 4; la propuesta, en grupos de 2.
6. Devolución de la PC3: aparece en la fila del 6 ene, pero el texto dice "(27 Diciembre)".
