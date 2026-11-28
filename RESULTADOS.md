# Resultados: quipus tipo Huánuco

> **Respuesta final del equipo: [`RESPUESTA.md`](RESPUESTA.md)** (detector integrado, 28-nov 13:42). Este documento queda como
> registro de una etapa anterior.

> Estado al 2026-11-28. Cada número indica de qué archivo sale. Etiquetas: **[CONGELADO]** = salió de una
> firma congelada con tag de git antes de evaluar el corpus; **[EXPLORATORIO]** = análisis posterior a ver un
> resultado, que sirve para interpretarlo, no para reemplazarlo.

## Respuesta corta

1. **La forma estricta de Huánuco no aparece en el corpus.** Firma v1: 0 de 398 fichas evaluables
   (esperado por azar 0.34). [CONGELADO · `resultados/corpus.json`]
2. **El núcleo flexible aparece más de lo que el azar de cuerdas explica**: dos grupos consecutivos con sumas
   parecidas y orden decreciente, con o sin totales. Firma v2: 89 fichas; p corregido por la búsqueda < 0.0001.
   [CONGELADO · `resultados_v2/corpus.json`]
3. **Ese exceso no es específico del género Huánuco.**
   - La mayoría de los candidatos son grupos paralelos (52 de 89): registros repetidos o pareados, como los de
     doble control de Inkawasi. [EXPLORATORIO E2]
   - Con mitades no paralelas, el exceso sigue frente al nulo de cuerdas (p global 0.006), pero **desaparece
     frente al nulo de grupos** (p global 0.19), que conserva el contenido de cada grupo. [EXPLORATORIO E5]
4. **Respuesta a la pregunta 3:** en este corpus, las correspondencias con la forma de Huánuco que van más allá
   de la composición de los grupos **no se distinguen del azar**. Lo que sí es regular, y no casual, es el
   paralelismo entre grupos consecutivos.
5. **Respuesta a la pregunta 2:** QU0485 (Incahuasi), QU0392 (Ica), QU0431 (Pachacamac), QU0501 (Incahuasi)
   y QU0231 (Leymebamba). Salen del embudo de §0: tienen la forma, sus mitades no son copias y su forma es la
   menos explicable por el azar (p con nulo de grupos entre 0.009 y 0.049). **Ninguno sobrevive a la
   corrección por comparaciones múltiples**: son candidatos para revisión arqueológica, no hallazgos
   confirmados. El top 5 de la firma congelada (§2) se muestra por transparencia, pero no es la respuesta
   porque está dominado por grupos paralelos.
6. **Dos candidatos de Leymebamba (Laguna de los Cóndores)** se parecen cualitativamente al modelo:
   - **QU0231**: mitades muy desiguales en cuerdas (razón 5.5; Huánuco 2.5) y sumas parecidas (1718 contra 1812).
   - **QU0244** (UR015): valores en centenas, **dos totales de 500 y 500** y anclaje verso como el modelo
     (p con nulo de grupos 0.059).
   En esa colección, otro quipu (UR6) fue interpretado por Urton como censo de tributarios. [EXPLORATORIO · FUENTES.md]
7. **Pruebas de robustez (Ronda 2, §7):**
   - los 5 del embudo no son la fórmula de almacén de Inkawasi (X8);
   - sus totales no son cuerdas suma (X2);
   - no hay sesgo de catalogador (X1′);
   - el resultado no depende de un sitio (X9);
   - los números se reproducen desde cero (X6).

   **QU0231 (Leymebamba)** es el único candidato con cuatro señales independientes: está en el top 5 del
   embudo, sus sumas están a ~10 % de los valores del modelo (X10), es el 9.º vecino más cercano de QU1001 por
   rasgos globales (E3b) y el 14.º de 398 por alineamiento de secuencias (E6). [EXPLORATORIO]
8. **El resultado negativo es informativo (X13):** al plantar quipus tipo Huánuco con hasta 20 % de diferencia
   en quipus reales, el embudo los detecta en el 92-100 % de los casos (lectura de Rojas), con 1.7 % de falsos
   positivos. Si el género existiera en el corpus, lo habríamos visto. Los 6 quipus con p ≤ 0.05 son los que se
   esperan por falsos positivos (≈ 6.8). [EXPLORATORIO, pre-registrado]
