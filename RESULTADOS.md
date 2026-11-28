# Resultados: quipus tipo Huánuco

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
5. **Respuesta a la pregunta 2:** presentamos dos listas.
   - (a) El top 5 de la firma congelada: significativo, pero dominado por grupos paralelos.
   - (b) Los 5 mejores candidatos con mitades no paralelas (E4b): QU0485 (Incahuasi), QU0392 (Ica), QU0431
     (Pachacamac), QU0501 (Incahuasi) y QU0231 (Leymebamba). p con nulo de grupos entre 0.009 y 0.049;
     **ninguno sobrevive a la corrección por comparaciones múltiples**. Son candidatos para revisión
     arqueológica, no hallazgos confirmados.
6. **Dos candidatos de Leymebamba (Laguna de los Cóndores)** se parecen cualitativamente al modelo:
   - **QU0231**: mitades muy desiguales en cuerdas (razón 5.5; Huánuco 2.5) y sumas parecidas (1718 contra 1812).
   - **QU0244** (UR015): valores en centenas, **dos totales de 500 y 500** y anclaje verso como el modelo
     (p con nulo de grupos 0.059).
   En esa colección, otro quipu (UR6) fue interpretado por Urton como censo de tributarios. [EXPLORATORIO · FUENTES.md]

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

## 6. Preguntas para los mentores (checkpoint 2)

1. ¿Cómo agrupa Rojas físicamente las cuerdas 22-26? (decide si N2 es la lectura correcta del modelo)
2. ¿Por qué el bloque 7-12 suma 800 si la traducción de Murra da 620? ¿Qué edición usó?
3. QU0231 y QU0244 (Leymebamba, Laguna de los Cóndores): ¿se conoce su contexto? ¿Los totales 500 / 500 de QU0244 tienen paralelo en la literatura?
4. ¿Los quipus pareados de Inkawasi (Urton y Chu) deben excluirse del "género" Huánuco, o son el mismo género?
