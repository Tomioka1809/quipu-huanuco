# Análisis exploratorios

**Todo lo de esta carpeta es POSTERIOR a ver los resultados de las firmas v1 y v2.** No reemplaza sus
resultados congelados. Sirve para entender qué significan y qué tan específicos son. Cada análisis
declara su hipótesis y qué observación la refutaría.

| ID | Pregunta | Script | Resultado |
|---|---|---|---|
| E1 | ¿El exceso de la v2 sobrevive a un nulo que baraja **grupos enteros** (conserva el contenido de cada grupo y rompe su orden)? | `e1_nulo_grupos.py` | Sí, reducido: N3@0.10, 50 frente a 32.3; p global 0.001. Usar `e1_resultados_corregido/` para los p por ficha |
| E2 | ¿Los candidatos son mitades **paralelas** (perfiles casi iguales, posible registro repetido) o **distintas** como en Huánuco? | `e2_paralelismo.py` | 52 paralelas, 26 intermedias, 11 distintas |
| E3 | ¿La similitud por rasgos globales (independiente de la firma) coincide con los que pasan la v2? | `e3_similitud.py` | No: 5 frente a 6.9 esperados, p = 0.86 |
| — | Procedencia de las 89 fichas que pasan la v2 frente a la tasa base | `procedencia_v2.json` | Incahuasi: 11 de 23 pasan (48 %, base 22 %) |
| E4 (**INVALIDADA por bug de redondeo en E1, ver BITACORA**) | Lista "género Huánuco": candidatos de la v2 con mitades **no paralelas** (E2 ≠ paralelo) que además resisten el nulo de grupos (E1, p ≤ 0.05) | `e4_ranking_genero.py` | ver `e4_resultados/` |

**Definición de E4**, escrita antes de ver la corrida de E1 con 1000 permutaciones (solo se había visto la prueba con 200):
se filtran las fichas que pasan alguna variante de la v2, cuya clase E2 sea "distinto" o "intermedio" y cuyo
p_ficha con nulo de grupos (E1) sea ≤ 0.05. Se ordenan por p de E1, después por p_ficha de la v2, después por nivel.
Es exploratorio: los criterios se eligieron después de ver la v2.
| E5 | ¿Los arreglos con mitades **no paralelas** (como Huánuco) aparecen más que por azar? Se aplica la grilla v2 con la condición extra "mitades no paralelas" **dentro del nulo**, con el nulo de cuerdas y con el de grupos | `e5_no_paralelas.py` | ver `e5_resultados/` |

**Definición de E5** (antes de correrlo): no paralelo = NO (mismo largo Y similitud ≥ 0.8), con la misma similitud de E2.
Un candidato cuenta solo si pasa la variante Y sus mitades no son paralelas. Hipótesis: si el exceso de la v2 se debe
solo a registros repetidos, en E5 lo observado no superará al nulo. Qué la refuta: X_obs > nulo con p ≤ 0.05.

| E4b | Reemplaza a E4: candidatos con mitades no paralelas, ordenados por p con nulo de grupos **de E5** (correcto, sin redondeo) | `e4b_lista_especifica.py` | ver `e4b_resultados/` |

**Corrección:** los p por ficha de `e1_resultados/` están sesgados a la baja por un redondeo (ver BITACORA, 01:25).
La corrida corregida está en `e1_resultados_corregido/`. El conteo a nivel corpus de E1 no cambia.

## Ronda 2 (28-nov ~04:00): experimentos derivados de los antecedentes (`ANTECEDENTES.md`)

Definiciones y criterios escritos **antes** de correr cada experimento. Ninguno cambia la regla del embudo.
Si un experimento señala un candidato, se reporta como **"lista depurada"**: una variante declarada, además de
la lista original, no en su lugar.

