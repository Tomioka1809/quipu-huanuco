# Firma del quipu tipo Huánuco, v1

> **Estado: v1. Pendiente de congelar** (commit + tag `firma-v1`) cuando pasen los controles de la §9.
> Desde el congelamiento, cualquier cambio va al registro de cambios con fecha y motivo.
> Modelo de referencia: QU1001/QU10001 (reconstrucción de Alejo Rojas) y la visita de 1549 a los chupaychu.
> Origen de las decisiones: `consejo/council-transcript-20261127-2336.md` más la ficha física de Rojas (charla del 27-nov).

## 1. Definición (frase para el pitch)

> **Un quipu tipo Huánuco tiene dos grupos consecutivos de cuerdas, registrados por el arqueólogo,
> seguidos de dos cuerdas sueltas casi iguales. Juntos forman dos mitades de tres categorías,
> con sumas parecidas, y cada mitad decrece de mayor a menor.**

## 2. Qué tomamos del modelo y por qué

| Rasgo | Entra | Fuente |
|---|---|---|
| Dos mitades con sumas parecidas | Filtro F4 + puntaje | Rojas: total de 4000 en dos mitades. Vale con las dos lecturas (d = 0.06 y 0.15) |
| Cada mitad es un grupo físico | Filtro F1 | Ficha de Rojas: "grupo de 6 pendientes (1-6)" y "grupo de 15 pendientes (7-21)" |
| 3 categorías por mitad, de mayor a menor | Filtro F3 | Rojas: "3 estatales + 3 locales"; 800>700>500, 800>580>500 (Murra: 800>730>500, 620>600>500) |
| Dos cuerdas sueltas finales casi iguales | Filtros F2 y F5 + puntaje | Cuerdas 25 y 26 (500 y 500), "una constante, un estándar inca" (Rojas) |
| Color | **Puntaje aparte** (§5) | Rojas: las variables son valor, posición y color. Pero el documento de 1549 no menciona colores, por eso no se mezcla con el numérico |
| Valores exactos y proporciones 40/35/25 | **No** | Difieren entre Rojas y Murra; copiarlos mediría parecido con una reconstrucción, no con el género |
| Repetición de valores | Solo evidencia | Aparece en casi cualquier quipu, no discrimina |
| Anclaje recto/verso, torsión | Solo evidencia | En el modelo todas son V y S: no varían, no hay regla que derivar |
| Espaciado en cm | No | El CSV del modelo lo marca *illustrative* |
| Escala absoluta (≈4000) | No | Cada comunidad tiene otra población |

## 3. Datos de entrada

- Solo cuerdas de **nivel 1** (`okr_level = 1`), ordenadas por `recorded_order`.
- Unidad de análisis: **ficha** = (`quipu_id`, `record_index`). Cada KH se evalúa por separado.
- Grupos = corridas consecutivas de `okr_group_id`.
- QU1001 no trae `okr_group_id`. Se usan los grupos de la ficha física: **1-6, 7-21**; y para 22-26 los del CSV: **22-24, 25, 26** (pendiente confirmar con Rojas).
- Fuente: `datos/corpus/medium/quipus.sqlite`.

## 4. Candidato y filtros numéricos

Un **candidato** está formado por:
- **HA, HB**: dos grupos registrados **consecutivos** (mitad A y mitad B, en ese orden);
- **S1, S2**: dos grupos de **una sola cuerda**, posteriores a HB.

Suma de cada mitad: **A = suma(HA) + S1**, **B = suma(HB) + S2**.

El candidato tiene que pasar **todos** estos filtros:

| Filtro | Regla |
|---|---|
| **F1** estructura | HA y HB tienen ≥ 4 cuerdas cada uno |
| **F2** totales | S1 y S2 son contiguos (S2 justo después de S1), y S1 está entre los 3 grupos siguientes a HB |
| **F3** orden | Cada mitad admite **al menos un corte** k (bloque 1 = primeras k cuerdas, bloque 2 = el resto, cada bloque ≥ 2 cuerdas) tal que bloque 1 > bloque 2 > S |
| **F4** equilibrio | d = \|A − B\| / max(A, B) ≤ 0.20 |
| **F5** constante | e = \|S1 − S2\| / max(S1, S2) ≤ 0.20 |

