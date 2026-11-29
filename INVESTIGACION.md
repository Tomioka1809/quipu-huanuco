# Búsqueda de antecedentes: competiciones, artículos, métodos y experimentos

> Búsqueda web del 2026-11-28 (~03:00). Etiquetas de evidencia: **[LEÍDO]** = se leyó el texto completo o la
> sección relevante; **[RESUMEN]** = solo resumen, noticia o abstract; **[NO VERIFICADO]** = afirmación ajena
> sin revisión ni réplica.

## 1. Competiciones o problemas parecidos

| Competición / problema | Objetivo | Parecido con el nuestro | Qué nos sirve | Evidencia |
|---|---|---|---|---|
| No se encontró ninguna otra competición de quipus | — | — | La hackatón del Quipu parece ser la primera | búsqueda negativa |
| Vesuvius Challenge (2023-2026, más de 2 M USD) | Leer papiros carbonizados con ML | Bajo en método, alto en formato: datos difíciles y premio por hito | Criterio de aceptación numérico fijado antes (85 % de caracteres), código auditado y reproducido por terceros | [RESUMEN] |
| Kaggle: Vesuvius Ink Detection y Surface Detection | Segmentación con etiquetas | Bajo: allí sí hay etiquetas | — | [RESUMEN] |
| Escrituras no descifradas (Lineal A, Indo, Rongorongo; repo `takzen/undeciphered`) | Hallar estructura no aleatoria sin clave bilingüe | **Alto**: corpus chico, sin verdad conocida, riesgo de pescar patrones | Su advertencia es la nuestra: muchos "hallazgos" vienen de la forma de recolectar los datos o de probar demasiadas hipótesis | [RESUMEN] |
| Medrano y Urton 2018, valle de Santa | Emparejar quipus con un documento colonial | **Muy alto**: documento + quipu, igual que Huánuco + corpus | Emparejaron por estructura (132 grupos ↔ 132 tributarios) y luego por valores | [RESUMEN] |

## 2. Artículos relevantes

| Artículo | Qué hicieron | Resultado | Relación con nosotros | Evidencia |
|---|---|---|---|---|
| Medrano y Urton (2018), *Ethnohistory* 65(1) | Seis quipus del valle de Santa contra un padrón de 1670 | Suma de la primera cuerda ≈ tributo; anclaje recto/verso ≈ mitad (hanan/hurin) | El precedente de "documento ↔ quipu". Nuestro modelo usa anclaje V en todas las cuerdas | [RESUMEN] |
| Medrano y Khosla (2024), *Latin American Antiquity* | Relaciones de Ascher (sumas internas) en 650 quipus | ≥ 74 % tienen relaciones de suma; reunieron un quipu roto por aritmética | Las relaciones de suma son la regla, no la excepción. Nuestros "totales" podrían ser cuerdas suma genéricas | [RESUMEN] |
| Contreras (2026), arXiv 2607.00185 | 27 rasgos, UMAP + HDBSCAN, XGBoost, SHAP sobre OKR (619) | 3 clusters; F1 del estilo Inka imperial 0.86; torsión como rasgo principal. **Sin nulo de permutación** | Lección: un clustering necesita un nulo; el reanálisis de la misma autora (2026b) lo agrega | [LEÍDO] |
| Contreras (2026), arXiv 2610.38580 (reanálisis con KFG, 650) | Repite el análisis con nulos de permutación y gaussiano | **El clustering global no supera el nulo.** El tamaño explica el 42-70 % de la varianza. El prefijo (AS, UR, HP…) identifica al **catalogador**, no un sitio. Un resultado no se reprodujo en otra máquina | **Muy relevante**: dos sesgos que podrían afectar nuestros candidatos (tamaño y catalogador) | [LEÍDO, partes] |
| Urton y Chu (2015), Inkawasi | Quipus de un almacén; ecuaciones a = b + c con b fijo; quipus pareados | Registros duplicados o de doble control | Explica nuestro exceso de grupos paralelos (E2, E5) | [RESUMEN] |
| Urton (2017), *Khipu archives: duplicate accounts* | Cuentas duplicadas entre quipus | Copias entre quipus de un mismo archivo | Idem | [RESUMEN] |
| Thompson (2024) | Dos quipus del norte de Chile (1800 y 600 cuerdas) | Uno resume y redistribuye al otro (10×7 ↔ 7×10) | Busca la relación **entre** quipus, no dentro de uno solo | [RESUMEN] |
| Julien (1988), *How Inca decimal administration worked* | Analiza el quipu chupacho a partir de la transcripción española | Explica la asignación de tributo por unidades decimales | Es **nuestra misma fuente** (Huánuco). Sirve para la pregunta 620 contra 800 | [RESUMEN] · leer |
| Hyland (2017), quipus de Collata | Signos por color, fibra y torsión; lectura fonética de linajes | 95 signos; 2 nombres leídos | Usó el documento + la comunidad como clave. El color sí importa allí | [RESUMEN] |
| Clindaniel (2019), tesis Harvard | Gramática de signos no numéricos (color, seriación, bandas) | Patrones de color por grupo | Para rehacer el puntaje de color, que hoy no discrimina | [RESUMEN] |
| FitzPatrick (2026), *Knot Tricks* | Teoría de nudos aplicada a quipus | — | Poco aplicable a la pregunta 2 | [RESUMEN] |
| K-CAT (Khipu Computational Toolkit) | Toolkit abierto sobre OKR | 26.3 % con sumas (otra definición que el 74 %) | Advierte que la definición cambia la cifra (R3) | [RESUMEN] |
| "Cracking the Khipu" (alba-project) | Lectura silábica por fuerza bruta (46 512 mapeos) | — | Ejemplo de búsqueda sin corrección. No usar como referencia | [NO VERIFICADO] |

