# Apuntes de teoría (diapositivas)

[← Índice](../../README.md)

Todas las diapositivas son de Pavel Coronado (QLAB, PUCP).

Varias diapositivas de ML1 tienen solo el título; ese contenido se vio en pizarra:
- funciones reales;
- ejemplos de derivadas parciales;
- un ejemplo de GD;
- probabilidad condicionada;
- la "roof distribution";
- propiedades de la esperanza condicionada.

En las diapositivas **todavía no aparecen** las métricas de clasificación (accuracy, precision, recall, F1). Están explicadas en el notebook 3 de la PD1.

---

## 1. Intro ML.pdf (47 p.)

### Definiciones

- **Samuel (1952):** ML es el "campo de estudio que da a las computadoras la capacidad de aprender sin ser explícitamente programadas".
- **Mitchell (1997):** un programa aprende de la experiencia **E**, respecto de una tarea **T** y una medida **P**, si su desempeño en T, medido por P, mejora con E.
- El ML tiene más de estadística y optimización que de lógica. El enfoque del conocimiento con reglas (por ejemplo, el proyecto Cyc) fracasó.
- Aprender consiste en aprender patrones, representables como funciones f(x) que pueden ser muy complejas.

### Hitos de la IA

| Año | Hito |
|---|---|
| 1950 | Test de Turing |
| 1952 | Samuel y el programa de damas |
| 1958 | Perceptrón (Rosenblatt) |
| 1980s | Redes convolucionales (LeCun) |
| 1986 | Backpropagation (Hinton) |
| 1994 | TD-Gammon |
| 1997 | Deep Blue |
| 2012 | AlexNet |
| 2014 | Mecanismo de atención |
| 2017 | Transformer |
| 2019 | Premio Turing a LeCun, Hinton y Bengio |
| 2022 | ChatGPT |

Después vienen los Nobel de Hinton y de AlphaFold.

Riesgos de la IA: el caso del "ataque a Hugging Face" (jul. 2026), alineamiento y AI safety.

### Las dos culturas (Breiman, 2001)

| | Cultura de modelación de datos | Cultura algorítmica |
|---|---|---|
| Modelos | Regresión lineal, logit, Cox | Árboles, redes, RF, Lasso |
| Supuesto | Forma funcional conocida | La naturaleza es una caja negra |
| Validación | Bondad de ajuste, residuos | Precisión predictiva |
| Fortaleza | Interpretación (β̂ insesgado) | Flexibilidad y predicción |

### ML vs. inferencia causal

- **ML:** f̂ = argmin_{f∈F} E[l(f(x), y)]. Busca predecir bien en datos nuevos (ERM, Vapnik).
- **Inferencia causal:** min_θ E[l(f(x,θ), y)] y además **E(θ̂) = θ** (insesgadez).
- **Riesgo empírico:** R_emp = (1/n) Σ l(f(xᵢ), yᵢ).
- **Pérdidas:**
  - Regresión: cuadrática (y − f(x))² y absoluta |y − f(x)|.
  - Clasificación: 0-1 y hinge max(0, 1 − y·f(x)).

### Aplicaciones en ciencias sociales

- **Banko y Brill:** con más datos, todos los algoritmos mejoran.
- **Pang et al.:** análisis de sentimiento de reseñas. ML con unigramas llega a ~83%, frente a 58–69% con listas de palabras humanas.
- **Kleinberg et al.:** fianzas de jueces. El crimen podría bajar 24.8% sin más encarcelamiento, o el encarcelamiento bajar 42% sin más crimen.
- **Koffi (2021):** los papers de mujeres tienen 15–30% más probabilidad de ser omitidos en las citas.
- **Khachiyan et al.:** imágenes satelitales con deep learning predicen ingreso y población con R² de 0.85–0.91.
- **Perú:**
  - Random Forest para detectar corrupción municipal.
  - CNN con imágenes satelitales para estimar cultivos.

---

## 2. ML1.pdf: repaso de cálculo, optimización y probabilidad (57 p.)

### Cálculo

