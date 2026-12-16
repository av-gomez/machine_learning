# Sustento de la propuesta (para uso del grupo, no se entrega)

**Integrantes:** Amanda Valery Gomez Flores (20212030) y Jhanela Luz Carhuaz Fuster (20205860)

## 1. Qué dijo Alex Quispe (clase de Python, 29:48 a 30:45)
- Usar modelos de machine learning que ya existen para identificar áreas deforestadas, con imágenes Sentinel.
- Buscar los papers de deforestación y probar con los polígonos donde ya se sabe que la hubo.
- El proyecto "es muy bueno" y, en términos de política, "es muy necesario".
- El Estado ya paga consultorías por esto. Sugirió abrir el código, aunque también dijo que se puede cobrar.

## 2. Qué pidió el profesor Coronado (clases 1, 3 y 4)
| Recomendación | Dónde | Cómo se aplicó |
|---|---|---|
| Propuesta viable y relevante, con suficientes observaciones | Clase 1, 0:59 | Conteo real de celdas |
| Datos reales, de preferencia del Perú; no sintéticos | Clase 1, 1:22 | Fuentes públicas reales |
| Decir qué variable se predice, qué base y cuántas observaciones | Clase 1, 1:11 | Incluido |
| Justificar por qué ese método | Clase 1, 1:21 | Incluido |
| Validación cruzada K-Fold y, aparte, un conjunto de prueba que no se toca | Clase 4, 2:20 y 2:27 | Incluido |
| Lasso y Ridge: hay herramientas más potentes; suelen usarse en etapas intermedias | Clase 4, 3:03 | Lasso solo como base |
| No interpretar el tamaño ni el signo de los coeficientes de Lasso | Clase 4, 3:04 | Tenerlo en cuenta al exponer |
| Usar la IA para aprender y poder detectar sus errores | Clase 1, 0:46 | Dominar cada decisión |

**En la exposición** (13 min más 7 de preguntas) preguntará por el tema, los datos y la herramienta. Dio este ejemplo: ¿en qué se diferencia Random Forest de bagging?

### Última clase (clase 8, 13 de diciembre, 0:14 a 0:28)
| Instrucción | Cómo se aplicó |
|---|---|
| Una cara, máximo dos | Unas 650 palabras |
| Una variable con cerca de 1 % de casos no es viable; alrededor de 22 % sí se puede trabajar | Se entrena solo con Alto Mayo (18 %); Puno (1.4 % y 2.2 %) queda para explorar |
| Explorar antes la variable dependiente | Conteo real incluido |
| Datos que existan y se puedan obtener | Fuentes públicas |
| No confundir un tema relevante con un algoritmo útil (ejemplo: predecir anemia cuando ya hay una prueba rápida) | Sección "Utilidad concreta", con comparación directa contra Hansen |
| Uso de política | Priorizar visitas de campo |
| Respuesta: viable, inviable o incierto | - |
| Exposición: 10 a 12 minutos, unas 12 diapositivas, poco texto | Para enero |
| Usarán herramientas para detectar textos hechos con IA. Lo peor es enviar algo sin leerlo; hay que poder defender cada cosa | Reescribir con palabras propias y repasar cada decisión |

**Clave para el método (clase 8, 1:57 a 1:58)**
- Si una propuesta trabaja con imágenes y usa Random Forest, para él es señal de no estar al tanto del estado del arte. Para imágenes corresponden las redes convolucionales.
- También dijo que los transformers visuales existen, pero que no se ha visto que sean sistemáticamente mejores.
- Por eso la versión 2 usa una CNN como modelo principal y Random Forest solo como referencia.

**Métricas (clase 5, 2:20 a 2:53; clase 6, 0:25 a 0:28)**
- Precisión: cuando el falso positivo es costoso. Recall: cuando el falso negativo es costoso. F1: cuando importan ambos o hay desbalance.
- En la exposición espera que se justifique la métrica según el tema.