## 3. Metodologías encontradas y si nos sirven

| Método | Quién lo usó | ¿Sirve para la pregunta 2? | Por qué |
|---|---|---|---|
| Emparejar documento ↔ quipu por estructura y luego por valores | Medrano y Urton | **Sí, ya es nuestro enfoque** | La firma es exactamente eso |
| Relaciones de suma de Ascher | Ascher; Medrano y Khosla | **Sí, como control** | Saber si nuestros "totales" son sumas genéricas |
| Clustering (UMAP + HDBSCAN) | Contreras | No | Sin etiquetas positivas y, según el reanálisis, no supera el nulo |
| Clasificador supervisado (XGBoost) | Contreras | No | Solo hay 1 positivo (QU1001) |
| Nulos de permutación y gaussiano para cada afirmación | Reanálisis KFG | **Sí, ya lo hacemos** | Coincide con nuestro diseño (nulo de cuerdas y de grupos) |
| Controlar tamaño y catalogador (OLS con VIF) | Reanálisis KFG | **Sí, falta hacerlo** | Podría explicar parte de nuestros candidatos |
| Relación entre quipus (resumen ↔ detalle, duplicados) | Thompson; Urton y Chu | **Sí, como extensión** | Un "género Huánuco" podría estar repartido en dos quipus |
| Criterio fijo antes + auditoría y reproducción por terceros | Vesuvius Challenge | **Sí, ya lo hacemos** (tags) | Falta un "reproducir todo con un comando" |
| Fuerza bruta contra diccionario | alba-project | No | Comparaciones múltiples sin control |

## 4. Experimentos propuestos ("lo mismo, pero ajustado a nuestro caso")

| ID | Experimento | Inspirado en | Qué lo falsaría | Costo | Prioridad |
|---|---|---|---|---|---|
| X1 | **Sesgo de catalogador:** ¿las 89 fichas y la lista del embudo se concentran en un catalogador (UR, AS…), controlando por tamaño? Regresión logística: pasa ~ log(cuerdas) + catalogador + % de datos faltantes | Reanálisis KFG | Si el catalogador no es significativo, el sesgo no explica los candidatos | ~30 min | **Alta** |
| X2 | **Totales = cuerdas suma:** en los candidatos, ¿S1 y S2 son la suma (o un múltiplo) de su mitad? En Huánuco no lo son (500 frente a 2000) | Ascher; Medrano y Khosla | Si los totales de los candidatos son sumas, no son "totales tipo Huánuco" sino sumas genéricas | ~30 min | **Alta** (el análisis de cuerdas suma pendiente) |
| X3 | **Tamaño:** ¿la probabilidad de pasar crece con el número de cuerdas más allá de lo que el nulo por ficha ya corrige? | Reanálisis KFG | Si no crece, el nulo por ficha está calibrado | ~15 min | Media |
| X4 | **Huánuco repartido en dos quipus:** buscar pares de fichas (mismo sitio) donde una tiene la mitad estatal y otra la local | Thompson; Urton | Si no aparecen más pares que en un nulo de emparejamiento aleatorio, no hay evidencia | 2-3 h | Baja (después de la entrega) |
| X5 | **Leer Julien (1988):** cómo interpreta el quipu chupacho y qué cifras usa | Julien | Si su lectura coincide con Murra (620), la de Rojas es la atípica | lectura | **Alta** para el checkpoint con Rojas |
| X6 | **Reproducibilidad:** script único que regenere todos los números de RESULTADOS desde cero, con `uv.lock` fijado | Vesuvius; KFG (no reproducible entre máquinas) | Si algún número cambia, hay un problema de entorno | ~45 min | Media-alta |
| X7 | **Color con la gramática de Clindaniel:** puntuar bandas y seriación en lugar de la frontera de color | Clindaniel | Si el modelo sigue sin distinguirse del azar en color, se descarta el color | 1-2 h | Baja |