9. **Un segundo método independiente coincide con el embudo:** el alineamiento de secuencias (E6, con las
   tres variables que recomienda Rojas) pone 8 de la lista del embudo entre sus 30 primeros, frente a 3.8
   esperados (p = 0.023). Con un nulo de grupos tampoco muestra exceso global (E6b), lo que confirma la
   conclusión de E5. [EXPLORATORIO]

## 0. Cómo elegimos los 5: el embudo

Un quipu **representa** el género Huánuco si cumple tres condiciones:

1. tiene la forma;
2. se parece en lo que distingue a Huánuco: mitades de contenido distinto (estatal frente a local), no una
   copia del mismo registro;
3. esa forma no aparece por casualidad.

| Paso | Filtro | Quedan | Fuente | Etiqueta |
|---|---|---|---|---|
| 0 | Fichas con cuerdas y datos suficientes | 398 | `resultados/fichas.csv` | — |
| 1 | Tienen la forma (pasan alguna variante de la firma v2) | 89 | `resultados_v2/fichas.csv` | CONGELADO |
| 2 | Tienen un candidato con mitades **no paralelas** (no "mismo largo y similitud ≥ 0.8") | 50 | `exploratorio/e4b_resultados/lista.csv` | EXPLORATORIO |
| 3 | Se ordenan por **p con nulo de grupos** (E5, 1000 permutaciones). p ≤ 0.05 | 6 | idem | EXPLORATORIO |
| 4 | Los 5 de menor p | **5** | idem | EXPLORATORIO |

**Qué es p:** se desordenan los grupos del propio quipu 1000 veces y se cuenta qué fracción de esas versiones
queda igual o más parecida a Huánuco que el quipu real. Si p es bajo, la forma no se explica por el contenido
de sus grupos. Usar p y no el puntaje bruto corrige que los quipus grandes, con muchas particiones posibles,
encuentren por suerte alguna casi perfecta.

**Por qué no basta el puntaje:** 4 de los 5 primeros de la firma congelada son grupos paralelos (el mismo
registro repetido), que pasan el paso 1 pero no el 2.

**Declaración:** el paso 2 se agregó **después** de ver que la firma v2 recuperaba sobre todo grupos paralelos
(BITACORA 00:20). Es una decisión posterior al resultado y se presenta como tal.

**Resultado:** QU0485 (0.009), QU0392 (0.042), QU0431 (0.043), QU0501 (0.049), QU0231 (0.049). El 6.º, QU0089
(0.050), queda fuera por una permutación de diferencia (50 frente a 49 de 1000). Detalle en §4.

## 1. Firma v1 (estricta) [CONGELADO]

| | Valor | Fuente |
|---|---|---|
| Fichas con cuerdas / evaluables | 587 / 398 | `resultados/fichas.csv` |
| Fichas que pasan | **0** | `resultados/corpus.json` |
| Esperado por azar (Σπᵢ) | 0.34 | idem |
| p_corpus | 1.0 | idem |
| Candidatos a reestudio (1 cuerda sin nudos) | 2 (QU0118, QU0267). Ninguno pasaría con valores de 0 a 5000 | `resultados/reestudio.csv` |

Causa principal: el filtro F2 (dos totales = grupos sueltos de una cuerda contiguos). Solo 85 fichas tienen siquiera
un par así. Ese filtro salió del CSV ilustrativo del modelo, no de la ficha física de Rojas.

Controles: Rojas p = 0.002; Murra p = 0.018 (el umbral se subió de 0.01 a 0.05 **después de verlo**, registrado);
negativos ✓; corpus sintético nulo p = 0.34 y con señal p = 4e-6.

## 2. Firma v2 (grilla de 9 variantes) [CONGELADO, posterior a la v1]

Nulo de cuerdas, 10 000 permutaciones, min-p de Westfall-Young. Fuente: `resultados_v2/corpus.json`.