- **El corte es interno a un grupo registrado**, porque en el modelo la división 800 \| 700 no está marcada físicamente. Es la única libertad que nos damos, y el test nulo la repite (§7).
- Se reportan **todos los cortes válidos** de cada mitad. Menos cortes = un patrón más específico.
- **Puntaje numérico = 1 − (d + e) / 2.** El mejor candidato de la ficha (el que pasa con mayor puntaje) es su resultado. Si ninguno pasa, el puntaje es 0.

## 5. Puntaje cromático (aparte, no se mezcla)

Usa `color_pattern` (código Ascher). Un color compuesto como `W:KB` cuenta como un color distinto. No asume qué color corresponde a qué servicio.

| Componente | Regla | Modelo |
|---|---|---|
| **C1** frontera | El color de la última cuerda de HA ≠ el color de la primera de HB | W → AB ✓ |
| **C2** base y contraste | Las mitades comparten al menos un color, **y** cada mitad tiene al menos un color que la otra no tiene | Común W; A: KB, W:KB; B: AB ✓ |

- **Puntaje cromático = promedio de C1 y C2** (0, 0.5 o 1). Si falta color en alguna cuerda, se calcula con los disponibles y se marca *color parcial*.
- Se calcula sobre el mejor candidato numérico. No elige candidatos.

## 6. Datos faltantes

- **Vacío ≠ 0.** Nunca se suma un vacío como cero.
- **COMPLETO**: todas las cuerdas de HA, HB, S1 y S2 tienen `value_status = available`. **Solo los completos entran al top 5.**
- **CON RESERVA**: como máximo 1 cuerda `no_knots` en HA y 1 en HB; S1 y S2 completos; ninguna `invalid_contribution` ni `omitted_knots`. Va a la lista **"candidatos a reestudio"**, con el intervalo de valor de la cuerda faltante que haría pasar los filtros.
- Se reporta cuántas fichas quedan fuera por completitud. La regla no se cambia después de verlo.

## 7. Test nulo (pregunta 3)

