# Detección de deforestación en la zona cafetalera de Alto Mayo con machine learning e imágenes Sentinel-2

Integrantes: Amanda Valery Gomez Flores (20212030) y Jhanela Luz Carhuaz Fuster (20205860)

## Tema y relevancia

Desde el 30 de diciembre de 2026, los importadores medianos y grandes de la Unión Europea deberán demostrar que el café que compran no proviene de tierras deforestadas después de 2020 (Comisión Europea, 2026). La obligación es de ellos, pero el efecto llega a los productores. En el Perú son 223 mil familias, y el 85 % de los caficultores maneja entre 1 y 5 hectáreas (León, 2026). Si una parcela aparece como deforestada por error, la familia puede perder a su comprador.

## Pregunta

¿En qué medida un modelo de machine learning con imágenes Sentinel-2 mejora la detección de la deforestación posterior a 2020 en la zona cafetalera de Alto Mayo, frente a los mapas y alertas satelitales existentes?

## Utilidad concreta

El modelo ayudaría a una cooperativa, al MIDAGRI o al gobierno regional a decidir qué parcelas visitar primero. Los mapas y alertas actuales tienen dos problemas:

- Omiten pérdida: en tres zonas piloto del Perú, una de ellas en San Martín, un tercio de la deforestación detectada con radar no aparecía en las alertas basadas en Landsat (Vargas et al., 2021).
- Pueden dar falsas alertas: los mapas globales suelen confundir el café bajo sombra con bosque (Jiang et al., 2026).

## Variable a predecir y datos

La unidad de análisis es una celda de 1 hectárea que tenía bosque en 2020. La variable vale 1 si perdió al menos el 25 % de su superficie como bosque entre 2021 y 2025, y 0 si no. En el sector de Alto Mayo (San Martín) ya se contaron 16 367 celdas, con **18 % de casos positivos y 82 % negativos**. Todas las fuentes son públicas:

- Variable a predecir: Hansen/UMD v1.13 (pérdida) y JRC 2020 (bosque).
- Predictores: recortes de imágenes Sentinel-2 de 2020 y 2025, con bandas visibles e infrarrojas.

## Método

**Modelo.** Red neuronal convolucional (CNN), porque los datos son imágenes y la red reconoce patrones como claros y bordes. Ya se usó para detectar deforestación en Puno y Madre de Dios (Tapia Catacora, 2023). Random Forest servirá solo como referencia.

**Validación.** K-Fold por bloques de territorio, porque las celdas vecinas se parecen y separarlas al azar exagera el desempeño (Ploton et al., 2020). Aparte, se reservará un conjunto de prueba que no se usará para entrenar ni para elegir el modelo.

**Prueba final.** Se etiquetará a mano una muestra del conjunto de prueba. Con ella se compararán el modelo, el mapa de Hansen, las alertas GLAD-S2 y las reglas de Chacra Clara, un prototipo que Amanda Gomez presentó en Python Intermedio.

**Métricas.** Un falso positivo perjudica a una familia que no deforestó (precisión) y un falso negativo deja pasar café de una zona deforestada (recall). Como ambos errores son costosos, la métrica principal será el F1.

## Limitaciones

Hansen tiene errores; por eso la prueba final usa etiquetas hechas a mano. La renovación de cafetales puede parecer deforestación, así que el resultado orienta la visita de campo, no la reemplaza.

## Referencias

- Comisión Europea (2026). Deforestation Regulation implementation. Green Forum.
- Jiang et al. (2026). Tree crop mapping of South America reveals links to deforestation and conservation. arXiv:2602.17372.
- León, J. C. (5 de mayo de 2026). Exportaciones peruanas de café sumaron US$ 131.3 millones entre enero y febrero. Agraria.pe.
- Ploton et al. (2020). Spatial validation reveals poor predictive performance of large-scale ecological mapping models. Nature Communications, 11, 4540.
- Tapia Catacora, P. C. (2023). Detección de deforestación de bosques en imágenes satelitales con redes neuronales convolucionales. Tesis doctoral, UNA Puno.
- Vargas et al. (2021). Sentinel-1 Data to Support Monitoring Deforestation in Tropical Humid Forests. Open Science Journal, 6(4).