**Cierre de la clase 8 (2:48 a 2:50)**
- La idea general es el 15 y la dirigida el miércoles 16. Las respuestas son: viable, no viable o incierto; si es incierto, dirá qué falta.
- El primer día (6 de enero) suelen exponer primero quienes ya tenían la idea viable y bien definida.
- Son 10 minutos de exposición y unos 4 de comentarios (al inicio de la clase dijo entre 10 y 12).
- Poner algo que no se puede explicar "al mínimo detalle" implica nota baja.
- Para imágenes recomendó redes convolucionales (2:45).

La búsqueda en las clases 1, 3 y 4 fue por temas, no una lectura completa. De la clase 8 se leyeron las instrucciones. Faltan el resto de la 8 y las clases 2, 5, 6 y 7.

## 3. Literatura
| Estudio | Qué hizo | Resultado útil | Lectura |
|---|---|---|---|
| Tapia Catacora (2023), tesis doctoral, UNA Puno | U-Net con Landsat 8, Amazonía de Puno y Madre de Dios | Precisión de 98.6 % en prueba. **Antecedente más cercano**; no menciona café, Sandia ni Carabaya | Resumen y búsqueda en el texto |
| Bousfield et al. (2026), ERL 21, 034013 | Random Forest, tala selectiva, Amazonía peruana | F1: 0.88 con Sentinel-2 y 0.77 con Landsat | Parcial |
| Reading et al. (2024), Forests 15(4), 617 | Random Forest y Sentinel-2 para la norma europea | Exactitud de usuario: 96.5 % en Guatemala y 93.5 % en Brasil | Parcial |
| Jiang et al. (2026), arXiv:2602.17372 (preprint) | Cultivos arbóreos en Sudamérica | Los mapas suelen clasificar agroforestería como bosque; riesgo de falsas alertas | Parcial |
| Beyer et al. (2025), Remote Sensing 17(17), 3012 | Revisión de 21 mapas globales | Ninguno distingue bien bosque de otros sistemas con árboles | Parcial |
| Ørtenblad et al. (2026), Land Use Policy 164, 107965 | Café y norma europea | Riesgo de detectar deforestación falsa en café bajo sombra | Solo resumen |
| Medina et al. (2026), Geocarto International 41(1) | Café bajo sombra en el norte del Perú, Sentinel-1 y 2 | Muestra que también se usa radar | Solo ficha y buscador |
| Potapov et al. (2014), ERL 9, 124012 | Pérdida de bosque en el Perú, Landsat | Exactitud de productor 75.4 %: omite cerca de 25 % de la pérdida | Parcial |
| Milodowski et al. (2017), ERL 12, 094003 | Evalúa mapas globales en la Amazonía de Brasil | Subestiman pérdidas menores de 2 ha | Resumen |
| Ploton et al. (2020), Nat. Commun. 11, 4540 | Validación espacial, biomasa en África central | R² baja de 0.53 (al azar) a 0.14 (espacial) | Parcial |
| Roberts et al. (2017), Ecography 40, 913-929 | Validación con datos dependientes | Recomienda validación por bloques | Solo resumen |

Antes de la propuesta de enero hay que leer completos los que se citen.

## 4. Conteo de observaciones
Calculado con los mapas de `proyecto/datos/recortes`. Celdas de 11 × 11 píxeles (cerca de 1 ha) con al menos 50 % de bosque en 2020.

| Zona | Celdas con bosque | Con pérdida (25 % o más) | Porcentaje |
|---|---|---|---|
| Sandia | 43 744 | 949 | 2.2 % |
| Carabaya | 25 754 | 349 | 1.4 % |
| Alto Mayo | 16 367 | 2 992 | 18.3 % |
| **Total** | **85 865** | **4 290** | **5.0 %** |

- El 25 % es un criterio propio. Con 10 % serían 5 966 celdas (6.9 %). Conviene probar ambos.
- Alto Mayo concentra el 70 % de los casos y es la única zona con suficiente variación para entrenar.

## 5. Pendientes
- Descargar las bandas de Sentinel-2. Hoy solo hay imágenes JPG, que no sirven como predictores.
- Etiquetar a mano la muestra de prueba.
- Si se entrena con Hansen, el modelo puede copiar sus errores. Por eso la prueba final debe ser independiente.
