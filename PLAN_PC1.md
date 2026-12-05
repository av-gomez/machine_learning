# Plan de trabajo: PC1 (grupo de 3)

[← Índice](README.md) · Enunciado detallado en [01_curso_y_evaluaciones.md](curso/0_apuntes/01_curso_y_evaluaciones.md#4-pc1-práctica-calificada-1-20-pts) · Datos en [03_PD1_notebooks_y_datos.md](curso/0_apuntes/03_PD1_notebooks_y_datos.md)

- **Entrega:** domingo **6 de diciembre de 2026, 11:59 pm**, en Paideia.
- **Formato:** **un solo** `.ipynb`, subido por una integrante, con los nombres de las tres.
- **Meta interna:** subirlo el domingo a las **8:00 pm**, para tener margen.

> ⚠️ El enunciado pide grupos **de 4**. Somos 3: conviene confirmarlo hoy con el asistente (ajaguila@pucp.edu.pe).

---

## 1. Reparto (≈ 6–7 puntos por persona)

| Integrante | Responsable de | Pts | Usa como plantilla |
|---|---|---|---|
| **A**: Jhanela (Jhane080) | **P1** Gradient descent (completa) + **2.4** EDA | 6 + 2 = 8 | Notebook 1 y notebook 2 (secciones 4–6) |
| **B**: fampueroc | **2.1–2.3** Diagnóstico, calidad y preprocesamiento → genera la base limpia | 6 | Notebook 2 (secciones 1–3) |
| **C**: Amanda (av-gomez) | **P3** Clasificación y regresión + **integración** del notebook final + **subida a Paideia** | 6 | Notebook 3 |

*Propuesta de reparto: pueden intercambiar roles. Amanda queda como C porque es la dueña del repo y le toca integrar y subir.*

**Por qué así:**
- La P1 no depende de nada, así que A la termina rápido y luego toma el EDA.
- **B está en la ruta crítica**: A (2.4) y C (P3) necesitan su base limpia.
- C no espera a B: arma todo el código de la P3 con una limpieza provisional y luego lo vuelve a correr con la base final.

## 2. Dependencias

```
P1 (A) ───────────────────────────────────────────┐
2.1–2.2 diagnóstico (B) → 2.3 base limpia (B) ─┬→ 2.4 EDA (A) ─┐ (2.4c puede eliminar una variable)
                                               └→ P3 modelos (C) ←┘
                                                                  └→ Integración (C) → Entrega
```

**Punto delicado:** en el **2.4c** se elimina una de las dos variables más colineales. Esa variable **tampoco debe entrar en la X de la P3**. A avisa a C apenas lo decida.

## 3. Cronograma

| Cuándo | A | B | C | Todas |
|---|---|---|---|---|
| **Vie 4 dic (ya)** | — | — | — | **Reunión de arranque (20 min):** aceptar la invitación al repo, confirmar el reparto y crear los notebooks |
| **Vie 4 dic (noche)** | P1 completa: 1.1 a 1.4, gráficos y respuestas | 2.1 y 2.2: descriptivos, percentiles, tabla de problemas | Esqueleto de la P3 con limpieza provisional (`dropna`, `drop_duplicates`) | — |
| **Sáb 5 dic (11 am, al salir de clase)** | — | Presenta la tabla de calidad | — | **Checkpoint (20 min):** acordar las decisiones de limpieza (sección 4) |
| **Sáb 5 dic (después de clase)** | 2.4: univariado, bivariado, correlaciones, top 3 | 2.3 y exporta `data/empleo_limpio.csv` **antes de las 3 pm** | Vuelve a correr la P3 con la base final y escribe las respuestas 3.1f y 3.2d | — |
| **Sáb 5 dic (noche)** | Revisa la P3 de C | Revisa la P1 y el 2.4 de A | Revisa la P2 de B | **Revisión cruzada:** ¿cada inciso tiene su respuesta y su justificación? |
| **Dom 6 dic (después de clase)** | — | — | Integra `PC1_final.ipynb`, hace *Restart & Run All* y pone los nombres | Lectura final juntas |
| **Dom 6 dic, 8 pm** | — | — | **Sube a Paideia** | Confirmar que se subió |

## 4. Decisiones de limpieza para acordar el viernes

Hay que acordarlas juntas porque afectan a la P2, la P3 y el EDA. El diagnóstico previo (sección de datos de [03](curso/0_apuntes/03_PD1_notebooks_y_datos.md)) ya mostró estos casos.

| Problema detectado | Opción por discutir |
|---|---|
| 60 filas duplicadas (`id_persona` repetido) | Eliminar duplicados |
| `horas_trabajadas = 999` (226 casos) | Pasar a NaN y tratar junto con los nulos |
| `edad` entre 2 y 135 | Definir un rango plausible para personas ocupadas y justificarlo |
| Nulos: `nivel_educativo` 753, `ingreso_laboral` 302, `horas_trabajadas` 150, `miembros_hogar` 75 | ¿Eliminar filas o imputar? Justificar y reportar cuántas filas quedan |
| `nivel_educativo` raras: Maestria 14, Doctorado 8, Posgrado 7 | Agrupar en `nivel_educativo_agrupado` |
| `region_natural` con "XX99" y "NN" | Filtrar |
| `id_persona`, `ubigeo` (2,324 valores) | Candidatas a eliminar por no tener valor predictivo |
| `sexo`, `jefe_hogar` (1/2) | Crear `mujer` y `jefe_hogar_bin` (0/1) |

Cada decisión va en el notebook con una celda Markdown de **"Justificación:"**, en el formato visto en clase.

## 5. Organización en GitHub

Usamos un notebook por persona para evitar conflictos, porque los `.ipynb` no se fusionan bien.

```
pc1/
├── P1_gradient_descent.ipynb     ← A
├── P2_preprocesamiento.ipynb     ← B (2.1–2.3)
├── P2_4_eda.ipynb                ← A
├── P3_modelos.ipynb              ← C
├── data/empleo_limpio.csv        ← lo genera B
└── PC1_final.ipynb               ← C (integración, domingo)
```

**Reglas:**
1. Cada una edita **solo su notebook**.
2. Antes de empezar, `git pull`. Al terminar, `git add`, `git commit` y `git push`.
3. Ruta de datos relativa: `pd.read_csv("../empleo_informalidad_peru.csv")`.
4. Semilla **`random_state=2026`** en todo lo que la pida.
5. Antes de subir: *Kernel → Restart & Run All* sin errores.

## 6. Checklist de entrega

- [ ] Nombres de las 3 integrantes al inicio del notebook
- [ ] P1: `f`, `grad_f`, `descenso_gradiente` y los 3 gráficos (α = 0.1, 0.25 y 0.01) con sus respuestas
- [ ] 2.1: percentiles 1/5/10/25/50/75/90/95/99 y pregunta sobre los dtypes
- [ ] 2.2: tabla resumen (variable | problema | evidencia | tratamiento)
- [ ] 2.3: una justificación por inciso, número de filas finales y `ingreso_log` con su explicación
- [ ] 2.4: gráfico de ingreso antes y después del log, tasas con la línea global, variable colineal eliminada y top 3 con implicancias
- [ ] 3.1: sin `ingreso_log` (explicar por qué), `stratify`, tabla de 10 observaciones con `predict_proba`, métricas, matriz de confusión y preguntas del modelo ingenuo, FP/FN y métrica a priorizar
- [ ] 3.2: con `empleo_formal`, tabla real vs. predicho, gráfico con la línea de 45°, MSE y R², y unidades del MSE
- [ ] Solo variables transformadas en la P3, nunca las originales
- [ ] *Restart & Run All* sin errores y salidas visibles
- [ ] Subido a Paideia por **una** integrante antes de las 11:59 pm