| Variante | Pasan | Esperado | p |
|---|---|---|---|
| N1 (estricta) @ 0.10 / 0.20 / 0.30 | 0 / 0 / 0 | 0.09 / 0.34 / 0.54 | 1 |
| N2 (totales flexibles) @ 0.10 | 31 | 11.9 | 0.0001 |
| N2 @ 0.20 | 57 | 23.5 | 0.0001 |
| N2 @ 0.30 | 70 | 33.3 | 0.0001 |
| N3 (sin totales) @ 0.10 | 50 | 17.9 | 0.0001 |
| N3 @ 0.20 | 68 | 30.5 | 0.0001 |
| N3 @ 0.30 | 86 | 40.6 | 0.0001 |
| **p global corregido por la grilla** | | | **< 0.0001** |

Controles: Rojas p = 0.003; Rojas con 22-26 en un solo grupo p = 0.008 (falla N1 y pasa N2); Murra p = 0.046;
corpus sintético nulo p = 0.55 y con señal p = 0.0005.

**Top 5 congelado (por p_ficha)** · `resultados_v2/top.csv`, `resultados_v2/evidencia_top6.md`

| # | Ficha | Procedencia | Variante | p_ficha | Mitades (E2) |
|---|---|---|---|---|---|
| 1 | QU0485 | Incahuasi | N2@0.10 | 0.0001 | intermedio |
| 2 | QU0451 | Ica | N2@0.10 | 0.0001 | paralelo |
| 3 | QU0084 | desconocida | N3@0.30 | 0.0002 | paralelo |
| 4 | QU0501 | Incahuasi | N2@0.10 | 0.0003 | intermedio |
| 5 | QU0124 | entre Ica y Pisco | N2@0.30 | 0.0005 | paralelo |
| 6.º | QU0182 | Pachacamac | N3@0.10 | 0.0005 | paralelo |

**Ninguno de los 6 tiene mitades "distintas" como el modelo**: 4 son paralelas y 2 intermedias. El 5.º y el 6.º tienen el mismo p_ficha (0.0005). El desempate pre-registrado (nivel más estricto: N2 > N3)
pone primero a QU0124.

## 3. Qué tan específico es el exceso [EXPLORATORIO]

| ID | Pregunta | Resultado | Fuente |
|---|---|---|---|
| E1 | ¿Sobrevive a un nulo que baraja grupos enteros? | **Sí, reducido.** N3@0.10: 50 frente a 32.3 (antes 17.9); N2@0.10: 31 frente a 23.6. p global 0.001 | `exploratorio/e1_resultados/` |
| E2 | ¿Mitades paralelas o distintas? | 52 paralelas, 26 intermedias, 11 distintas (Rojas: distinto) | `exploratorio/e2_resultados/` |
| E3 | ¿Lo corrobora la similitud de rasgos globales? | **No.** 5 frente a 6.9 esperados en el top 30; p = 0.86 | `exploratorio/e3_resultados/` |
| E4 | Candidatos no paralelos que resisten el nulo de grupos | **INVALIDADA** por un bug de redondeo en los p por ficha de E1 (BITACORA 01:25) | `exploratorio/e4_resultados/` |
| E4b | Igual que E4, con el p correcto de E5 (nulo de grupos) | ver §4 | `exploratorio/e4b_resultados/` |
| E5 | ¿Exceso de arreglos **no paralelos**, con la restricción dentro del nulo? | Nulo de cuerdas: N2@0.20, 32 frente a 21.2; p global 0.006. Nulo de grupos: **p global 0.19** (mejor N3@0.10: 22 frente a 16.4, p = 0.054); por ficha, 0 con q ≤ 0.10 | `exploratorio/e5_resultados/` |
| — | Procedencia | Incahuasi sobrerrepresentada: 11 de 23 pasan (48 %, base 22 %) | `exploratorio/procedencia_v2.json` |

## 4. Lista exploratoria: mitades no paralelas (E4b)

Fichas con un candidato de mitades **no paralelas** (no "mismo largo y similitud ≥ 0.8"), ordenadas por p con
nulo de grupos (E5, 1000 permutaciones). Evidencia en `exploratorio/e4b_resultados/evidencia_top6.md`.
Ninguno tiene q ≤ 0.10 con BH sobre las 398 fichas evaluables.

