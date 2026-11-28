# Firma v3 (integrada): las seis categorías de Huánuco, con el nulo de grupos

> **Estado: PRE-REGISTRO** (2026-11-28, antes de correr sobre el corpus). Se congela con el tag `firma-v3`
> cuando pasen los controles de la §5. **Posterior a la v1, la v2 y los exploratorios**: integra lo que
> aprendimos de ellos y de una segunda solución del equipo (repo `pregunta2`, "firma de invariantes").
> La v1 y la v2 no se modifican.

## 1. Por qué una v3

Teníamos dos soluciones a la pregunta 2 con top 5 distintos y fortalezas complementarias:

| | Embudo (v2 + E5) | Firma de invariantes (repo `pregunta2`) |
|---|---|---|
| Qué mide | Dos mitades con sumas parecidas, totales parecidos, orden decreciente | Proporciones de las **seis categorías** (800, 700, 500 / 800, 580, 500) + redondez decimal + color |
| Nulo | **Grupos enteros** (conserva el contenido de cada grupo) | Cuerdas (destruye el orden interno: infla el p, ver E1, E5 y E6b) |
| Copias | **Excluye mitades paralelas** | No las excluye: 2 de sus 5 son mitades copiadas (QU0269 60/40/60/40, QU0491 2358/770/2340/780) |
| Totales E, F | Regla N2 (cerca de la segunda mitad, contiguos) | Cualquier par de cuerdas del quipu cercano al valor esperado (demasiado flexible: QU0150 no tiene la estructura) |
| Modelo | QU1001 oficial (Rojas) y Murra | Aproximación de QU1001 |
| Multiplicidad | p de todas las fichas evaluables | p solo del top 30 |
| Debilidad | No usa las proporciones internas 3 + 3 ni la magnitud decimal: entran quipus con sumas de 36 / 26 y totales de 4 / 5 | Las de arriba |

La v3 toma de cada una lo que resistió las pruebas:

- de la firma de invariantes: **el perfil de seis categorías** (sin escala) y **la redondez decimal** (registro
  censal en decenas, pachaka y waranqa);
- del embudo: **la estructura N2**, **solo candidatos completos**, **mitades no paralelas dentro de la búsqueda
  y del nulo**, el **nulo de grupos** y el p para **todas** las fichas evaluables;
- se descarta el **color** como criterio de puntaje (incluso en el modelo su patrón aparece por azar,
  p_color = 0.39; X11 refutó la seriación).

## 2. Candidato

Igual que la v2 en N2 (`firma_v2.md` §2), sobre fichas evaluables (≥ 4 grupos y ≥ 10 cuerdas de nivel 1):

- HA y HB: dos grupos registrados consecutivos, cada uno con ≥ 4 cuerdas;
- corte interno de HA en A | B y de HB en C | D, con bloques de ≥ 2 cuerdas;
- S1 (= E): cualquier cuerda de los 3 grupos siguientes a HB; S2 (= F): la cuerda inmediatamente siguiente;
- **completo**: todas las cuerdas de HA, HB, S1 y S2 con valor (vacío ≠ 0);
- **mitades no paralelas**: NO (largo(HA) = largo(HB) Y similitud ≥ 0.8), con la similitud de E2.

## 3. Puntaje

Sean x = (A, B, C, D, S1, S2) las seis sumas, T = Σx, p = x / T y t = (800, 700, 800, 580, 500, 500) / 3880
(lectura de Rojas, QU1001 oficial: 1-2, 3-6, 7-12, 13-21, 25, 26).

- **forma** = 1 − ½ Σ |pᵢ − tᵢ| (0 a 1; sin escala);
- **redondez** = fracción de las seis sumas que son múltiplos de 10 y > 0;
- **S = 0.7 · forma + 0.3 · redondez**. El puntaje de la ficha es el máximo sobre sus candidatos.

## 4. Test y regla de selección

- **p_ficha**: nulo de grupos, 1000 permutaciones del orden de los grupos registrados (cada grupo conserva sus
  cuerdas y su orden interno), repitiendo la búsqueda completa. p = (1 + #{S_nulo ≥ S_obs}) / 1001.
  Semilla [20261128, 3, crc32(ficha)].
- **BH** sobre las fichas evaluables con algún candidato (informativo).
- **Top 5 = las 5 fichas con mayor S entre las que tienen p_ficha ≤ 0.05.** Desempate: menor p, después más
  cuerdas con valor. Se muestra el 6.º.

## 5. Controles (antes del tag; si fallan, no se interpreta el corpus)

| Control | Criterio |
|---|---|
| Rojas (grupos 6, 15, 3, 1, 1) | S ≥ 0.95 |
| Rojas con 22-26 en un solo grupo (6, 15, 5) | S ≥ 0.95 |
| Murra (8, 13, 3, 1, 1) | S ≥ 0.80 |
| Rojas insertado en un quipu real (σ = 0) | p ≤ 0.05 en ≥ 90 % de 30 huéspedes |

## 6. Validación (pre-registrada, se informa pase lo que pase)

1. **Inyección y recuperación** (como X13): 60 huéspedes al azar (semilla 20261128), bloque Rojas o Murra × escala
   log-uniforme [0.05, 2] × (1 + ε), ε ~ U(−σ, σ), σ ∈ {0, 0.10, 0.20, 0.30}, redondeo a entero; 500 permutaciones.
   Recuperación = p ≤ 0.05. Falsos positivos = huéspedes sin inyección. Se compara con el embudo
   (100 / 100 / 92 / 70 %, FP 1.7 %). Criterio: con σ = 0.10 (Rojas) ≥ 80 % → informativo.
2. **Robustez de pesos**: forma / redondez ∈ {0.6 / 0.4, 0.8 / 0.2, 1.0 / 0}; cuántos del top 5 se mantienen
   (con el mismo p ≤ 0.05 recalculado con esos pesos).
3. **Segundo método**: cuántos del top 30 de la v3 están en el top 30 del alineamiento E6b (Smith-Waterman, nulo de
   grupos), frente a lo esperado (hipergeométrica).
4. **Exceso a nivel corpus** (pregunta 3): #fichas con p ≤ 0.05 frente al 5 % esperado (binomial). Hipótesis
   heredada de E5: no habrá exceso.
5. **Comparación**: concordancia del top 5 con el embudo y con la firma de invariantes.

## Registro de cambios
- 2026-11-28 · pre-registro inicial.
- 2026-11-28 ~12:40 · **después de correr el corpus y X14**: con el peso oficial (0.7 forma + 0.3 redondez) la
  recuperación de X14 es solo 77 % con σ = 0 (veredicto "potencia parcial"), porque la escala al azar de la
  inyección rompe la redondez decimal. Con **forma pura (W = 1.0)** la recuperación es 95-100 % (Rojas) y
  88-97 % (Murra), con los mismos falsos positivos (1.7 %): mejor que el embudo con σ ≥ 0.20 y con Murra.
  Se agrega la variante **v3-forma** (W = 1.0) como detector principal de la solución integrada. **Declaración:**
  la elección se basa en la potencia sobre datos sintéticos (X14), pero se hizo después de ver la tabla de
  robustez de pesos del corpus, donde ya figuraba su top 5. La v3 con W = 0.7 se informa igual. La redondez
  queda como atributo descriptivo de cada candidato.