**Numérico**, para cada ficha evaluable:
- **10 000 permutaciones.** Se barajan las cuerdas de nivel 1 de la ficha, cada una con su valor, su estado y su color (la guía oficial pide *"mantener juntas sus características"*). Los tamaños y posiciones de los grupos quedan fijos.
- En cada permutación se **repite la búsqueda completa**: el mejor candidato completo que pase F1-F5, con 0 si ninguno pasa.
- **p = (1 + #{nulo ≥ observado}) / 10 001.**
- Se reporta cuántos candidatos se probaron en cada ficha (control del sesgo por tamaño).

**Cromático**, para el mejor candidato:
- 10 000 permutaciones **solo de los colores** entre las cuerdas de la ficha, con los valores fijos.
- Se recalcula el puntaje cromático del mismo candidato y se obtiene p_color.

**Comparaciones múltiples:** Benjamini-Hochberg con **q ≤ 0.10** sobre los p numéricos de **todas las fichas evaluables**, también las que no tienen ningún candidato. Restringirlo a las que tienen candidato sería seleccionar mirando el resultado.

## 8. Ranking y respuesta a la pregunta 2

- **Top 5** = fichas significativas (q ≤ 0.10) con candidato COMPLETO, ordenadas por puntaje numérico.
- **Desempate**: mayor puntaje cromático → menor e → más cuerdas con valor.
- **5.º contra 6.º**: se muestran puntaje, p, q, puntaje cromático y p_color de los dos.
- **Si hay menos de 5 significativos**: la respuesta es *"hay k < 5 quipus significativos"*. Debajo van los mejores completos no significativos, rotulados **"no significativo"**, y la lista con reserva. Nunca se rellena el top 5.

**Ficha de evidencia** de cada candidato del top 5:
- cuerdas, valores, colores, bloques y cortes válidos;
- sumas y d, e;
- faltantes;
- museo, procedencia y foto (`quipu`);
- anclaje R/V por mitad (Large, `okr_cord.ATTACHMENT_TYPE`);
- repetición de valores, series de tres colores, si el total es redondo.

**Procedencia**: si 3 o más del top 5 vienen del mismo sitio, se compara con la tasa base del corpus (Pachacamac = 15 %) y se declara como limitación. El ranking no se toca.

## 9. Controles (deben pasar antes de congelar)

| Control | Criterio | Estado |
|---|---|---|
| **QU1001-Rojas** (grupos 1-6, 7-21, 22-24, 25, 26) | Pasa F1-F5 y el corte del modelo (k = 2 y k = 6) está entre los válidos. Puntaje cromático = 1. p ≤ 0.01 contra su propio nulo | Filtros ✓ (d = 0.060, puntaje 0.970, cortes A {2, 3}, B {5, 6}); p pendiente |
| **QU1001-Murra** (valores de la traducción; grupos 1-8, 9-21, 22-24, 25, 26; cuerda 16 = 60, 23 = 80) | Pasa F1-F5 y el corte del modelo (k = 2 y k = 4) está entre los válidos. p ≤ 0.01 | Filtros ✓ (d = 0.153, puntaje 0.924, cortes A {2, 3}, B {4}); p pendiente |
| **Negativo 1**: Rojas con la mitad local reducida a la mitad | Falla F4 | ✓ (d = 0.53) |
| **Negativo 2**: QU1001 barajado | Mediana del puntaje < 0.5 | pendiente |
| **Control arqueológico real** | No existe en el corpus | **Riesgo declarado**: el resultado es indicativo, no verificado |

Si Rojas o Murra no da p ≤ 0.01, la firma se revisa **antes** de congelar y se anota en el registro de cambios.

## 10. Fichas evaluables (uso del corpus)

- Evaluable = **≥ 4 grupos** de nivel 1 (el mínimo para HA, HB, S1, S2) y **≥ 10 cuerdas** de nivel 1.
- Los no evaluables se listan con su motivo: pocos grupos, pocas cuerdas o sin cuerdas.

## 11. Congelamiento verificable

1. Commit de `firma.md` y del código del detector, con tag `firma-v1`.
2. Su sha256 se envía a mentores u organizadores **antes** de abrir el corpus.
3. Todo cambio posterior va al registro de cambios; los resultados posteriores al cambio se rotulan.

## 12. Fuera de alcance (v1)

Mitades intercaladas, fusión de grupos, cortes libres fuera de un grupo, proporciones del modelo, escala absoluta, filtro previo de "género", control arqueológico real.
Si se exploran después del congelamiento, van en un anexo rotulado **"exploratorio, posterior al congelamiento"**.

## 13. Preguntas abiertas para Rojas (no bloquean)

- ¿Cómo agrupa físicamente las cuerdas 22-26 (la ficha mostrada se corta en la 22)?
- ¿Por qué el bloque 7-12 suma 800 si la traducción de Murra da 620? ¿Qué edición del documento usó?

## Registro de cambios

- **2026-11-27 · v0**: borrador inicial (puntaje ponderado 50/30/20, 4 grupos registrados, color y repetición en el puntaje).
- **2026-11-27 · v1**: consejo de 5 agentes + ficha física de Rojas.
  - Se eliminan los pesos y N2 (proporciones del modelo): pasan a 5 filtros + puntaje 1 − (d+e)/2.
  - Repetición y color salen del puntaje numérico; el color pasa a un puntaje aparte (las variables de Rojas son valor, posición y color).
  - Bloques: de 4 grupos registrados a **2 grupos registrados + 1 corte interno por grupo**, porque la ficha física agrupa 1-6 y 7-21.
  - Se agregan: control con la lectura de Murra, nulo que repite la búsqueda, 10 000 permutaciones, Benjamini-Hochberg sobre todas las fichas evaluables, la regla "k < 5", la lista de candidatos a reestudio y el congelamiento por tag.
  - Diferencia con el consejo: el nulo baraja cuerdas completas (guía oficial) en vez de fijar las posiciones vacías, y BH se aplica sobre todas las fichas evaluables.
