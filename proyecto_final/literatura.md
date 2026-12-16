# Literatura encontrada

**Integrantes:** Amanda Valery Gomez Flores (20212030) y Jhanela Luz Carhuaz Fuster (20205860)

## Cómo ayuda a definir el tema
| Tema posible | Qué ya existe | Qué falta | ¿Conviene? |
|---|---|---|---|
| **A. Detectar deforestación en zona cafetalera con Sentinel-2** | Tapia (2023) con Landsat; Vargas (2021) con radar y sin machine learning; Bousfield (2026) para tala selectiva | No se encontró uno con machine learning, Sentinel-2 y café en Alto Mayo | **Sí.** Sigue el consejo de Alex y ya hay datos |
| B. Predecir dónde se deforestará | Rojas (2021) para toda la Amazonía peruana; Ball (2021) en Madre de Dios y Junín | Poco espacio: ya está bastante trabajado | Segunda opción |
| C. Clasificar la causa de la pérdida (café, pasto, otros) | Pišl (2024), a escala tropical y sin distinguir cultivos | Mucho por hacer en el Perú | No por ahora: faltan etiquetas de causa |
| D. Separar café bajo sombra de bosque | Escobar-López (2022) en México; Medina (2026) en el norte del Perú | Alto Mayo | No por ahora: exige puntos de campo |

**Tema que recomiendan los papers:** la opción A, enfocada en la pérdida que los mapas Landsat no ven.

**Los tres argumentos más fuertes**
1. En tres zonas piloto del Perú, una de ellas en San Martín, el 33.26 % de la deforestación detectada con Sentinel-1 no aparecía en las alertas basadas en Landsat (Vargas et al., 2021).
2. En la Amazonía peruana, Random Forest rindió mejor con Sentinel-2 que con Landsat: F1 de 0.88 frente a 0.77, en tala selectiva (Bousfield et al., 2026).
3. El café con mucha sombra se confunde con bosque intervenido (Escobar-López et al., 2022).

Registro de búsqueda del 15 de diciembre de 2026. "Lectura" indica cuánto se revisó de verdad; antes de citar un estudio en la propuesta de enero, hay que leerlo completo.