- **Derivada:** f'(x) = lim_{h→0} [f(x+h) − f(x)]/h.
- **Reglas de derivación:**
  - producto: (fg)' = f'g + fg'
  - cociente: (f/g)' = (f'g − fg')/g²
  - cadena: (g∘f)' = g'(f(x))·f'(x)
- **Gradiente:** ∇f = [∂f/∂x₁, …, ∂f/∂xₙ].

### Optimización

- Casi todo el ML se reduce a resolver **min_x f(x)**.
- Condiciones de óptimo:
  - CPO: f'(x₀) = 0.
  - La segunda derivada indica si el punto es un mínimo o un máximo.
  - Hay que distinguir el mínimo local del global. Ejemplo: x⁴ + 7x³ + 5x² − 17x + 3.
- **Gradient descent:** x₁ = x₀ − γ ∇f(x₀)ᵀ. El detalle está en la sección 4.

### Probabilidad

- **Axiomas:** P(A) ≥ 0, P(Ω) = 1, aditividad para eventos disjuntos.
- **Probabilidad condicional:** P(A|B) = P(A∩B)/P(B).
- **Independencia:** P(A∩B) = P(A)P(B).
- **Bayes:** P(B|A) = P(A|B)P(B)/P(A).
  - Ejemplo del defecto genético: P(z|J) = 0.5 · 0.0001 / 0.001 = 0.05.
- **Variable aleatoria:** X: Ω → ℝ.
  - CDF: F(x) = P(X ≤ x).
  - Densidad: p = F'.
  - Esperanza: E[X] = ∫x p(x) dx.
- **Distribuciones conjuntas:**
  - Marginal: p(x) = ∫p(x,y) dy.
  - Independencia ⇒ no correlación, pero no al revés.
- **Densidad condicional:** p(y|x) = p(x,y)/p(x).
- **CEF:** E[Y|X=x] = ∫y p(y|x) dy.
  - Ley de expectativas iteradas: E[Y] = E[E[Y|X]].
- **Resultados de predicción:**
  - La mejor constante para predecir Y es μ_Y.
  - **Teorema:** E[Y|X] = argmin_h E[(Y − h(X))²]. La CEF es el mejor predictor en MSE.
  - **Descomposición:** Y = E[Y|X] + ε, con E[ε|X] = 0.
  - **Mejor predictor lineal (BLP):** a + bX con b = cov(X,Y)/var(X). Si la CEF es lineal, coincide con el BLP.

### Asintótica

- **Convergencia en probabilidad:** P(|Xₙ − a| > ε) → 0.
- **Slutsky / función continua:** g(Xₙ) →p g(a).
- **LGN:** X̄ →p μ.
- **TLC:** √N(X̄ − μ)/σ →d N(0,1). Hay una simulación con una binomial de p = 0.05 y N = 10, 50 y 2000.

---

## 3. ML2.pdf: aprendizaje estadístico (52 p.)

### Marco general

- **Modelo:** Y = f(X) + ε. Se estima f̂ con el *training set* y se evalúa en el *test set*, que "no se toca".
- **Supervisado:** las Y son conocidas. Ejemplos: Iris, dígitos, melanomas, AlphaFold.
- **No supervisado:** no hay Y; se buscan estructuras. Ejemplos: K-means, PCA/eigenfaces, UMAP.
- **MSE** = (1/n) Σ (yᵢ − f̂(xᵢ))².
  - Lo que importa es el **test MSE**, es decir, el error de generalización.
  - El train MSE siempre baja al aumentar la flexibilidad.
  - El test MSE tiene forma de U (sobreajuste).

### Trade-off sesgo-varianza

E(y₀ − f̂(x₀))² = Var(f̂(x₀)) + [Bias(f̂(x₀))]² + Var(ε)

- **Var(ε):** error irreducible.
- **Modelo simple:** sesgo alto y varianza baja.
- **Modelo complejo:** sesgo bajo y varianza alta.
- **Doble descenso:** pasado el umbral de interpolación, un modelo más grande puede volver a mejorar.

### Remuestreo