**X8 · ¿Los totales de los candidatos de Incahuasi son la fórmula de Inkawasi (Urton y Chu)?**
- *Fórmula de Inkawasi (operacionalizada):* un grupo registrado de ≥ 3 cuerdas, todas con valor, donde la
  primera cuerda es igual a la suma de las restantes (exacto). "Número fijo" = valor de la **segunda** cuerda de
  esos grupos ("un número grande, seguido de un número fijo y de uno o más números adicionales").
- *Paso 1 (descripción):* tasa de grupos con la fórmula por sitio (Incahuasi frente al resto), y los valores
  más frecuentes en la posición del número fijo, en Incahuasi.
- *Números fijos de Incahuasi (F):* los valores que aparecen ≥ 5 veces como número fijo en Incahuasi.
- *Criterio por candidato:* un candidato es **"posible fórmula de Inkawasi"** si (a) sus dos totales S1 y S2
  están en F y (b) la ficha tiene ≥ 1 grupo con la fórmula. Además se informa si los grupos que contienen
  S1 y S2 cumplen la fórmula.
- *Qué refuta H_ink:* si (a) o (b) falla, los totales no se explican por la fórmula y el candidato se mantiene.

**X2 · ¿S1 y S2 son cuerdas suma?** Para los 50 candidatos de E4b:
- (a) *suma directa:* S1 = suma(HA) o S2 = suma(HB), con tolerancia relativa 1 %;
- (b) *suma de una corrida contigua:* S igual a la suma de una corrida contigua de ≥ 2 cuerdas de su mitad,
  comparada con la tasa en 1000 barajadas de la ficha.

En Huánuco (Rojas) los totales no son sumas (500 frente a 2000). *Qué refuta "son totales tipo Huánuco":* una
proporción alta de (a), o una tasa de (b) significativamente mayor que la del nulo (p ≤ 0.05).

**X1′ · Completitud de la transcripción y catalogador** (sobre las 398 evaluables).
- *Variables:* prefijo del alias (catalogador), log(cuerdas), fracción de cuerdas con valor, y desde Large la
  fracción de nudos con dirección U o vacía y la fracción de torsión vacía o U.
- *Modelo:* regresión logística pasa_alguna_v2 ~ todas las variables, con razón de verosimilitud para el
  bloque catalogador y para el bloque completitud. Se compara también la lista del embudo con el resto.
- *Qué refuta el sesgo:* bloques no significativos (p > 0.05).

**X9 · Dependencia de un sitio.** Conteo a nivel corpus de la v2 (nulo de cuerdas) y de E5 (nulo de grupos)
**excluyendo un sitio a la vez**, para los sitios con ≥ 10 fichas evaluables. Mismas semillas por ficha, así
que el resto de las fichas reproduce exactamente sus nulos.
- *Qué refuta "el exceso de la v2 depende de un sitio":* p global ≤ 0.05 sin ese sitio.

**X10 · Anclaje de valores.** Para las 89 fichas de la v2, la distancia relativa de (A, B) a (2000, 1880) de
Rojas y a (2030, 1720) de Murra, y de A+B a 3880 y a 3938.
- *Hipótesis nula de trabajo:* ninguno queda a menos de 5 % en las dos mitades (resultado descriptivo).

**X11 · Color: seriación frente a bandas (Hyland 2016).**
- *Banda:* corrida de ≥ 2 cuerdas consecutivas del mismo color dentro de un grupo.
- *Seriación:* el patrón de colores de un grupo se repite (mismo orden) en otro grupo.
- *Índices por ficha:* fracción de cuerdas en bandas y fracción de grupos (≥ 2 cuerdas) cuyo patrón se repite.
- *Predicción:* el modelo de Huánuco (datos agregados) es seriado y no en bandas.
- *Qué la refuta:* que el modelo no muestre seriación. En ese caso el criterio de color de Hyland no aplica a este modelo.

**X6 · Reproducibilidad:** un script que regenere los números clave y los compare con `RESULTADOS.md`.
