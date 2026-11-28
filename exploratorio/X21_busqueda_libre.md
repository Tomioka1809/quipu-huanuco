# X21 · Búsqueda libre de grupos (rama `experimento/busqueda-libre`)

> **Pre-registro** (28-nov ~13:20 hora de Lima, commit 998a99b), escrito antes de correr sobre el corpus o la inyección.
> Rama experimental: nada de esto cambia la respuesta oficial hasta que el equipo lo apruebe.

## Pregunta

Todas nuestras firmas (v1, v2, embudo, v3) exigen que las dos mitades coincidan con **grupos registrados** por el
catalogador. Si un quipu del género Huánuco se hubiera registrado con otra agrupación, no lo veríamos (límite
declarado en X13). ¿Lo encontraría una búsqueda que ignore los grupos?

## Candidato (sin grupos)

- HA = cualquier tramo contiguo de **4 a 20 cuerdas** de nivel 1; HB = el tramo contiguo siguiente, de 4 a 20.
- Corte interno A | B y C | D con bloques de ≥ 2 cuerdas.
- E (S1) = cualquiera de las **6 cuerdas** siguientes a HB; F (S2) = la cuerda inmediatamente posterior.
- Completo (todas con valor; vacío ≠ 0) y mitades no paralelas (mismo largo y similitud ≥ 0.8 → excluido).
- Puntaje: **forma** de la v3 (W = 1.0), contra (800, 700, 800, 580, 500, 500) de Rojas. Máximo sobre candidatos.

## Nulo (independiente de los grupos)

**Nulo de trozos:** cada hueco entre cuerdas es un corte con probabilidad 1/6 (trozos de 6 cuerdas en promedio,
como los grupos del modelo); se permutan los trozos completos. Conserva el orden local y rompe la estructura de
más de ~6 cuerdas, sin usar los grupos del catalogador. p = (1 + #{nulo ≥ obs}) / (N + 1); corpus N = 500,
inyección N = 200. Semillas [20261128, 21, …, crc32(ficha)].

## Controles (antes de mirar el corpus)

- QU1001-Rojas y QU1001-Murra como fichas: forma ≥ 0.95 (Rojas) y ≥ 0.80 (Murra).

## Inyección (mismos 60 huéspedes que X13)

Bloques Rojas o Murra, escala log-uniforme [0.05, 2], ruido σ ∈ {0, 0.10, 0.20, 0.30}:
- **agrupado:** como X13 (el bloque entra con sus propios grupos, en una frontera de grupo);
- **sin grupos:** el bloque entra en una posición de cuerda al azar y **se suma al grupo registrado que lo
  contiene**, de modo que sus mitades no coinciden con ningún grupo.

Detectores: X21 (p ≤ 0.05) en ambos modos; v3-forma (nulo de grupos, 500 permutaciones) en el modo sin grupos.

## Criterios de lectura

1. **Validez:** falsos positivos de X21 (huéspedes sin inyección) ≤ 5 %. Si los supera, se informa también la
   recuperación con el umbral calibrado α′ = cuantil 5 % de los p de los huéspedes (exploratorio).
2. **Aporte:** en el modo sin grupos con σ = 0.10 (Rojas), X21 recupera ≥ 50 % y la v3-forma < 50 %.
3. **Corpus:** fichas con ≥ 10 cuerdas de nivel 1 (496, incluidas las 98 con < 4 grupos que las firmas anteriores
   no podían evaluar). Número con p ≤ 0.05 frente al 5 % (binomial); BH; candidatos = mayor forma entre p ≤ 0.05.
   Se informa el solapamiento con el top 5 de la v3 y los candidatos nuevos.

La corrida escribe sus resultados ficha por ficha y se puede retomar si se interrumpe.


## Resultados (28-nov ~13:50)

**Validez y aporte (60 huéspedes, 200 permutaciones).** Falsos positivos: **0 %** (criterio 1 cumplido; el nulo de
trozos es conservador: el cuantil 5 % de los p de los huéspedes es 0.17). Aporte (criterio 2 cumplido): con el bloque
escondido dentro de un grupo registrado, X21 recupera **67 %** (Rojas, σ = 0.10) y la v3-forma **3 %**.

| Plantado | Ruido 0 / 10 / 20 / 30 % | X21 | X21 con α′ calibrado | v3-forma |
|---|---|---|---|---|
| Con sus grupos (Rojas) | | 87 / 78 / 48 / 42 % | 100 / 95 / 87 / 70 % | (X14: 100 / 98 / 100 / 95 %) |
| Con sus grupos (Murra) | | 55 / 53 / 37 / 38 % | 87 / 85 / 87 / 72 % | (X14: 93 / 97 / 92 / 88 %) |
| **Sin grupos (Rojas)** | | **88 / 67 / 50 / 37 %** | 100 / 93 / 83 / 75 % | **2 / 3 / 3 / 3 %** |
| **Sin grupos (Murra)** | | **60 / 53 / 37 / 32 %** | 95 / 87 / 78 / 78 % | 3 / 3 / 5 / 2 % |

**Corpus (496 fichas con ≥ 10 cuerdas, 500 permutaciones).** 361 tienen candidato; **2 con p ≤ 0.05 frente a 18.1
esperados**: no hay exceso (el nulo es conservador). Los dos candidatos tienen otra explicación probable:

| Ficha | Forma | p | Sumas A / B / C / D / E / F | Lectura |
|---|---|---|---|---|
| QU0098 (Huacho; Fünf Kontinente, Múnich) | 0.989 | 0.012 | 41 / 35 / 41 / 30 / 24 / 27 | El tramo cae sobre 12 grupos de 4 cuerdas que repiten el patrón 10, 2, 1, 2: la regularidad es del registro repetido, no de Huánuco |
| QU0244 (Leymebamba) | 0.975 | 0.050 | 3128 / 2761 / 3285 / 2518 / 1782 / 1796 | Los bloques C y D incluyen cuerdas grandes de resumen y de 500 (2565, 500, 500 y 2018; la 57 = 2018 totaliza el grupo 40-43, ver B1): calza por su estructura contable interna, no por un reparto tipo Huánuco |

**Lectura.** La búsqueda sin grupos funciona en datos sintéticos y cubre el límite que A5 midió, sin falsas alarmas.
En el corpus no encuentra quipus tipo Huánuco escondidos en otra agrupación: el resultado negativo de la pregunta 3
se extiende también a quipus registrados con otros grupos (con la potencia de la tabla).