| # | Ficha | Procedencia | Variante | p (grupos) | A / B | Totales | Razón de largo | Similitud |
|---|---|---|---|---|---|---|---|---|
| 1 | QU0485 | Incahuasi | N2@0.10 | 0.009 | 195 / 195 | 10 / 10 | 1.0 | 0.76 |
| 2 | QU0392 | valle de Ica, Callango | N2@0.30 | 0.042 | 36 / 26 | 4 / 5 | 1.0 | 0.76 |
| 3 | QU0431 | Pachacamac | N2@0.10 | 0.043 | 311 / 319 | 20 / 20 | 1.0 | 0.74 |
| 4 | QU0501 | Incahuasi | N2@0.10 | 0.049 | 219 / 219 | 20 / 20 | 1.375 | 0.86 |
| 5 | **QU0231** | **Leymebamba** | N2@0.20 | 0.049 | 1718 / 1812 | 12 / 10 | **5.5** | 0.26 |
| 6.º | QU0089 | desconocida | N2@0.30 | 0.050 | 37 / 26 | 1 / 1 | 1.0 | 0.79 |
| 10.º | QU0244 | Leymebamba | N2@0.30 | 0.059 | 2518 / 3261 | **500 / 500** | 2.0 | 0.84 |

**5.º contra 6.º:** p de 0.049 contra 0.050, prácticamente empatados. Lo que separa a QU0231 es cualitativo:
mitades de composición muy distinta (razón 5.5, similitud 0.26) y sumas en el orden de los miles, más cerca
del perfil de Huánuco que QU0089 (sumas de 37 / 26 y totales de 1).

**Corrección (28-nov):** por la regla de orden (p), QU0231 ya entra al top 5 sin desempate. QU0231 y QU0501
empatan exactamente (49/1001), y QU0089 queda detrás (50/1001). El argumento cualitativo de arriba es
complementario, no la regla que decide.

## 5. Límites

- **No hay control arqueológico real**: ningún quipu del corpus tiene significado conocido. El resultado es indicativo.
- **El modelo es una reconstrucción**: sus grupos 22-26, sus colores y sus valores dependen de la lectura de Rojas.
  Validamos con dos lecturas (Rojas y Murra), pero no con el original de 1549.
- **La v2 y todos los exploratorios son posteriores al resultado de la v1.** Corrigen por búsqueda dentro de su
  grilla, pero no por la decisión de hacer una v2.
- **E2 y E5 usan una métrica simple de paralelismo** que deja pasar casos casi pareados de distinto largo (QU0490) o de perfil parecido pero no igual (QU0485, QU0501).
- **Bug encontrado y corregido** en los p por ficha de E1 (redondeo); E4 quedó invalidada y la reemplaza E4b (BITACORA 01:25).
- **El color no discrimina**: incluso en el modelo, su patrón aparece por azar (p_color = 0.39).
- **Concentración**: Incahuasi y Pachacamac aportan buena parte de los candidatos.

- **Completitud** (X1′): pasar la firma depende mucho de la fracción de cuerdas con valor y del tamaño. No sesga
  los p, porque el nulo es por ficha, pero un quipu tipo Huánuco mal transcrito no se puede encontrar.

## 6. Preguntas para los mentores (checkpoint 2)

1. ¿Cómo agrupa Rojas físicamente las cuerdas 22-26? (decide si N2 es la lectura correcta del modelo)
2. ¿Por qué el bloque 7-12 suma 800 si la traducción de Murra da 620? ¿Qué edición usó?
3. QU0231 y QU0244 (Leymebamba, Laguna de los Cóndores): ¿se conoce su contexto? ¿Los totales 500 / 500 de QU0244 tienen paralelo en la literatura?
4. ¿Los quipus pareados de Inkawasi (Urton y Chu) deben excluirse del "género" Huánuco, o son el mismo género?

## 7. Ronda 2: pruebas de robustez [EXPLORATORIO, pre-registradas]

Inspiradas en los antecedentes (`ANTECEDENTES.md`). Criterios escritos antes de correr (`exploratorio/README.md`,
commits d880936 y fb3a54b).

