# Detección de deforestación en la zona cafetalera de Alto Mayo con machine learning e imágenes Sentinel-2

Integrantes:

- Amanda Valery Gomez Flores (20212030)
- Jhanela Luz Carhuaz Fuster (20205860)

## Tema y relevancia

Desde el 30 de diciembre de 2026, los operadores medianos y grandes de la Unión Europea deberán demostrar que el café que compran no proviene de tierras deforestadas después de 2020. En el Perú lo producen 223 mil familias y el 85 % trabaja entre 1 y 5 hectáreas. Una alerta equivocada puede dejar a una familia fuera de ese mercado, y una omisión puede dejar pasar café de una zona deforestada.

## Pregunta

¿Puede una red neuronal convolucional con imágenes Sentinel-2 detectar, en una zona cafetalera, la deforestación posterior a 2020 con menos errores que los mapas basados en Landsat?

## Utilidad concreta

Ya existen mapas de pérdida de bosque, como Hansen, pero tienen dos límites. Su resolución es de 30 metros y omiten claros pequeños (Potapov et al., 2014). En tres zonas piloto del Perú, una de ellas en San Martín, un tercio de la deforestación detectada con radar Sentinel-1 no aparecía en las alertas basadas en Landsat (Vargas et al., 2021). Además, los mapas globales de bosque suelen confundir el café bajo sombra con bosque, lo que genera falsas alertas (Jiang et al., 2026). En la Amazonía peruana, Sentinel-2 ya dio mejores resultados que Landsat para detectar tala selectiva (Bousfield et al., 2026). El modelo usaría imágenes de 10 a 20 metros y podría aplicarse cada vez que haya imágenes nuevas. Con su resultado, una cooperativa, el MIDAGRI o el gobierno regional podría decidir qué parcelas visitar primero. Si no mejora a los mapas actuales en la prueba final, se concluirá que no conviene reemplazarlos. También existen alertas con Sentinel-2 (GLAD-S2), que se incluirán en la comparación. El aporte dependerá de que el modelo reduzca los errores en zonas de café bajo sombra.

## Variable a predecir y viabilidad de los datos

La unidad de análisis es una celda de 1 hectárea que tenía bosque en 2020. La variable vale 1 si perdió al menos 25 % de su superficie como bosque entre 2021 y 2025, y 0 si no.

Se revisó la variable con datos reales ya descargados. En el sector de Alto Mayo (San Martín) hay 16 367 celdas con bosque, de las cuales 2 992 registran pérdida: **18 % de casos positivos y 82 % negativos**. Está desbalanceada, pero se puede trabajar. También se exploraron Sandia y Carabaya (Puno), donde la pérdida es de solo 2.2 % y 1.4 %. Por eso no se usarán para entrenar, solo para explorar si el modelo funciona en otra zona.

Todas las fuentes son públicas y gratuitas:

- Variable a predecir: Hansen/UMD v1.13 (pérdida) y JRC 2020 (bosque).
- Predictores: recortes de imágenes Sentinel-2 de 2020 y 2025 centrados en cada celda, con bandas visibles e infrarrojas.

## Método

El modelo principal será una red neuronal convolucional (CNN). Se elige porque los datos son imágenes: la red aprende patrones espaciales, como bordes, claros y textura del dosel, que se pierden al resumir cada celda en promedios. Ya se han usado redes convolucionales para detectar deforestación en Puno y Madre de Dios (Tapia Catacora, 2023) y para pronosticarla en Madre de Dios y Junín (Ball et al., 2021), con imágenes Landsat. La red recibirá el recorte de 2020 y el de 2025, y dará la probabilidad de pérdida de la celda. Como referencia se usará Random Forest con el promedio de cada banda, para medir cuánto aporta la información espacial.

Primero se separará un conjunto de prueba que no se usará en ningún momento del entrenamiento. Con el resto se hará validación cruzada K-Fold para elegir los parámetros. Los grupos se formarán por bloques de territorio, porque las celdas vecinas se parecen y dividirlas al azar exagera el desempeño (Ploton et al., 2020). Para reducir el sobreajuste se usará una red pequeña, dropout y rotaciones de las imágenes. El desbalance se tratará con pesos por clase, solo en el entrenamiento.

En el conjunto de prueba se etiquetará a mano una muestra de celdas, comparando imágenes de 2020 y 2025. Así se evaluarán con la misma referencia el modelo, el mapa de Hansen y las reglas de Chacra Clara, un prototipo que Amanda Gomez presentó en el curso de Python Intermedio. Se reportarán recall, precisión y F1, porque con 82 % de casos negativos la exactitud sería engañosa.

## Limitaciones

El modelo aprende de Hansen, que tiene errores; por eso la prueba final usa etiquetas independientes. La renovación de cafetales también puede parecer deforestación. El modelo orienta la verificación en campo, no la reemplaza, y no identifica las causas de la pérdida.

## Referencias

- Ball et al. (2021). Using deep convolutional neural networks to forecast spatial patterns of Amazonian deforestation. bioRxiv, 2021.12.14.472442.
- Bousfield et al. (2026). Mapping low-intensity selective logging across the Peruvian Amazon. Environmental Research Letters, 21, 034013.
- Jiang et al. (2026). Tree crop mapping of South America reveals links to deforestation and conservation. arXiv:2602.17372.
- Ploton et al. (2020). Spatial validation reveals poor predictive performance of large-scale ecological mapping models. Nature Communications, 11, 4540.
- Potapov et al. (2014). National satellite-based humid tropical forest change assessment in Peru in support of REDD+ implementation. Environmental Research Letters, 9, 124012.
- Tapia Catacora (2023). Detección de deforestación de bosques en imágenes satelitales con redes neuronales convolucionales. Tesis doctoral, Universidad Nacional del Altiplano, Puno.
- Vargas et al. (2021). Sentinel-1 Data to Support Monitoring Deforestation in Tropical Humid Forests. Open Science Journal, 6(4).