**Lo que más importa para la entrega:** X1 y X2, porque podrían debilitar o reforzar la lista del embudo, y X5
para la conversación con Rojas.

## Fuentes

- Medrano y Urton 2018: https://read.dukeupress.edu/ethnohistory/article-abstract/65/1/1/133085/Toward-the-Decipherment-of-a-Set-of-Mid-Colonial
- Medrano y Khosla 2024: https://www.cambridge.org/core/journals/latin-american-antiquity/article/abs/how-can-data-science-contribute-to-understanding-the-khipu-code/E2D0E68A0515F3F9582A23C63693F4CE
- Contreras 2026a: https://arxiv.org/html/2607.00185v1 (código: https://github.com/propuesta_publica)
- Contreras 2026b: https://arxiv.org/pdf/2610.38580 (código: https://github.com/khipufieldguide/data-science-k)
- Inkawasi: https://www.sciencenews.org/article/khipus-knotted-cords-incas-taxes · https://www.doaks.org/newsletter/un-knotting-the-past-gary-urton-on-a-new-khipu-archive-at-inkawasi-peru
- Cuentas duplicadas: https://cambridge.org/core/journals/latin-american-antiquity/article/khipu-archives-duplicate-accounts-and-identity-labels-in-the-inka-knotted-string-records/019D70304BF1E88E4CE6F2EBBAAD597E
- Thompson 2024: https://findanexpert.unimelb.edu.au/news/94927-the-incas-used-mysterious-stringy-objects-called-%E2%80%98khipus%E2%80%99-to-record-data.-we-just-got-a-step-closer-to-understanding-them
- Julien 1988 (citada en): https://www.scribd.com/document/277856476/UrtonBrezine-Inka-Power
- Hyland: https://news.st-andrews.ac.uk/archive/lost-writing-of-the-inkas-discovered/
- Clindaniel 2019: https://www.academia.edu/98159668/Toward_a_Grammar_of_the_Inka_Khipu_Investigating_the_Production_of_Non_numerical_Signs
- FitzPatrick 2026: https://www.cambridge.org/core/product/41EA129948DF7555A99F4B11E57C30F5/core-reader
- K-CAT: https://adafieno.github.io/khipu-computational-toolkit/docs/FAQ.html
- Vesuvius: https://scrollprize.org/grandprize · https://scrollprize.org/winners
- Escrituras no descifradas: https://github.com/takzen/undeciphered
- MIT Khipu Research Group: https://projects.csail.mit.edu/khipu/

## 5. Otros de la hackatón (lectura de README públicos, 28-nov ~12:00)

Solo se leyeron los README públicos en GitHub. No se descargó código ni datos de otros. Si algo de esto
se usa en la entrega, se cita. Nuestros análisis X8 (Incahuasi) y E2 (paralelismo) son anteriores a esta lectura:
ver los commits 3b5423b y anteriores.