- **Conjunto de validación:** una sola partición. El estimado es muy variable.
- **LOOCV:** CV₍ₙ₎ = (1/n) Σ (yᵢ − ŷ₍₋ᵢ₎)².
- **K-fold:** CV₍ₖ₎ = (1/k) Σ MSEᵢ, normalmente con k = 5 o 10.
- **Bootstrap:** remuestrear **con reemplazo** B veces para estimar el error estándar de un estimador.
  - Ejemplo del portafolio: α = (σ²_Y − σ_XY)/(σ²_X + σ²_Y − 2σ_XY), con valor verdadero α = 0.6.

### Shrinkage / regularización

| | Ridge (L2) | Lasso (L1) |
|---|---|---|
| Minimiza | RSS + λ Σβⱼ² | RSS + λ Σ\|βⱼ\| |
| Coeficientes | Los encoge hacia 0, nunca exactamente 0 | Lleva algunos **exactamente a 0** (selecciona variables) |
| Geometría | Restricción circular | Rombo con esquinas |
| Mejor cuando | Muchos predictores relevantes | Pocos predictores relevantes |

- **λ = 0** da OLS; **λ → ∞** lleva todos los β a 0.
- La regularización gana por el trade-off sesgo-varianza: añade un poco de sesgo y quita mucha varianza.
- **Cómo elegir λ:**
  1. Definir una grilla de valores.
  2. Calcular el error de CV para cada uno.
  3. Escoger el λ con el menor error.
  4. Reestimar con todos los datos.

### Aplicaciones

- **Mullainathan y Spiess (2017):** precios de viviendas. R² fuera de muestra:
  - OLS: 41.7%
  - árbol: 34.5%
  - LASSO: 43.3%
  - Random Forest: 45.5%
  - Ensemble: 45.9%
  - En entrenamiento, el RF llega a 85.1% (sobreajuste).
- **Derenoncourt:** Gran Migración afroamericana.
  - Lasso con validación cruzada de 5 grupos; seleccionó 7 variables.
  - La migración explica el 43% de la brecha de movilidad.

---

## 4. Entendiendo Gradient Descent.pdf (14 p.)

- **Idea:** "bajar la montaña con niebla". Solo se ve la pendiente local, así que se puede caer en un mínimo local.
- **Regla de actualización:** **x_{k+1} = x_k − γ ∇f(x_k)**, donde γ (o α) es el *learning rate*.
  - En ML se escribe θ := θ − γ∇f.
- **Algoritmo:**
  1. Elegir x₀ y γ.
  2. Calcular el gradiente.
  3. Actualizar.
  4. Repetir hasta que se cumpla un criterio de parada.
  - Criterios de parada: ‖∇f‖ < ε, f casi no cambia, o se alcanzó el máximo de iteraciones.
- **Ejemplo 1D:** f = (x − 3)², x₀ = 0, γ = 0.1.
  - x vale 0.6, 1.08, 1.464, 1.771, 2.017, …
  - Los pasos se acortan solos porque el gradiente se achica cerca del mínimo.
- **Ejemplo 2D:** f = ½xᵀ[[2,1],[1,20]]x − [5,3]ᵀx, con γ = 0.085.
  - Avanza en **zigzag** porque f es mucho más empinada en x₂.
  - Escalar las variables ayuda a converger.
- **Elección de γ:**
  - Muy pequeño (0.02): converge lento.
  - Adecuado: 0.1.
  - Muy grande (1.05): oscila y diverge.
  - No hay un γ universal; se prueban 0.001, 0.01 y 0.1.
- **Variantes:**

| Variante | Gradiente con | Pro | Contra |
|---|---|---|---|
| Batch | Todos los datos | Estable | Lento con muchos datos |
| SGD | 1 observación al azar | Rápido | Ruidoso |
| Mini-batch | Subconjunto (p. ej. 32) | Equilibrio; el más usado | — |

- **Epoch:** una pasada completa por toda la muestra.

---

## 5. Flujo_de_trabajo_ML.png

0. Revisar y limpiar los datos.
1. Definir **X** (features) e **y** (target).
2. Dividir los datos: 80% para entrenar y 20% para probar.
3. Elegir el modelo; en la PD, regresión lineal.
4. **Fit:** entrenar.
5. **Predict:** predecir en datos nuevos.
6. Evaluar en el test (MSE, R²).
