# Detección de deforestación en la zona cafetalera de Alto Mayo con machine learning e imágenes Sentinel-2

Integrantes:

- Amanda Valery Gomez Flores (20212030)
- Jhanela Luz Carhuaz Fuster (20205860)

## Tema y relevancia

Desde el 30 de diciembre de 2026, los operadores medianos y grandes de la Unión Europea deberán demostrar que el café que compran no proviene de tierras deforestadas después de 2020. En el Perú lo producen 223 mil familias y el 85 % trabaja entre 1 y 5 hectáreas. Una alerta equivocada puede dejar a una familia fuera de ese mercado, y una omisión puede dejar pasar café de una zona deforestada.

## Pregunta

¿Puede un modelo de machine learning con imágenes Sentinel-2 detectar, en una zona cafetalera, la deforestación posterior a 2020 con menos errores que los mapas basados en Landsat?

## Utilidad concreta

Ya existen mapas de pérdida de bosque, como Hansen, pero tienen dos límites. Su resolución es de 30 metros y omiten claros pequeños (Potapov et al., 2014). En tres zonas piloto del Perú, una de ellas en San Martín, un tercio de la deforestación detectada con radar Sentinel-1 no aparecía en las alertas basadas en Landsat (Vargas et al., 2021). Además, los mapas globales de bosque suelen confundir el café bajo sombra con bosque, lo que genera falsas alertas (Jiang et al., 2026). En la Amazonía peruana, Random Forest ya mostró mejores resultados con Sentinel-2 que con Landsat para detectar tala selectiva (Bousfield et al., 2026). El modelo usaría imágenes de 10 a 20 metros y podría aplicarse cada vez que haya imágenes nuevas. Con su resultado, una cooperativa, el MIDAGRI o el gobierno regional podría decidir qué parcelas visitar primero. Si no mejora a los mapas actuales en la prueba final, se concluirá que no conviene reemplazarlos.

## Variable a predecir y viabilidad de los datos

La unidad de análisis es una celda de 1 hectárea que tenía bosque en 2020. La variable vale 1 si perdió al menos 25 % de su superficie como bosque entre 2021 y 2025, y 0 si no.

Se revisó la variable con datos reales ya descargados. En el sector de Alto Mayo (San Martín) hay 16 367 celdas con bosque, de las cuales 2 992 registran pérdida: **18 % de casos positivos y 82 % negativos**. Está desbalanceada, pero se puede trabajar. También se exploraron Sandia y Carabaya (Puno), donde la pérdida es de solo 2.2 % y 1.4 %. Por eso no se usarán para entrenar, solo para explorar si el modelo funciona en otra zona.

Todas las fuentes son públicas y gratuitas:

- Variable a predecir: Hansen/UMD v1.13 (pérdida) y JRC 2020 (bosque).
- Predictores: bandas e índices de vegetación de Sentinel-2 de 2020 y 2025, el cambio entre ambos años, la altura del dosel y el uso del suelo en 2020.

## Método

Se compararán un logit con Lasso, como modelo simple de base, con Random Forest y Boosting. Se eligen estos dos porque los datos son tabulares y la relación entre las bandas y la pérdida de bosque puede ser no lineal y con interacciones. No se propone una red neuronal convolucional porque requiere muchas más imágenes etiquetadas.

Primero se separará un conjunto de prueba que no se usará en ningún momento del entrenamiento. Con el resto se hará validación cruzada K-Fold para elegir los parámetros. Los grupos se formarán por bloques de territorio, porque las celdas vecinas se parecen y dividirlas al azar exagera el desempeño (Ploton et al., 2020). El desbalance se tratará con pesos por clase, solo en el entrenamiento.

En el conjunto de prueba se etiquetará a mano una muestra de celdas, comparando imágenes de 2020 y 2025. Así se evaluarán con la misma referencia el modelo, el mapa de Hansen y las reglas de Chacra Clara, un prototipo que Amanda Gomez presentó en el curso de Python Intermedio. Se reportarán recall, precisión y F1, porque con 82 % de casos negativos la exactitud sería engañosa.

## Limitaciones

El modelo aprende de Hansen, que tiene errores; por eso la prueba final usa etiquetas independientes. La renovación de cafetales también puede parecer deforestación. El modelo orienta la verificación en campo, no la reemplaza, y no identifica las causas de la pérdida.

## Referencias

- Bousfield et al. (2026). Mapping low-intensity selective logging across the Peruvian Amazon. Environmental Research Letters, 21, 034013.
- Jiang et al. (2026). Tree crop mapping of South America reveals links to deforestation and conservation. arXiv:2602.17372.
- Ploton et al. (2020). Spatial validation reveals poor predictive performance of large-scale ecological mapping models. Nature Communications, 11, 4540.
- Potapov et al. (2014). National satellite-based humid tropical forest change assessment in Peru in support of REDD+ implementation. Environmental Research Letters, 9, 124012.
- Vargas et al. (2021). Sentinel-1 Data to Support Monitoring Deforestation in Tropical Humid Forests. Open Science Journal, 6(4).
