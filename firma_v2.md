# Firma v2: grilla de variantes con búsqueda corregida

> **Estado: CONGELADA** (tag `firma-v2`, 2026-11-28). Todos los controles de la §6 pasan (`tests/test_firma_v2.py`).
> **Rotulado: POSTERIOR AL RESULTADO DE LA v1** (0 de 398). La v1 ([`firma.md`](firma.md)) sigue siendo el
> resultado principal y no se modifica.
> Para diseñar la v2 solo se miró la **estructura de grupos** del corpus (cuántas fichas tienen pares de
> grupos sueltos, etc.), **no qué quipus calzan en sus valores**.

## 1. Idea

La v1 fijó una sola regla y dio 0. En vez de probar reglas una por una mirando el resultado, que sería
forzar los datos, la v2 **declara de una vez una grilla cerrada de 9 variantes**, las corre todas y
**corrige por haber buscado**: el test de permutaciones repite la búsqueda sobre toda la grilla.

## 2. Niveles (estructura)

Todo lo que la v1 no cambia se mantiene: nivel 1 de cuerdas, fichas por KH, grupos = `okr_group_id`,
HA y HB = dos grupos registrados consecutivos con ≥ 4 cuerdas, corte interno con bloques ≥ 2 cuerdas,
vacío ≠ 0, solo candidatos COMPLETOS.

| Nivel | Nombre | Totales S1, S2 | Filtro de orden | Puntaje |
|---|---|---|---|---|
| **N1** | estricta (= v1) | S1 y S2 son grupos de **una sola cuerda**, contiguos, y S1 está entre los 3 grupos siguientes a HB | Cada mitad tiene un corte con b1 > b2 > S | 1 − (d+e)/2 |
| **N2** | totales flexibles | S1 es **cualquier cuerda** de los 3 grupos siguientes a HB y S2 es la cuerda inmediatamente siguiente (no hace falta que sean grupos sueltos). Así N1 queda contenido en N2 | igual | 1 − (d+e)/2 |
| **N3** | sin totales | No hay S | Cada mitad tiene un corte con b1 > b2 | 1 − d, con d sobre las sumas de HA y HB |

Justificación de N2: la ficha física de Rojas que vimos llega hasta la cuerda 22. No sabemos si agrupa
22-26 juntas. Si lo hace, N2 es la lectura correcta del modelo y N1 venía del CSV ilustrativo.
Justificación de N3: es el núcleo que Rojas destacó ("dos mitades, 3+3 categorías") sin el rasgo de los
totales finales, que es el más dependiente de la reconstrucción.

## 3. Tolerancias

**t ∈ {0.10, 0.20, 0.30}**, aplicada a d (y a e en N1 y N2).
Grilla = 3 niveles × 3 tolerancias = **9 variantes**. Es cerrada: no se agregan variantes después de correr.

## 4. Tests corregidos por la búsqueda

Permutaciones: 10 000 por ficha. Se barajan cuerdas completas (valor, estado y color juntos) con los grupos
fijos, como en la v1. Cada ficha usa una semilla propia derivada de su id, para que el resultado sea reproducible.

**Corpus (pregunta 3), min-p de Westfall-Young:**
- Para cada variante v: Xᵥ = número de fichas evaluables que pasan.
- El nulo de Xᵥ se construye sumando, permutación a permutación, los resultados de todas las fichas.
- pᵥ = (1 + #{Xᵥ⁽ʲ⁾ ≥ Xᵥ}) / (N + 1).
- Estadístico global: **T = minᵥ pᵥ**, calibrado contra el mínimo de cada permutación sobre las mismas
  9 variantes. Su p es **p_global**: la probabilidad de que la mejor variante de la grilla luzca así por azar.

**Ficha (pregunta 2):**
- Para cada variante v: sᵥ es el puntaje observado y pᵥ = (1 + #{sᵥ⁽ʲ⁾ ≥ sᵥ}) / (N + 1); vale 1 si sᵥ = 0.
- **p_ficha = p del mínimo sobre las 9 variantes**, calibrado con el mismo min-p sobre las permutaciones de la ficha.
- Se informa qué variante dio el mínimo y el nivel más estricto que la ficha alcanza.

## 5. Ranking

- **Top 5** = fichas con al menos una variante pasada (COMPLETO), ordenadas por **p_ficha**.
- Desempate: nivel más estricto alcanzado (N1 > N2 > N3) → mayor puntaje en ese nivel → más cuerdas con valor.
- Se muestra el 6.º. Las fichas con p_ficha > 0.05 se rotulan "no distinguible del azar".
- BH sobre p_ficha de todas las evaluables: informativo, no barrera.

## 6. Controles (deben pasar antes del tag)

| Control | Criterio |
|---|---|
| Rojas (grupos 6, 15, 3, 1, 1) | Pasa N1, N2 y N3 con t = 0.10 |
| Rojas con 22-26 en un solo grupo (6, 15, 5) | **Falla N1 y pasa N2.** Así N2 cubre la agrupación alternativa |
| Murra (8, 13, 3, 1, 1) | Pasa N1 y N2 con t ≥ 0.20; falla con t = 0.10 (d = 0.153). En N3, sin totales, d = (1530 − 1220)/1530 = 0.203: pasa solo con t = 0.30 |
| Corpus sintético nulo (40 fichas de Rojas barajado) | p_global > 0.05 |
| Corpus sintético con señal (5 de 40 sin barajar) | p_global ≤ 0.05 |

## 7. Qué NO cambia

`firma.md` (v1) y sus resultados (`resultados/`) quedan intactos. Los resultados de la v2 van en `resultados_v2/`.

## Registro de cambios
- 2026-11-28 · pre-registro inicial.
- 2026-11-28 · antes del tag: N2 redefinido (S2 = cuerda siguiente a S1) para que N1 ⊂ N2; criterio de
  control de Murra en N3 corregido por cálculo (d = 0.203 → solo t = 0.30). Ninguno de los dos cambios usó el corpus.
