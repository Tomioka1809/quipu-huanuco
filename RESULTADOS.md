# Resultados: quipus tipo Huánuco

> Estado al 2026-11-28. Cada número indica de qué archivo sale. Etiquetas: **[CONGELADO]** = salió de una
> firma congelada con tag de git antes de evaluar el corpus; **[EXPLORATORIO]** = análisis posterior a ver un
> resultado, que sirve para interpretarlo, no para reemplazarlo.

## Respuesta corta

1. **La forma estricta de Huánuco no aparece en el corpus.** Firma v1: 0 de 398 fichas evaluables
   (esperado por azar 0.34). [CONGELADO · `resultados/corpus.json`]
2. **El núcleo flexible sí aparece más de lo que el azar explica**: dos grupos consecutivos con sumas
   parecidas y orden decreciente, con o sin totales finales. Firma v2: 89 fichas; p corregido por la búsqueda < 0.0001.
   [CONGELADO · `resultados_v2/corpus.json`]
3. **Pero la mayor parte de ese exceso son grupos paralelos** (registros repetidos o pareados, como los quipus
   de doble control de Inkawasi): 52 de 89. [EXPLORATORIO E2]
4. **Descontando el paralelismo, queda un exceso más chico pero significativo.**
   - Mitades no paralelas, nulo de cuerdas: N2@0.20, 32 fichas frente a 21.2; p global 0.006. [EXPLORATORIO E5]
   - Con el nulo de grupos: [E5-grupos].
5. **Candidato más cercano al género:** **QU0244 (Leymebamba)**. Mitades de 4 y 8 cuerdas con valores en
   centenas (2518 y 3261), cada una decreciente, seguidas de **dos totales de 500 y 500** y anclaje verso como el
   modelo. p = 0.006 (nulo de cuerdas) y 0.001 (nulo de grupos). Su d = 0.23 lo deja fuera de las tolerancias
   estrictas: es un parecido de forma, no una copia. Es **UR015/KH0251**, de la colección de la Laguna de los
   Cóndores (Chachapoyas), donde otro quipu (UR6) fue interpretado por Urton como censo de tributarios.
   [EXPLORATORIO E4 · FUENTES.md]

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
| E4 | Candidatos no paralelos que resisten el nulo de grupos | 16 fichas | `exploratorio/e4_resultados/` |
| E5 | ¿Exceso de arreglos **no paralelos**, con la restricción dentro del nulo? | Nulo de cuerdas: N2@0.20, 32 frente a 21.2; p global 0.006. Nulo de grupos: [E5-grupos] | `exploratorio/e5_resultados/` |
| — | Procedencia | Incahuasi sobrerrepresentada: 11 de 23 pasan (48 %, base 22 %) | `exploratorio/procedencia_v2.json` |

## 4. Lista exploratoria "género Huánuco" (E4)

Fichas de la v2 con mitades no paralelas que además resisten el nulo de grupos, ordenadas por p con nulo de
grupos y después por p de la v2. Evidencia completa en `exploratorio/e4_resultados/evidencia_top6.md`.

| # | Ficha | Procedencia | Variante | p (cuerdas) | p (grupos) | Mitades | Nota |
|---|---|---|---|---|---|---|---|
| 1 | **QU0244** | Leymebamba | N2@0.30 | 0.006 | 0.001 | distinto (4 contra 8) | **totales 500 / 500**, valores en centenas, anclaje V como el modelo |
| 2 | QU0487 | Incahuasi | N3@0.10 | 0.006 | 0.001 | distinto | sin totales; 2875 contra 2953 |
| 3 | QU0105 | Pachacamac | N2@0.20 | 0.008 | 0.001 | distinto (41 contra 20) | totales 20 / 20 |
| 4 | QU0265 | desconocida | N3@0.10 | 0.010 | 0.001 | intermedio | patrón alterno W/MB: posible registro repetido |
| 5 | QU0490 | Incahuasi | N3@0.10 | 0.019 | 0.001 | "distinto" por largo | primeras cuerdas 8149 / 8173: **casi pareado**, la métrica E2 no lo detecta |
| 6.º | QU0276 | desconocida | N2@0.10 | 0.020 | 0.001 | intermedio | totales 7 / 7 |

El p con nulo de grupos tiene resolución 0.001 (1000 permutaciones): todos empatan en el mínimo, así que el orden
dentro de esta lista lo decide el p de la v2.

## 5. Límites

- **No hay control arqueológico real**: ningún quipu del corpus tiene significado conocido. El resultado es indicativo.
- **El modelo es una reconstrucción**: sus grupos 22-26, sus colores y sus valores dependen de la lectura de Rojas.
  Validamos con dos lecturas (Rojas y Murra), pero no con el original de 1549.
- **La v2 y todos los exploratorios son posteriores al resultado de la v1.** Corrigen por búsqueda dentro de su
  grilla, pero no por la decisión de hacer una v2.
- **E2 usa una métrica simple de paralelismo** que deja pasar casos casi pareados de distinto largo (QU0490).
- **El color no discrimina**: incluso en el modelo, su patrón aparece por azar (p_color = 0.39).
- **Concentración**: Incahuasi y Pachacamac aportan buena parte de los candidatos.

## 6. Preguntas para los mentores (checkpoint 2)

1. ¿Cómo agrupa Rojas físicamente las cuerdas 22-26? (decide si N2 es la lectura correcta del modelo)
2. ¿Por qué el bloque 7-12 suma 800 si la traducción de Murra da 620? ¿Qué edición usó?
3. QU0244 (Leymebamba): ¿se conoce su contexto? ¿Los totales 500 / 500 tienen paralelo en la literatura?
4. ¿Los quipus pareados de Inkawasi (Urton y Chu) deben excluirse del "género" Huánuco, o son el mismo género?