## Deforestación con machine learning
1. **Tapia Catacora, P. C. (2023).** *Detección de deforestación de bosques en imágenes satelitales con redes neuronales convolucionales.* Tesis doctoral, UNA Puno. [PDF](https://repositorio.unap.edu.pe/server/api/core/bitstreams/4a7d674b-6939-4ec0-80ae-88e4a3f10887/content). Lectura: resumen y búsqueda en el texto.
2. **Bousfield et al. (2026).** *Mapping low-intensity selective logging across the Peruvian Amazon.* Environmental Research Letters, 21, 034013. [DOI](https://doi.org/10.1088/1748-9326/ae3787). Lectura: parcial.
3. **Reading et al. (2024).** *Due Diligence for Deforestation-Free Supply Chains with Copernicus Sentinel-2 Imagery and Machine Learning.* Forests, 15(4), 617. [DOI](https://doi.org/10.3390/f15040617). Lectura: parcial.

## Café, agroforestería y norma europea
4. **Jiang et al. (2026).** *Tree crop mapping of South America reveals links to deforestation and conservation.* Preprint. [arXiv](https://arxiv.org/abs/2602.17372). Lectura: parcial.
5. **Beyer et al. (2025).** *Assessing the Suitability of Available Global Forest Maps as Reference Tools for EUDR-Compliant Deforestation Monitoring.* Remote Sensing, 17(17), 3012. [DOI](https://doi.org/10.3390/rs17173012). Lectura: parcial.
6. **Ørtenblad et al. (2026).** *Navigating the new EU deforestation regulation in the coffee industry.* Land Use Policy, 164, 107965. [DOI](https://doi.org/10.1016/j.landusepol.2026.107965). Lectura: solo resumen.
7. **Medina et al. (2026).** *Integration of sentinel optical and radar data in Google Earth Engine for mapping small complex agroforests of shade-grown coffee in northern Peru.* Geocarto International, 41(1). [DOI](https://doi.org/10.1080/10106049.2025.2596243). Lectura: solo ficha.

## Calidad de los mapas de pérdida
8. **Potapov et al. (2014).** *National satellite-based humid tropical forest change assessment in Peru in support of REDD+ implementation.* Environmental Research Letters, 9, 124012. [DOI](https://doi.org/10.1088/1748-9326/9/12/124012). Lectura: parcial.
9. **Milodowski et al. (2017).** *Forest loss maps from regional satellite monitoring systematically underestimate deforestation in two rapidly changing parts of the Amazon.* Environmental Research Letters, 12, 094003. [DOI](https://doi.org/10.1088/1748-9326/aa7e1e). Lectura: resumen.
10. **Kinnebrew et al. (2022).** *Biases and limitations of Global Forest Change and author-generated land cover maps in detecting deforestation in the Amazon.* PLOS ONE, 17(7), e0268970. [DOI](https://doi.org/10.1371/journal.pone.0268970). Lectura: resumen.

## Validación espacial
11. **Ploton et al. (2020).** *Spatial validation reveals poor predictive performance of large-scale ecological mapping models.* Nature Communications, 11, 4540. [DOI](https://doi.org/10.1038/s41467-020-18321-y). Lectura: parcial.
12. **Roberts et al. (2017).** *Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure.* Ecography, 40, 913-929. [DOI](https://doi.org/10.1111/ecog.02881). Lectura: solo resumen.

## Segunda búsqueda: estudios para definir el tema
13. **Vargas et al. (2021).** *Sentinel-1 Data to Support Monitoring Deforestation in Tropical Humid Forests.* Open Science Journal, 6(4). [PDF](https://osjournal.org/ojs/index.php/OSJ/article/download/2825/393/0). Con autores del SERFOR. Lectura: resumen y partes del texto.
14. **Rojas et al. (2021).** *Deforestation risk in the Peruvian Amazon basin.* Environmental Conservation, 48(4), 310-319. [DOI](https://doi.org/10.1017/S0376892921000291). Maxent; el 73.2 % de las alertas de 2020 cayó en zonas de riesgo alto o muy alto. Lectura: resumen.
15. **Ball et al. (2021).** *Using deep convolutional neural networks to forecast spatial patterns of Amazonian deforestation.* Preprint. [DOI](https://doi.org/10.1101/2021.12.14.472442). Madre de Dios y Junín. Lectura: parcial.
16. **Chavez Cruz et al. (2026).** *Land Use and Land Cover Change Associated with Coffee Production in Amazonas, Peru.* Land, 15(3), 368. [DOI](https://doi.org/10.3390/land15030368). Random Forest con Landsat en Ocumal. Lectura: parcial.
17. **Pišl et al. (2024).** *Mapping drivers of tropical forest loss with satellite image time series and machine learning.* Environmental Research Letters, 19, 064053. [DOI](https://doi.org/10.1088/1748-9326/ad44b2). Lectura: parcial.
18. **Escobar-López et al. (2022).** *Identifying Coffee Agroforestry System Types Using Multitemporal Sentinel-2 Data and Auxiliary Information.* Remote Sensing, 14(16), 3847. [DOI](https://doi.org/10.3390/rs14163847). Chiapas, Random Forest, exactitud de 95 %. Lectura: casi completa.
19. **Doblas Prieto et al. (2023).** *Inter-comparison of optical and SAR-based forest disturbance warning systems in the Amazon.* International Journal of Remote Sensing, 44(1), 59-77. [DOI](https://doi.org/10.1080/01431161.2022.2157684). Lectura: resumen.
20. **Jelas et al. (2024).** *Deforestation detection using deep learning-based semantic segmentation techniques: a systematic review.* Frontiers in Forests and Global Change, 7, 1300060. [DOI](https://doi.org/10.3389/ffgc.2024.1300060). Lectura: parcial.
21. **Yang et al. (2025).** *Mapping forest-agroforest frontiers in the Peruvian Amazon with deep learning and PlanetScope satellite data.* Ecological Informatics, 86, 103034. [DOI](https://doi.org/10.1016/j.ecoinf.2025.103034). **Prioridad para leer:** es de los más cercanos y no se pudo abrir. Lectura: solo ficha.

## Datos y norma
- [Hansen/UMD Global Forest Change v1.13](https://storage.googleapis.com/earthenginepartners-hansen/GFC-2025-v1.13/download.html): pérdida 2001-2025, 30 m. Mide pérdida de cobertura, no deforestación.
- [JRC Global Forest Cover 2020](https://publications.jrc.ec.europa.eu/repository/handle/JRC142855): bosque en 2020, 10 m.
- [Fechas de la norma europea](https://green-forum.ec.europa.eu/nature-and-biodiversity/deforestation-regulation-implementation_en), Comisión Europea.
- [Cifras del café en el Perú](https://agraria.pe/noticias/exportaciones-peruanas-de-cafe-sumaron-us-131-3-millones-ent-42180), Agraria.pe.