| Repo | Pregunta | Enfoque | Coincidencias con lo nuestro |
|---|---|---|---|
| propuesta_publica | 3 (y 2) | Filtro de números redondos (≥ 80 % múltiplos de 10: 13 de 445); regla compuesta (balance de dos bloques, pares iguales, color, dos cuerdas finales); permutación de cuerdas + BH | "Que dos bloques sumen parecido, por sí solo, es coincidencia aritmética" (coherente con E5) |
| propuesta_publica propuesta pública-etno26 | 2 | Ventanas de 26 cuerdas; reparto E/(E+L) ± 20 pp; 8 relaciones de valor, proporciones de 6 subtotales y color; nulos con búsqueda repetida + Holm | Parecido a la v3 del compañero (perfil de 6 subtotales) |
| propuesta_publica | (sin declarar en el README) | Taxonomía de fichas; nulo de grupos intactos; top 5 QU0552, QU0184, QU0242, QU0051, QU0032 | Restas fijas en Incahuasi (6/29 frente a 0/558; nuestro X8: 29 % frente a 1 % de los grupos); pares duplicados (nuestro E2); clustering sin escuelas naturales (nuestro E3 y la literatura); **QU0244: resumen interno V → R** (G6 = 2018 = #57) y paquete físico de Leymebamba QU0242 / QU0241 / QU0244 |

**Lectura:** los top 5 de los no se solapan con el nuestro (embudo) ni con la v3. Eso refuerza que, con
este corpus, la lista de candidatos depende del método, mientras que las conclusiones negativas y las
estructurales (copias, fórmula de Incahuasi) coinciden entre.

### 5b. Más repos de (búsqueda por términos y por nombre de equipo, 28-nov ~12:30)

Misma regla: solo se leyeron los README y las listas de archivos.

| Repo | Equipo | Enfoque | Resultado que reportan |
|---|---|---|---|
| propuesta_publica propuesta pública | — | Pregunta 2. Puntaje posición / valor / color con pesos 45 / 35 / 20; permutación + BH sobre 578 fichas | Top 5: QU0175, QU0329, QU0537, QU0550, QU0192. Ninguno con q ≤ 0.05. Sensibilidad a los pesos: 3 de 5 estables |
| propuesta_publica | — | Preguntas 3 y 2. Dos bloques de ≈ 2000 (valores fijos); permutación; prueba global | Ningún exceso (p ≈ 1). **Su control positivo falla** (QU1001, p = 0.85); el mejor es QU0342, p ≈ 0.02, que no sobrevive a la corrección |
| propuesta_publica | una propuesta pública | Visor; "firma v2" con las proporciones 800 : 700 : 800 : 580 : 500 : 500, patrones y color; "8 ataques" | (no está en el README) |
| propuesta_publica | — | Explorador en Laravel; las 3 preguntas | (no está en el README) |
| propuesta_publica | — | Por ahora solo documentación de consulta | — |
| propuesta_publica, propuesta_publica, propuesta_publica | ver §5 | | |
| propuesta_publica, propuesta_publica, Ficapro543/Hackaton-Khipu | — | Vacíos o solo README | — |
| propuesta_publica propuesta pública (leído 28-nov ~20:35) | una propuesta pública | Visor web; integridad ≥ 85 % sin imputar nulos; puntaje con proporciones del modelo (51.55 % "bipartición estatal" = 2000/3880; 25.77 % "cierre" = 1000/3880) más coseno y ANOVA; 1000 permutaciones **de cuerdas** | Top 5: QU0507, QU0064, QU0269, QU0300, QU0479 (p 0.001-0.038). En nuestro detector integrado: QU0507 y QU0064 no tienen la estructura del modelo (p = 1; tienen 22 y 21 cuerdas); QU0269 p = 1; QU0300 p = 0.63; QU0479 p = 0.26. **QU0479 es la pareja de cuentas de QU0501** (X30) y QU0269 tiene pareja en QU0442. Su nulo baraja cuerdas sueltas, que según E5 infla los p |

**Lectura conjunta:**
- Ningún equipo reporta un candidato que sobreviva a la corrección por comparaciones múltiples.
- Los top 5 no se solapan entre.
- Las reglas de "valores fijos" (2000 / 1880) fallan el control positivo (propuesta_publica).
- Varios usan el perfil de 6 proporciones, como la v3. Nuestro embudo (forma, sin proporciones fijas, con mitades distintas y nulo de grupos) es distinto a todos.

**Nota:** un repo declara incluir `public/quipus.json` con datos de la base Medium. **No se descargó.** Usar datos
de terceros podría violar §8 y §15.