| ID | Pregunta | Resultado | Veredicto |
|---|---|---|---|
| X8 | ¿Los totales de QU0485 (10/10) y QU0501 (20/20) son la fórmula de almacén de Inkawasi (número grande = número fijo + resto)? | La fórmula está en el 29 % de los grupos de Incahuasi y en el 1.1 % del resto (reproduce a Urton y Chu); números fijos {10, 15, 47}. Ninguno de los dos candidatos tiene grupos con la fórmula, y el 20 no es número fijo | **No son la fórmula: se quedan.** Matiz: el 10 de QU0485 es un valor fijo típico de Incahuasi |
| X2 | ¿Los totales son cuerdas suma (Ascher)? | Suma directa 0/33; suma de una corrida contigua 11 frente a 8.9 esperados (p = 0.27); top 5: ninguno | **No son cuerdas suma**, como en Huánuco |
| X1′ | ¿Sesgo de catalogador o de completitud? | Catalogador p = 0.18; completitud p < 1e-6; tamaño p < 1e-6; top 5 de UR (P ≈ 0.13 por azar) | Sin sesgo de catalogador; sí de completitud y tamaño (ver Límites) |
| X9 | ¿El exceso depende de un sitio? | Sin cualquier sitio con ≥ 10 fichas: v2 p = 0.0001; E5 con nulo de grupos entre 0.11 y 0.40. El control reproduce exactamente los p publicados | **No depende de un sitio** |
| X10 | ¿Algún candidato tiene los valores del modelo? | Ninguno a ≤ 5 %. A ≤ 15 %: QU0231 (1718/1812), QU0094 y QU0502 | QU0231 tiene sumas del orden del modelo |
| X11 | ¿El modelo es seriado en color (Hyland: datos agregados)? | Bandas 0.73, seriación 0 | Predicción refutada: el criterio de color de Hyland no aplica |
| E3b | ¿Los vecinos de QU1001 por rasgos de su lógica coinciden con la firma? | Hay un vecindario real (p = 0.001), pero no coincide con E4b ni con la v2 (p ≈ 0.99). QU0231 en el puesto 9 de 159; QU0250 (Leymebamba) en el 10 | **No corrobora** en conjunto; QU0231 es la excepción |
| X12 | ¿Por qué se eligieron los 5? (Shapley exacto sobre la regla, sin modelo sustituto) | Criterio principal: sumas parecidas en 4 de 5 (QU0485 φ 1.30, QU0501 1.02, QU0431 0.86, QU0231 0.66); orden decreciente en QU0392. Mitades distintas aporta ~0 (es un filtro de género) | **Los elige el balance de sumas entre mitades** |
| E6 | ¿Un alineamiento tipo bioinformática (Smith-Waterman: valor, posición y color, como recomienda Rojas) elige los mismos? | Control: QU1001 p = 0.001. Top 30 por alineamiento: 8 en la lista del embudo frente a 3.8 esperados (**p = 0.023**); QU0231 14.º de 398. Exceso global con nulo de cuerdas (75 frente a 19.9) | **Corrobora**: un método independiente coincide con el embudo más que por azar |
| E6b | ¿Sobrevive el exceso global del alineamiento a un nulo de grupos? (posterior a ver E6) | Exceso global 15 frente a 19.9 (p = 0.90); la coincidencia con el embudo se mantiene (p = 0.023); QU0392 2.º | El exceso global desaparece, como en E5; la coincidencia de candidatos se mantiene |
| X13 | ¿El método encontraría quipus tipo Huánuco si existieran? (inyección y recuperación) | Embudo: 100 % de recuperación con hasta 10 % de ruido (Rojas), 92 % con 20 %, 70 % con 30 %; Murra 97-48 %. Falsos positivos 1.7 %. E6 recupera bien, pero tiene 20 % de falsos positivos | **Resultado negativo informativo**: si existieran, los veríamos. Los 6 con p ≤ 0.05 coinciden con los falsos positivos esperados (≈ 6.8) |
| X6 | ¿Se reproduce todo? | `scripts/verificar.py` completo: **29/29 OK** (pytest, SHA256 del corpus, v1, observados y nulos de la v2, p global y p del embudo). Salida en `exploratorio/x6_verificar_completo.txt` | **Reproducible** |
