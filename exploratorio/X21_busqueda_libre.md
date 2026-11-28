# X21 · Búsqueda libre de grupos (rama `experimento/busqueda-libre`)

> **Pre-registro** (28-nov ~13:30 hora de Lima), escrito antes de correr sobre el corpus o la inyección.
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
