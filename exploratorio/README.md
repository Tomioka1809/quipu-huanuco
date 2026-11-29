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

### Resultados de la Ronda 2

| ID | Resultado | Veredicto según el criterio pre-registrado | Salida |
|---|---|---|---|
| X8 | La fórmula de Inkawasi aparece en el **29 %** de los grupos completos de ≥ 3 cuerdas de Incahuasi (71/243) frente al **1.1 %** del resto (16/1409): la operacionalización reproduce a Urton y Chu. Números fijos de Incahuasi (≥ 5 veces): **F = {10, 15, 47}**. QU0485: totales 10/10 ∈ F, pero **0 grupos con la fórmula** en la ficha. QU0501: 20/20 ∉ F y 0 grupos con la fórmula | **H_ink refutada** para los dos candidatos de Incahuasi: se mantienen. Matiz: el 10 de QU0485 es un valor fijo típico de Incahuasi (cumple a, falla b) | `x8_resultados/` |
| X2 | Hay 33 candidatos de E4b con totales (los otros 17 son N3, sin totales). Suma directa: **0/33**. Totales iguales a la suma de una corrida contigua de su mitad: 11 de 66 frente a 8.87 esperados, **p = 0.27**. Top 5: 0 | **Los totales no son cuerdas suma**, como en Huánuco | `x2_resultados/` |
| X1′ | Catalogador: LR = 4.95, gl = 3, **p = 0.18**. Completitud: LR = 110, **p < 1e-6** (sobre todo la fracción de cuerdas con valor). Tamaño: LR = 59, p < 1e-6. El top 5 es de UR (Urton), con 0 % de nudos U; UR es el 67 % de las evaluables, así que P(5 de UR) ≈ 0.13 | **Sin sesgo de catalogador. Sí hay sesgo de completitud y tamaño**, esperable porque la firma exige mitades con valor y los quipus grandes tienen más particiones. No sesga los p (el nulo es por ficha y conserva los valores y faltantes de cada ficha), pero sí **limita qué quipus pueden ser candidatos**: un quipu tipo Huánuco mal transcrito no se puede encontrar | `x1_resultados/` |
| X10 | Ninguno a ≤ 5 % de los valores del modelo en las dos mitades. A ≤ 15 %: QU0502 (Incahuasi, E4b; 1888/2105), QU0094 (2190/1730; total 3920, a 1 % de 3880) y **QU0231** (1718/1812, a ~10 %) | Descriptivo: **QU0231, del top 5, tiene sumas del mismo orden que el modelo** (~10 %) | `x10_resultados/` |
| X11 | Modelo de Rojas: bandas 0.73, **seriación 0** (con solo 3-4 grupos de ≥ 2 cuerdas). Corpus: bandas 0.50 y seriación 0.33; las que pasan la v2: 0.58 y 0.47 | **Predicción refutada**: el modelo no es seriado, así que el criterio de Hyland no aplica a este modelo (o el modelo tiene muy pocos grupos para medirlo) | `x11_resultados/` |
| X6 | `scripts/verificar.py --rapido`: **18/18 OK** (pytest, evaluables, v1, los 9 X de la v2 y los p del embudo, recalculados en memoria) | Reproducible. Modo completo: **29/29 OK** (`x6_verificar_completo.txt`) | `scripts/verificar.py` |

**E3b · Vecinos de QU1001 con rasgos de la lógica del modelo** (pre-registro, 28-nov ~05:00; corrige los
problemas de E3).
- *Población:* fichas evaluables con ≥ 80 % de cuerdas con valor (control de completitud, X1′).
- *Rasgos, todos sin escala ni tamaño:*
  1. fracción de grupos de 1 cuerda;
  2. CV del tamaño de grupo;
  3. orden decreciente: fracción de pares consecutivos con v[i] ≥ v[i+1] dentro de grupos de ≥ 2 cuerdas completos;
  4. balance de sumas: mediana de |sA − sB| / max(sA, sB) entre grupos consecutivos de ≥ 2 cuerdas;
  5. magnitud relativa de las cuerdas sueltas: mediana del valor de los grupos de 1 cuerda / mediana de la suma de los grupos de ≥ 2 (0 si no hay);
  6. pares de sueltas iguales: fracción de pares consecutivos de grupos de 1 cuerda con el mismo valor;
  7. contraste de color en la frontera: fracción de fronteras entre grupos donde cambia el color.

  Sin "valores redondos" ni log(tamaño).
- *Escala:* z robusta (mediana / IQR), recortada a |z| ≤ 3 para que ningún rasgo domine.
- *Referencias:* QU1001-Rojas (7 rasgos) y QU1001-Murra (sin color, 6 rasgos). Ranking por distancia euclídea;
  el ranking final es el promedio de los rangos de las dos referencias.
- *Pruebas:*
  - (a) **vecindario real:** la distancia media a los 10 vecinos más cercanos frente a 1000 permutaciones
    independientes de cada rasgo entre fichas;
  - (b) **coincidencia con la firma:** cuántas de las 30 más cercanas están en la lista E4b (hipergeométrica)
    y en las 89 de la v2;
  - (c) **embudo:** percentil medio de los 5 del embudo en el ranking, frente a 10 000 quíntuplas al azar.
- *Criterio de corroboración:* (b) con E4b, p ≤ 0.05, **o** (c), p ≤ 0.05.
- *Qué lo refuta:* ninguno de los dos.
| X9 | Control: con las 398 fichas reproduce **exactamente** los p publicados (v2: 0.0001; E5 con nulo de grupos: 0.1878). Sin cada sitio con ≥ 10 fichas (desconocida, Pachacamac, Ica, Incahuasi, Leymebamba, Huaquerones, Nazca): **v2, p = 0.0001 en todos los casos** (N2@0.10). E5 con nulo de grupos: p entre 0.11 (sin Nazca) y 0.40 (sin Incahuasi) | **El exceso de la v2 no depende de un sitio.** La ausencia de exceso no paralelo (E5) tampoco depende de un sitio | `x9_resultados/` |
| E3b | (a) **Vecindario real:** los 10 vecinos de QU1001 están más cerca que con rasgos permutados (3.03 frente a 3.56; **p = 0.001**). (b) Coincidencia en el top 30: E4b 4 frente a 8.1 esperados (p = 0.99); v2 9 frente a 13.6 (p = 0.98). (c) Embudo: QU0231 en el **puesto 9 de 159**; QU0501 en el 40; QU0392 en el 152; QU0485 y QU0431 quedan fuera por completitud < 80 % (70 % y 68 %). Percentil medio 0.42, p = 0.33 | **No corrobora** según el criterio. Sí existe un vecindario de quipus con perfil global parecido al modelo, pero es **otro conjunto** que el de la firma, con la excepción de QU0231 (y QU0250, también de Leymebamba, en el puesto 10) | `e3b_resultados/` |

**X12 · ¿Por qué se eligieron los 5? Valores de Shapley exactos sobre la regla real** (pre-registro, 28-nov ~09:50)
- *Por qué no SHAP con un modelo:* la selección es una regla, no un modelo entrenado. Un sustituto entrenado con
  5 positivos explicaría al sustituto (lección del estudio 01 de `undeciphered`). Se usa la matemática de SHAP
  (Shapley) sobre la regla misma, sin sustituto.
- *Jugadores (criterios), para la variante de cada ficha:*
  - **D**: sumas parecidas, d ≤ d_obs;
  - **T**: totales parecidos, e ≤ e_obs;
  - **O**: orden, cada mitad tiene un corte b1 > b2 > S (mA > S1 y mB > S2);
  - **P**: mitades no paralelas.
- *Base, siempre presente:* estructura completa (dos grupos consecutivos de ≥ 4 cuerdas con valor y sus totales
  con valor).
- *Valor de una coalición S:* v(S) = −log10 p_S, donde p_S = (1 + #permutaciones de grupos con algún candidato
  que cumple la base y todos los criterios de S) / (N + 1). Nulo de grupos, N = 2000, semilla
  [20261128, 12, crc32(ficha)].
- *φ_i* = valor de Shapley exacto (4 jugadores, 16 coaliciones). Σφ = v(todos) − v(∅).
- *Fichas:* los 5 del embudo; como contraste, QU0089 (6.º) y QU0244 (destacado).
- *Lectura:* el criterio con mayor φ es el que más hace improbable por azar a ese quipu, es decir, "por qué fue
  elegido". Es descriptivo, no un test nuevo.
| X12 | Shapley exacto (unidades: −log10 p, "dígitos de evidencia"). Control: p con los 4 criterios ≈ p del embudo (0.0075 / 0.009; 0.056 / 0.042; 0.048 / 0.043; 0.060 / 0.049; 0.058 / 0.049). Criterio principal: **sumas parecidas** en QU0485 (φ = 1.30), QU0431 (0.86), QU0501 (1.02) y QU0231 (0.66); **orden decreciente** en QU0392 (0.48). Media del top 5: sumas 0.84, totales 0.27, orden 0.24, mitades distintas 0.06. Contraste: QU0089 se explica solo por totales (1/1) y QU0244 por sus totales 500/500 (0.64) | Los 5 fueron elegidos sobre todo porque **sus dos mitades suman casi lo mismo** de una forma que el azar rara vez produce. "Mitades distintas" casi no aporta evidencia: funciona como filtro de género (excluye copias), no como fuente de improbabilidad | `x12_resultados/` |

**E6 · Alineamiento local tipo bioinformática (Smith-Waterman) con valor, posición y color** (pre-registro, 28-nov ~10:30)
- *Motivo:* las tres variables que recomienda Rojas (valor, posición, color) y la propuesta de alinear
  secuencias. Se usa alineamiento **local** (no Needleman-Wunsch global), porque QU1001 (26 cuerdas) sería un
  tramo dentro de quipus más largos, y se calibra contra el azar como BLAST.
- *Secuencia:* cuerdas de nivel 1 en orden (posición), más un símbolo de **frontera** entre grupos registrados.
- *Valor sin escala:* rango percentil de cada valor dentro de su propio quipu (0 a 1).
- *Puntajes:*
  - cuerda con cuerda: s = s_v + s_c, con s_v = max(−2, 1 − 4·|Δrango|) (perfecto +1, esperado al azar −1/3);
    s_v = 0 si falta un valor; s_c = +0.5 si coincide el color, −0.25 si difiere, 0 si falta;
  - frontera con frontera: +1; frontera con cuerda: −3;
  - hueco: −1 por posición (lineal).
- *Referencias:* QU1001-Rojas (grupos [6, 15, 3, 1, 1], con color) es la **principal**. QU1001-Murra
  ([8, 13, 3, 1, 1], sin color) es secundaria.
- *% de similitud* = puntaje / puntaje de la referencia contra sí misma (se informa, pero no ordena).
- *p por ficha:* 1000 barajadas de cuerdas (valor y color juntos) con las fronteras fijas.
  p = (1 + #nulo ≥ obs) / 1001. Semilla [20261128, 6, crc32].
- *Población:* las 398 evaluables.
- *Pruebas:*
  - (a) **exceso a nivel corpus:** #fichas con p ≤ 0.05 frente al 5 % esperado (binomial);
  - (b) top 30 por p frente a E4b y frente a la v2 (hipergeométrica);
  - (c) percentil medio de los 5 del embudo frente a 10 000 quíntuplas al azar;
  - BH sobre las 398.
- *Control (antes de mirar el corpus):* QU1001-Rojas alineado como si fuera una ficha del corpus debe dar
  p ≤ 0.05. Si falla, el método no reconoce al propio modelo y no se interpreta el resto.
- *Criterio de corroboración:* (b) con E4b, p ≤ 0.05, **o** (c), p ≤ 0.05.

**E6b · Sensibilidad de E6 con nulo de grupos** (declarado **después** de ver E6, por la lección de E1 y E5: el
nulo de cuerdas destruye cualquier orden interno). Mismo puntaje que E6, pero las barajadas permutan grupos
enteros conservando su orden interno (las fronteras se mueven con ellos). 1000 permutaciones, semilla
[20261128, 66, crc32]. Se informa igual que E6, sin criterio de corroboración propio: es una prueba de
sensibilidad.
| E6 | Control: QU1001 como ficha, **p = 0.001** (pasa). (a) Nulo de cuerdas: 75 fichas con p ≤ 0.05 frente a 19.9 (Murra: 45). (b) Top 30: **8 en E4b frente a 3.8 esperados, p = 0.023**; v2 11 frente a 6.7, p = 0.047. (c) Embudo: percentil medio 0.31, p = 0.07; **QU0231 14.º de 398**; QU0392 64.º. BH: q mínimo 0.066. Rojas frente a Murra: Spearman 0.42 | **Corrobora** según el criterio pre-registrado (b): el alineamiento con valor, posición y color tiende a elegir los mismos quipus que el embudo. El exceso global (a) es sospechoso, porque el nulo de cuerdas destruye el orden interno (ver E6b) | `e6_resultados/` |
| E6b | Nulo de grupos: exceso global **15 frente a 19.9 (p = 0.90)**; Murra 12 frente a 19.9. Top 30: **8 en E4b frente a 3.8, p = 0.023** (igual que E6). Embudo: QU0392 **2.º**, QU0231 30.º | **El exceso global de E6 desaparece con el nulo de grupos**, igual que en E5. La coincidencia con la lista del embudo se mantiene | `e6b_resultados/` |

**X13 · Inyección y recuperación (potencia del método)** (pre-registro, 28-nov ~11:00)
- *Pregunta:* si hubiera quipus del género Huánuco en el corpus, ¿nuestro método los encontraría?
- *Huéspedes:* 60 fichas evaluables elegidas al azar (semilla 20261128).
- *Inyección:* se inserta, en una frontera de grupo al azar del huésped, un bloque sintético con la estructura del
  modelo:
  - lectura **Rojas**: grupos [6, 15, 3, 1, 1], con colores; o lectura **Murra**: [8, 13, 3, 1, 1], sin color;
  - valores = valores de la lectura × escala k (log-uniforme en [0.05, 2]) × (1 + ε), con ε ~ U(−σ, σ) por
    cuerda, redondeados a entero ≥ 0;
  - σ ∈ {0, 0.10, 0.20, 0.30}.
- *Detector 1 (embudo):* pasa alguna variante con mitades no paralelas y p con nulo de grupos ≤ 0.05
  (puntajes de E5, min-p, 500 permutaciones).
- *Detector 2 (E6):* p del alineamiento con referencia Rojas ≤ 0.05 (nulo de cuerdas, 500 permutaciones).
- *Falsos positivos:* el mismo detector sobre los huéspedes sin inyección.
- *Criterio de lectura (fijado antes):*
  - con σ = 0.10 en la lectura Rojas, recuperación del embudo ≥ 80 % → el resultado negativo del corpus es
    **informativo** ("si existieran, los veríamos");
  - < 50 % → el resultado negativo es **no concluyente**;
  - entre 50 y 80 % → potencia parcial.
| X13 | Recuperación del **embudo** (p ≤ 0.05) con la lectura Rojas: σ 0 → **100 %**, 0.10 → **100 %**, 0.20 → 92 %, 0.30 → 70 %. Con Murra: 97 / 85 / 70 / 48 %. Falsos positivos (huéspedes sin inyección): **1.7 %** (1/60). E6: recuperación 95-98 % con Rojas y 70-75 % con Murra, pero **20 % de falsos positivos** | **Veredicto pre-registrado: informativo.** Si hubiera quipus tipo Huánuco que difieran hasta ~20 % del modelo y se registraran con sus grupos, el embudo los detectaría casi siempre. Además, los 6 que encontramos con p ≤ 0.05 son lo que se espera de los falsos positivos (1.7 % × 398 ≈ 6.8). E6 detecta bien, pero su nulo de cuerdas da muchos falsos positivos (coherente con E6b). Límite: la inyección conserva la agrupación del modelo; si un quipu del género estuviera registrado con otros grupos, la recuperación sería menor | `x13_resultados/` |

## Ronda 3 (28-nov ~11:10): firma integrada y consenso

**v3 · Firma integrada** (`firma_v3.md`, pre-registro en el commit 8dbc050): perfil de seis categorías y
redondez (de la firma de invariantes del repo `pregunta2`) con la estructura N2, mitades no paralelas y nulo de
grupos (del embudo). Resultados en `resultados_v3/`.

**X14 · Inyección y recuperación de la v3**: mismo diseño, huéspedes y bloques que X13 (`firma_v3.md` §6.1).

**X15 · Consenso de cinco líneas de evidencia** (pre-registro, 28-nov ~11:15, antes de calcularlo)
- *Motivo:* ningún método aislado sobrevive a la corrección por comparaciones múltiples (embudo, v3, E6b). Un quipu
  que aparece arriba en varias líneas que miden cosas distintas es un candidato más robusto que el primero de una sola.
- *Líneas* (sobre las 398 evaluables):
  - L1 **embudo**: p con nulo de grupos de E5 (`e5_resultados/fichas_grupos.csv`; sin candidato → p = 1);
  - L2 **v3**: p con nulo de grupos (`resultados_v3/fichas.csv`);
  - L3 **alineamiento E6b**: p_rojas con nulo de grupos (`e6b_resultados/ranking.csv`);
  - L4 **vecinos E3b**: puesto por rasgos globales (`e3b_resultados/ranking.csv`; solo 159 fichas con ≥ 80 % de valores);
  - L5 **firma de invariantes** (repo `pregunta2`): puntaje (`x15_entradas/invariantes_ranking.csv`; por quipu, se asigna a la ficha #1).
- *Señal en una línea:* estar en el 10 % superior de esa línea (los 40 primeros de 398). Orden: p ascendente
  (desempate por puntaje) en L1-L3, puesto en L4, puntaje descendente en L5. Fuera de la línea → sin señal.
- *Consenso k* = número de líneas con señal. **Top 5 = mayor k**; desempate por el percentil medio en las cinco
  líneas (fuera de una línea = percentil 1, el peor).
- *Calibración:* 10 000 permutaciones independientes de cada línea entre las 398 fichas: p de que alguna ficha
  alcance el k máximo observado y p del número de fichas con k ≥ 3.
- *Límite declarado:* las líneas no son independientes (comparten datos y, L1 y L2, la estructura N2), así que
  la calibración es optimista. Es exploratorio y no reemplaza a la v3.

## Ronda 4 (28-nov ~12:40): ideas tomadas de los repos de otras propuestas públicas

Pre-registro escrito antes de correr. Candidatos evaluados: el top 5 de la v3-forma (QU0100, QU0054, QU0501,
QU0271, QU0411), el 6.º (QU0155) y QU0244 como contraste.

**X16 · Especificidad con modelos falsos** (idea de una propuesta pública)
- *Modelos falsos:* las 179 permutaciones distintas de (800, 700, 800, 580, 500, 500) diferentes de la real
  (6! / (2!·2!) = 180 en total). Mismas sumas, otro orden.
- *Para cada ficha con candidato v3:* forma máxima (W = 1.0, misma búsqueda y restricciones) contra cada uno de los
  180 objetivos; **rango del modelo real** entre los 180 (1 = el real es el que mejor calza).
- *Criterio por candidato:* **específico** si el real queda en el 5 % superior (rango ≤ 9).
- *Línea base:* la distribución del rango en las 112 fichas con candidato. Si los 5 tienen rangos mejores que la
  línea base (Mann-Whitney unilateral, p ≤ 0.05), su parecido es específico de Huánuco y no una regularidad general.

**X17 · Auditoría física en la edición Large** (idea de una propuesta pública)
- *Cuerdas auditadas:* las de los bloques A, B, C, D, E y F del mejor candidato de cada ficha
  (`okr_cord` por `cord_id`).
- *Banderas:*
  - **rota o cortada** (TERMINATION B o C): faltan nudos y el valor es una cota inferior;
  - **nudo de dirección incierta** (DIRECTION U o vacía en `okr_knot`);
  - **nota de cuerda** (CORD_NOTES no vacía), que se lee a mano;
  - notas del quipu (`okr_khipu_main.NOTES`, CONDITIONOFKHIPU), que se leen a mano.
- *Línea base:* la tasa de cada bandera en todas las cuerdas de nivel 1 de las 398 evaluables.
- *Criterio:* un candidato queda **en duda** si ≥ 1 cuerda de sus bloques está rota o cortada, o si las notas
  del quipu cuestionan la lectura de los valores. No se saca del top 5: se informa junto a él.

**X18 · Sensibilidad por candidato y 5.º contra 6.º** (idea de la búsqueda asistida por IA)
- *Configuraciones:* W ∈ {0.6, 0.7, 0.8, 1.0} × umbral de p ∈ {0.05, 0.10} = 8 tops 5.
- *Tabla:* en cuántas de las 8 configuraciones aparece cada ficha.
- *5.º contra 6.º:* QU0411 frente a QU0155 en forma, p, consenso (X15), X16, X17 y X18.

## Ronda 5 (28-nov ~13:00): mejoras probadas

Regla de la ronda: una variante solo reemplaza a la v3-forma si, en la misma inyección que X14 (mismos huéspedes y
bloques), **no baja la recuperación en más de 5 puntos en ninguna condición y no sube los falsos positivos por
encima de 5 %**. Si no la cumple, se informa como sensibilidad.

**X19 · p de parecido específico**
- *Estadístico:* Δ = forma con el modelo real − máxima forma con los 179 modelos falsos (X16), cada uno con su propia
  búsqueda completa (W = 1.0, N2, mitades no paralelas, completos). Δ > 0 = calza mejor con Huánuco que con
  cualquier reordenamiento de sus sumas.
- *p_esp:* nulo de grupos, 500 permutaciones, Δ recalculado en cada una. Semilla [20261128, 19, crc32].
- *Población:* las 112 fichas con candidato v3. BH sobre ellas.
- *Lectura:* candidatos con p_esp ≤ 0.05 y p_v3 ≤ 0.05 = "parecido específico y no casual". Exceso a nivel corpus:
  número con p_esp ≤ 0.05 frente al 5 % (binomial).
- *Potencia:* inyección X14 con el detector "p_esp ≤ 0.05".

**X20 · Limpieza de datos**
- *Cuerdas superiores:* se excluyen las cuerdas de nivel 1 con `okr_classification` = 'T' (116 en Medium); los grupos
  se recalculan sin ellas.
- *Cuerdas rotas o cortadas* (TERMINATION B o C en Large): su valor pasa a "sin valor" (cota inferior, no exacta).
  Un candidato con alguna de ellas deja de ser completo.
- *Corrida:* v3-forma completa (1000 permutaciones) con los datos limpios; se informa el top 5 y cuántos del
  top 5 original se mantienen. Es sensibilidad de los datos, no un detector nuevo.

## Ronda 6 (28-nov ~13:20): color relativo ("tu blanco es mi marrón")

**X22 · Color relativo** (pre-registro, antes de correr). Motivo: en la charla del 28-nov se explicó que, cuando dos
khipukamayuq se encontraban, traducían sus convenciones de color ("tu blanco es mi marrón"). Si el color es una
convención local, lo comparable entre quipus no es el color absoluto sino **qué bloques comparten color y cuáles
contrastan**. La guía del modelo también pide "no asumir color = servicio".
- *Bloques:* A, B, C, D, E y F del mejor candidato v3-forma (W = 1.0) de cada ficha; en QU1001-Rojas, sus bloques reales.
- *Firma relativa de color:* para cada par de bloques (15 pares), el solapamiento de sus distribuciones de color
  O = Σ_c min(p_i(c), p_j(c)). Es invariante a renombrar los colores (una biyección de colores no la cambia).
- *Similitud con Huánuco:* 1 − media |O_candidato − O_modelo| sobre los 15 pares. Cuerdas sin color se excluyen
  del bloque; un bloque sin ninguna cuerda con color invalida la ficha.
- *p:* 2000 permutaciones de los colores entre las cuerdas de nivel 1 de la ficha (valores y bloques fijos).
  Semilla [20261128, 22, crc32].
- *Control (compuerta):* QU1001-Rojas contra sí mismo debe dar p ≤ 0.05. Si falla, la estructura relativa de color
  del modelo no es distintiva y no se interpreta el resto.
- *Fichas:* top 5 de la v3-forma, el 6.º (QU0155) y QU0244. Descriptivo: no cambia la lista.

## Ronda 7 (28-nov ~13:30): detector integrado (dos lentes)

**Contexto.** A3 (rama `prueba-ab`, script `a345_potencia_umbrales.py`; reproducido aquí con sus mismas semillas,
resultados copiados en `a345_resultados/`) muestra que, con bloques del mismo género pero con el reparto alterado
(×0.6 a ×1.4 por categoría), el **embudo** recupera más que la **v3-forma** (90 % frente a 77 % con σ = 0.10). X14
muestra lo contrario con el perfil exacto de Huánuco y con la lectura de Murra. Cada lente ve mejor un tipo de
parecido.

**X23 · Detector integrado** (pre-registro, antes de correr)
- *Estadísticos:* las 9 variantes del embudo (puntajes de E5: mitades no paralelas) y la forma de la v3 (W = 1.0),
  calculados sobre **la misma** permutación de grupos.
- *p integrado:* min-p de Westfall-Young sobre las 10 estadísticas (`min_p_calibrado`), con un solo nulo de grupos
  conjunto. Corrige por haber mirado con dos lentes. Corpus: 1000 permutaciones, semilla [20261128, 23, crc32].
- *Validación (mismos 60 huéspedes):* plantados exactos de Rojas y Murra (bloques idénticos a X13, σ 0-0.30),
  plantados con reparto alterado (bloques idénticos a A3, σ 0-0.20) y huéspedes sin plantar (falsos positivos).
  500 permutaciones.
- *Regla de adopción:* X23 pasa a ser el detector de la respuesta si (1) sus falsos positivos son ≤ 5 % y (2) en
  cada condición recupera al menos el máximo de las dos lentes menos 5 puntos (no pierde contra la mejor). Si no la
  cumple, la respuesta sigue siendo la v3-forma y X23 se informa como sensibilidad.
- *Top 5 si se adopta:* menor p integrado; desempate por mayor forma v3. Se muestra el 6.º.

## Rama `prueba-ab` (28-nov ~13:00): bloques A (validación) y B (etnohistoria y comparación)

Pre-registro escrito antes de correr. Nada de esto cambia `main` hasta que el equipo lo apruebe.

**A1 · Orden firme del embudo.** Para las 50 fichas de E4b: p con nulo de grupos (la misma regla de E5) con
**10 000 permutaciones**, semilla [20261128, 101, crc32]. Se informa el nuevo top 5 y el error estándar de
Monte Carlo de cada p. *Lectura:* si el nuevo top 5 coincide con el actual, el orden queda confirmado. Si
cambia, el top 5 oficial pasa a ser el de 10 000 (más preciso), y se declara.

**A2 · Estabilidad del top 5.** Las mismas 50 fichas, 1000 permutaciones, **10 semillas** distintas
([20261128, 102, s, crc32], s = 0..9). Frecuencia con la que cada ficha queda en el top 5.

**A3 · Potencia justa: embudo frente a v3-forma.** Mismos 60 huéspedes y misma inserción que X13, pero el bloque
plantado tiene **proporciones distintas** a las de Huánuco:
- cada una de las 4 categorías (1-2, 3-6, 7-12, 13-21) se multiplica por un factor U(0.6, 1.4) propio;
- los dos totales comparten el mismo factor;
- se exige el orden del modelo en cada mitad (categoría 1 > categoría 2 > total), y se re-sortea si no se cumple;
- después, ruido por cuerda σ ∈ {0, 0.10, 0.20}.

Los detectores son el embudo (puntajes de E5, nulo de grupos) y la v3 con W = 1.0 (su `puntaje` y su
`nulo_grupos`). 500 permutaciones cada uno; falsos positivos sobre los huéspedes sin inserción. Semilla
[20261128, 103, crc32]. *Lectura:* si la v3 recupera ≥ 10 puntos más que el embudo con σ = 0.10, tiene mejor
potencia para el **género** (no solo para el perfil exacto); si no, el embudo es igual o más general.

**A4 · Sensibilidad de umbrales del embudo.** Recalcular la lista del embudo (E5, nulo de grupos, 1000
permutaciones) con similitud de paralelismo 0.7 y 0.9 (en lugar de 0.8) y con mínimo de cuerdas por mitad 3 y 5
(en lugar de 4). Se informa el solapamiento del top 5 con el oficial en cada caso.

**A5 · X13 con otra agrupación.** Mismo X13 (lectura Rojas, σ ∈ {0, 0.10, 0.20}) con el bloque plantado
registrado como (a) [6, 15, 5] (cuerdas 22-26 en un grupo) y (b) [2, 4, 6, 9, 3, 1, 1] (cada mitad partida en
sus dos categorías). Recuperación del embudo.

**B1 · QU0244, comprobación independiente** del resumen interno reportado por una propuesta pública (H-005: suma del
grupo 6 = 2018 = cuerda #57; grupo 8 = 220 = #60; grupo 7 = 2761 ≈ #58 + #59 = 2763). Se recalcula desde
nuestro corpus Medium. Descriptivo; se cita la fuente.

**B2 · Candidatos de otras propuestas públicas en nuestro detector.** Para los top 5 públicos de otras propuestas públicas (propuestas públicas) y de la v3: ¿son evaluables?, ¿pasan la v2?, ¿tienen mitades no paralelas?, ¿qué
p tienen en el embudo (E5) y qué puesto en E6? Descriptivo; se cita cada equipo.

### Resultados de la rama `prueba-ab`

Ver `RESULTADOS_AB.md`. Desviación declarada: en A4, "mínimo 3 cuerdas por mitad" se eliminó porque es
idéntico a "mínimo 4" (F3 exige bloques de ≥ 2 cuerdas, así que una mitad de 3 no tiene corte válido). El primer
intento falló por eso (array vacío), y se volvió a correr sin esa configuración.

## Ronda 8 (28-nov ~17:30): magnitud

**X25 · ¿El parecido sobrevive si se exige la magnitud del modelo?** (pre-registro, antes de correr). Motivo: el
equipo una propuesta pública reporta que "la coincidencia solo existe sin magnitud", y la v3 mide el reparto sin escala.
- *Ventana:* el total de las seis sumas T debe estar entre 388 y 38 800 (un orden de magnitud a cada lado de 3 880,
  el total de Huánuco). Un registro de una unidad decimal menor (una pachaka de 100 casas) o mayor queda dentro.
- *Puntaje y nulo:* los de la v3-forma (W = 1.0), con la ventana aplicada también dentro del nulo de grupos (1000
  permutaciones, misma semilla que la v3).
- *Población:* las 398 evaluables. Se informa: cuántas fichas tienen candidato en la ventana, cuántas con p ≤ 0.05
  frente al 5 % esperado, y qué pasa con cada uno de los cinco de la respuesta.
- *Lectura:* es sensibilidad, no cambia la lista. Si los candidatos con magnitud del modelo siguen con p ≤ 0.05, el
  parecido no depende de ignorar la escala.

## Ronda 9 (28-nov ~18:15): ataques de una propuesta pública

**X26 · ¿Nuestros candidatos resisten los ataques de una propuesta pública?** (pre-registro; idea y definiciones de su repo
un repositorio público, `results/matriz_robustez.md`, citado). De sus 8 ataques ya tenemos 5 (mezcla por
grupos, BH, p_esp con 179 permutaciones, pesos, y el color no entra a nuestro puntaje). Corremos los dos que faltan,
con nuestro detector integrado (X23, 500 permutaciones):
- **Al revés:** el registro leído en el otro sentido (cuerdas y grupos invertidos). Pasa si p ≤ 0.05.
- **Corridas:** nulo que mueve juntas las cuerdas contiguas de igual valor (con los límites de grupo fijos). Pasa si
  p ≤ 0.05.
- *Fichas:* nuestro top 5, QU0054, QU0100 y QU0244; y sus cuatro candidatos (QU0479, QU0007, QU0465, QU0128) en
  nuestro detector, como contraste. Descriptivo: no cambia la lista.

## Ronda 10 (28-nov ~19:00): precisión del orden del detector integrado

**X27 · ¿El top 5 del detector integrado depende del ruido de las permutaciones?** (pre-registro, antes de correr)
- *Motivo:* X23 usa 1000 permutaciones (error de Monte Carlo ≈ 0.005-0.007 alrededor de p = 0.03-0.05) y X26, con
  500 y otra semilla, da otros p para las mismas fichas (QU0501: 0.025 en X23, 0.016 en X26; QU0100: 0.055 y 0.044).
  El 5.º (QU0411, 0.030) y el 6.º (QU0054, 0.052) están cerca.
- *Fichas:* las 13 con p ≤ 0.10 en `x23_resultados/corpus.csv`.
- *Qué se corre:* el mismo `p_integrado` de X23, sin cambios, con **10 000 permutaciones** (semilla
  [20261128, 27, crc32(ficha)]), y además 10 semillas × 1000 permutaciones (estabilidad, como A2).
- *Regla:* es el mismo estimador con menos ruido, no un método nuevo. **El top 5 oficial pasa a ser los cinco de
  menor p con 10 000 permutaciones** (desempate por la forma). Si coincide con X23, la lista no cambia. Se reporta
  el error de Monte Carlo y cuántas veces entra cada ficha al top 5 en las 10 semillas.

### Resultado de X27 (28-nov ~19:30)

| Ficha | p X23 (1000) | p con 10 000 | Error MC | Veces en el top 5 (10 semillas) |
|---|---|---|---|---|
| QU0271 | 0.010 | **0.012** | 0.001 | 10 |
| QU0485 | 0.011 | **0.013** | 0.001 | 10 |
| QU0155 | 0.012 | **0.015** | 0.001 | 10 |
| QU0501 | 0.025 | **0.019** | 0.001 | 10 |
| QU0411 | 0.030 | **0.026** | 0.002 | 10 |
| QU0100 (6.º) | 0.055 | 0.046 | 0.002 | 0 |
| QU0054 | 0.052 | 0.066 | 0.003 | 0 |
| QU0244 | 0.067 | 0.076 | 0.003 | 0 |

- **El top 5 no cambia** (mismas fichas, mismo orden) y entra completo en las 10 semillas: la lista no depende del
  ruido de las permutaciones. Desde aquí, los p de referencia del top 5 son los de 10 000 permutaciones.
- Las diferencias con X26 (500 permutaciones, otra semilla) son ruido de Monte Carlo.
- QU0100 baja a 0.046: con 10 000 permutaciones hay 6 fichas con p ≤ 0.05 (5.7 esperadas por azar). QU0054 sube a
  0.066.
- *Corrección al pre-registro:* decía "las 13 fichas con p ≤ 0.10"; con ese mismo criterio son 20, y se corrieron las
  20. El número estaba mal contado; el criterio no cambió.
- Archivos: `x27_resultados/orden.csv`, `x27_resultados/resumen.json`, `x27_log.txt`.

## Ronda 11 (28-nov ~19:40): ¿el bloque del candidato aparece una sola vez?

**X28 · Regla "una sola vez"** (pre-registro, antes de correr; idea duna propuesta pública, láminas "Paso 4: que aparezca
UNA sola vez", citado; respaldo documental: el censo de Canta y Guaura de 1549 es un bloque repetido por pueblo,
`ETNOHISTORIA.md`).
- *Hipótesis:* en Huánuco las seis categorías se registran una vez. Si el bloque del candidato (sus dos mitades) se
  repite en otra parte del mismo quipu, es un **formato de tabla** (un bloque por pueblo o por año), no el tipo
  Huánuco.
- *Fichas:* el top 5 (QU0271, QU0485, QU0155, QU0501, QU0411) y las menciones QU0100, QU0054 y QU0244.
- *Bloque del candidato:* los dos grupos que forman sus mitades, HA y HB (v3: posiciones del mejor candidato de
  `firma_v3.puntaje`; embudo: `det_HA` y `det_HB` de `e4b_resultados/lista.csv`, según la lente que eligió la ficha).
- *Repetición:* otro par de grupos consecutivos (g, g+1) que no comparte grupos con el candidato y que cumple
  cualquiera de estas dos condiciones:
  - (a) **como una propuesta pública:** mismos tamaños que HA y HB y los mismos colores cuerda por cuerda;
  - (b) **por valores:** mismos tamaños y similitud ≥ 0.8 en las dos mitades (1 − Σ|a − b| / Σ(a + b), la misma
    medida del filtro de mitades copiadas; las cuerdas sin valor se omiten de la cuenta).
- *Controles:* QU1001 (Rojas) no debe repetir su bloque. QU0009 (el ejemplo una propuesta pública) debe repetirlo: se prueban sus
  grupos 1-2 contra el resto con la condición (a).
- *Regla:* **descriptiva, no cambia la lista.** Un candidato con repetición se marca "formato de tabla" en la tabla de
  evidencia.

### Resultado de X28 (28-nov ~19:45)

| Ficha | Bloque (grupos, tamaños) | ¿Se repite? |
|---|---|---|
| QU0271 | 18-19 (7, 5) | No |
| QU0485 | 28-29 (4, 4) | No |
| QU0155 | 2-3 (4, 4) | No |
| **QU0501** | 5-6 (11, 10) | **Sí, por la regla (b):** grupos 16-17, similitud 0.97 y 0.91 |
| QU0411 | 11-12 (6, 4) | No |
| QU0100 | 1-2 (12, 5) | No |
| QU0054 | 13-14 (6, 6) | No |
| QU0244 | 6-7 (4, 8) | No |

- **Controles:** QU1001 no repite su bloque ✓. **El control una propuesta pública no se reproduce:** en nuestro corpus (edición
  Medium) QU0009 tiene grupos de 5, 6, 5, 7 y 5 cuerdas, no 2 + 4 + 2 + 4 como en sus láminas. Probablemente agrupan
  las cuerdas de otra forma; no podemos comprobar la sensibilidad de la regla con su ejemplo.
- **QU0501 queda marcado "formato de tabla", con un matiz:** la regla lo marca, pero el grupo 16 tiene 10 de 11
  cuerdas sin valor, así que la similitud 0.97 de esa mitad descansa en una sola cuerda. Es un punto débil de la regla
  (b) tal como la escribimos.
- **Observación posterior, no pre-registrada (exploratoria):** la secuencia de tamaños de grupo de QU0501 es
  1, 2, **12, 8, 11, 10, 5**, 6, **12, 8, 11, 10, 5**, **14, 8, 11, 10, 5**, 1. El bloque de cinco grupos (8, 11, 10, 5
  y uno de 12 o 14) aparece **tres veces**, y el candidato (grupos 5 y 6) está dentro del primero. Con el segundo
  bloque la similitud es 0.78 y 0.73, apenas debajo del umbral. Es la forma de una tabla (un bloque por unidad, año o
  depósito), como las cuentas repetidas de Inkawasi (Urton y Chu) y el censo por pueblos de Canta (1549).
- **Lectura:** la regla no cambia la lista. QU0501 sigue siendo el candidato con más señales (dos lentes, específico,
  magnitud, corridas), pero **es probable que sea una tabla de cuentas** y no un registro único como Huánuco. Eso hay
  que decirlo en la ficha de evidencia y en el pitch.
- Archivos: `x28_una_vez.py`, `x28_resultados/resumen.json`.

## Ronda 12 (28-nov ~18:35): cuerdas sin nudos

> Al juntar las ramas (28-nov, noche), esta ronda y la siguiente se renumeraron: X27 → **X29** y X28 → **X30**,
> porque en la otra copia del repo ya existían otro X27 (precisión) y otro X28 ("una sola vez"). El contenido y las
> horas no cambian.

**X29 · "Sin nudos = 0"** (antes X27) (pre-registro, antes de correr). Rojas respondió en Discord (17:32) que una cuerda sin nudos
vale 0. Hasta ahora tratábamos `no_knots` como dato faltante (12 628 de las 37 526 cuerdas de nivel 1), igual que los
vacíos. Se repite el detector integrado (X23, 1000 permutaciones, mismas semillas) con las cuerdas `no_knots` = 0; los
vacíos de verdad (sin estado `available` ni `no_knots`) siguen siendo faltantes. Se informa el exceso a nivel corpus,
el nuevo top 5 con la regla de X23 y qué pasa con el top 5 actual. Es sensibilidad: la respuesta solo cambiaría si el
equipo lo decide, porque las bases dicen "vacío ≠ 0".

## Ronda 13 (28-nov ~19:00): "sin nudos = 0" como lectura oficial

**Decisión del equipo** (no de un resultado): el especialista confirmó que una cuerda sin nudos vale 0 y las bases
dicen que no hay datos faltantes. Desde aquí la lectura oficial es la de X29: `no_knots` = 0. Las 96 cuerdas con
`invalid_contribution` u `omitted_knots` siguen como faltantes (sus nudos no permiten leer el valor). Lo declaramos
porque la decisión se tomó después de ver X29.

**X30 (antes X28) · Validación y evidencia con esa lectura** (pre-registro, antes de correr). Se repite la validación de X23 con la
misma regla, los mismos 60 huéspedes y las mismas semillas, ahora con `no_knots` = 0 (huéspedes y modelos). La lista
oficial es el top 5 de X29 por la regla de X23 (p, desempate por forma). Para cada uno de los 6 primeros y para los
cinco de la lista anterior se informa: lente, p, q de Benjamini-Hochberg, especificidad (puesto del orden real entre
los 180 reordenamientos de las seis sumas), color relativo (X22), cuerdas rotas del candidato (Large) y cuántas veces
aparece en el quipu la secuencia de tamaños de grupo del candidato (regla una propuesta pública: "aparece una sola vez"). La lista
no cambia por estos resultados: son la evidencia a favor y en contra.

## Ronda 14 (28-nov ~19:45): precisión con la lectura oficial

**X31 · X27 con "sin nudos = 0"** (pre-registro, antes de correr). Con 500 permutaciones y otra semilla (ataques de
X26 repetidos en X30), QU0491 da p = 0.048 en vez de 0.011: el orden de la nueva lista podría ser ruido. Se aplica la
regla de la Ronda 10 a la lectura oficial: las 35 fichas con p ≤ 0.10 en `x29_resultados/corpus.csv`, mismo
`p_integrado`, 10 000 permutaciones y 10 semillas × 1000. **El top 5 oficial son los cinco de menor p con 10 000
permutaciones** (desempate por la forma).

**Agregados a X30 después del pre-registro** (descriptivos, no cambian la lista): magnitud (X25), regla "una sola
vez" (X28) y ataques de una propuesta pública (X26), todos con la lectura de ceros.

### Resultados de X30 y X31 (28-nov ~20:30)

- **Validación con ceros (X30):** Rojas 100 / 100 / 97 / 93 %, Murra 98 / 93 / 92 / 78 %, reparto alterado
  93 / 93 / 85 %; falsas alarmas 3.3 % (2 de 60). El campo `adoptado: false` de `validacion.json` compara contra
  las lentes medidas con la lectura anterior y no aplica aquí: la lectura la decidió el equipo, no esta regla.
- **Orden con 10 000 permutaciones (X31):** QU0049 0.009, QU0118 0.013, QU0491 0.014, QU0155 0.015 y QU0485 0.015.
  Son los mismos cinco que con 1000 (`cambia: false`); cuatro entran al top 5 en 10 de 10 semillas y QU0491 en 8.
  6.º QU0432 (0.031). 13 fichas con p ≤ 0.05 (14.1 esperadas sobre 281).
- **Evidencia (X30):** QU0118 resiste 3 de 4 pruebas (específico 7.º de 180, magnitud 0.016, una sola vez; no las
  corridas). QU0491 tiene las 13 cuerdas del candidato rotas y QU0049 números de 2 a 5.
- Archivos: `x30_resultados/` (`validacion.json`, `evidencia.json`, `magnitud.json`, `ataques.json`, `oficial.json`),
  `x31_resultados/`, `x31_log.txt`.

## Rama `experimento/embeddings` (28-nov ~19:40): embedding de ventanas

> Al juntar con `ramamikin` (28-nov, noche), los experimentos de esta rama se renumeraron X29 → **X33**, X30 → **X34**,
> X31 → **X35**, X31b → **X35b** y X32 → **X36**, y sus rondas 12-13 pasan a **15-16**, porque en la otra rama ya existían
> otros X29-X31 y otras rondas 12-14 (la lectura "sin nudos = 0"). El contenido y las horas no cambian. Las claves
> internas de los JSON (`x30`, `x31`) quedan como se escribieron.

**X33 · ¿Un embedding aprendido del corpus encuentra el patrón de Huánuco, u otros patrones?** (pre-registro, antes de
correr; exploratorio, **no cambia la respuesta**)
- *Representación:* cada ventana de **26 cuerdas seguidas** (el largo del modelo) de cada ficha evaluable, con tres
  canales por cuerda:
  - valor / suma de la ventana (sin escala; sin valor = 0);
  - cuerda sin valor (0/1);
  - la cuerda empieza un grupo (0/1).
  Son 78 números por ventana. Las fichas con menos de 26 cuerdas quedan fuera.
- *Embedding:* PCA aprendido sobre todas las ventanas del corpus (solo numpy). Se guardan los componentes que
  explican el 90 % de la varianza, con un tope de 16.
- *Parecido de una ficha:* la mayor similitud coseno entre alguna de sus ventanas y la ventana de QU1001 (Rojas).
- *¿Azar?:* nulo de grupos (los grupos de la ficha se barajan enteros), 200 permutaciones por ficha.
- *Validación (como X13):* los mismos 60 huéspedes y la misma inyección del modelo (Rojas y Murra; ruido 0, 10, 20 y
  30 %). Recuperación = p ≤ 0.05; falsas alarmas = huéspedes sin nada plantado con p ≤ 0.05.
- *Corpus:* fichas con p ≤ 0.05 frente a las esperadas (binomial), top 5 y coincidencia con el top 5 oficial.
- *Descubrimiento (descriptivo):*
  - (a) k-medias con k = 8 sobre las ventanas, con perfil medio y sitios sobrerrepresentados por grupo;
  - (b) pares de ventanas **de quipus distintos** casi idénticas (coseno ≥ 0.99, ventanas con ≥ 20 cuerdas con
    valor), como posibles cuentas duplicadas entre quipus.
- *Lectura pre-registrada:*
  - si recupera ≥ 80 % con 10 % de ruido y tiene ≤ 5 % de falsas alarmas, es un método válido y se reporta su
    coincidencia con el top 5;
  - si no, es un negativo: el embedding no ve el género.

### Resultado de X33 (28-nov ~20:00)

- *Embedding:* 24 988 ventanas de 313 fichas (85 tienen menos de 26 cuerdas). **Con el tope de 16 componentes solo se
  retiene el 57 % de la varianza** (se esperaba 90 %): las ventanas de quipus no se comprimen bien.
- *Controles:* Rojas 1.00, Murra 0.92.
- *Validación:*

  | Plantado | Sin ruido | 10 % | 20 % | 30 % |
  |---|---|---|---|---|
  | Rojas | 100 % | 100 % | 100 % | 100 % |
  | Murra | 58 % | 58 % | 60 % | 57 % |

  **Falsas alarmas: 6.7 %** (4 de 60).
- **Veredicto pre-registrado: no válido** (falsas alarmas > 5 %). El embedding reconoce la ventana exacta de Rojas, pero
  pierde 4 de cada 10 con la lectura de Murra. Mide el parecido con una reconstrucción, no con el género.
- *Corpus:* 20 de 313 con p ≤ 0.05 frente a 15.7 esperadas (p = 0.16): **sin exceso**, como los demás métodos. Del top
  5 oficial, coinciden QU0155 (1.º aquí) y QU0501 (9.º).
- *(a) k-medias:* los grupos se separan sobre todo por **cuerdas faltantes** (de 9 % a 78 % en promedio) y por **sitio**
  (Lluta Valley, Paracas, Huacho, Armatambo). Es lo mismo que la literatura encontró con clustering: calidad del dato
  y procedencia, no tipo de documento. La ventana de Huánuco cae en el grupo con más inicios de grupo, donde Huacho,
  Paracas e Incahuasi están sobrerrepresentados.
- *(b) Ventanas casi idénticas entre quipus distintos* (coseno ≥ 0.99 en el embedding y en los valores): **4 pares**:

  | Par | Museos / sitios | Qué se ve |
  |---|---|---|
  | QU0048 – QU0346 | Museo Nacional de Arqueología (Costa Sur) – Världskulturmuseet, Gotemburgo (Nazca) | **Los mismos números en 26 cuerdas seguidas** (1590, 1605/1615, 960, 855, 3848/3840, 1856, 2578, 89…), con diferencias de lectura de unas pocas unidades. Puede ser una **cuenta duplicada entre dos quipus de museos distintos** o el mismo registro catalogado dos veces |
  | QU0006 – QU0343 | National Museum of the American Indian – Gotemburgo (Paracas) | El mismo ciclo de cuerdas (un valor grande cada siete), a otra escala (× 3.5-4): mismo formato |
  | QU0490 – QU0499 | Inkawasi – Inkawasi | Mismo ciclo, con una constante que se repite (208 y 47): tablas de almacén pareadas, como describen Urton y Chu |
  | QU0479 – QU0501 | Inkawasi – Inkawasi | **Las cuerdas 2-27 de QU0501 repiten el perfil de las cuerdas 1-26 de QU0479** (347/197, 332/190, 34/22…; escala ≈ 0.57) |

- **Lectura:**
  - Como detector del tipo Huánuco, el embedding es un **negativo**.
  - Como herramienta de descubrimiento sí aporta: encuentra **cuentas emparentadas entre quipus**, incluido un par
    entre dos museos de dos países (QU0048 – QU0346), que habría que revisar en las fichas de catálogo.
  - Además, QU0501 está emparentado con QU0479, otro quipu de Inkawasi. Eso refuerza que QU0501 forma parte de un
    sistema de cuentas de almacén (X28), y que su parecido con Huánuco puede ser del formato y no del género.
- Archivos: `x33_embeddings.py`, `x33_resultados/`, `x33_log.txt`.

## Ronda 15 (antes 12; 28-nov ~20:15): familias de formato y firma local (charla de Rojas)

Fuente nueva: transcripción de la charla de Alejo Rojas sobre el modelo (hackatón, 27-nov). Lo que importa aquí:
- *"El quipu se define en esencia por el formato, por la composición."*
- En la base de datos se deben esperar **pocos quipus de planificación** como Huánuco. Lo que debería haber son
  **quipus locales "de ejecución o de rendimiento"**, y el 98 % del corpus es de Lima e Ica.
- En la **costa no existen** las dos categorías de 500 (guerra y siembra). Lo que se debe buscar ahí es el "universo"
  de las **seis categorías locales**, en el orden estándar: extractores, tejedores, pastores, productores, cazadores y
  artesanos. Según Rojas, esa secuencia "debería existir en la cabeza de todo habitante".
- Las categorías pueden ir como "**seis grupos de cuerdas separados**". El espaciado entre grupos es el criterio
  general.
- En las cuerdas 7-21 del modelo, las seis categorías locales suman **360 / 440 / 240 / 180 / 40 / 120** con la lectura
  de Rojas (que agregó oro 120 y plata 60 por decisión propia) y **180 / 440 / 240 / 200 / 40 / 120** con la de Murra.

**X34 · Familias de formato** (pre-registro; descriptivo, usa el embedding de X33)
- Se unen dos fichas de quipus distintos si tienen alguna ventana con coseno ≥ 0.97 en el embedding **y** en los
  valores (ventanas con ≥ 20 cuerdas con valor). Una familia es un componente conexo del grafo resultante.
- Se reporta cada familia con sus fichas y sitios, y si pertenecen a una familia los candidatos (top 5, QU0100,
  QU0054, QU0244 y el top 5 de X35). Pertenecer a una familia indica una **serie de cuentas** (como en Inkawasi), no un
  registro único.

**X35 · Firma local de la costa** (pre-registro, antes de correr; exploratorio, **no cambia la respuesta de la pregunta 2**)
- *Candidato:* **seis grupos registrados consecutivos**, todos con valor en todas sus cuerdas.
- *Puntaje:* forma = 1 − ½ Σ|p − t|, con p = suma de cada grupo / suma de los seis, y t el perfil local de Rojas o el
  de Murra. El puntaje de la ficha es el máximo sobre los candidatos y sobre las dos lecturas. El orden importa: es la
  secuencia estándar.
- *¿Azar?:* nulo de grupos (se baraja el orden de los grupos, que conservan su contenido), 1000 permutaciones.
- *Especificidad:* puesto del orden real del perfil entre sus 720 reordenamientos.
- *Validación (los mismos 60 huéspedes de X13):* se plantan seis grupos con los valores de las cuerdas 7-21 agrupados
  como en las categorías (4, 2, 1, 4, 1, 3 cuerdas), × k (escala al azar, 0.05 a 2) × (1 + ruido), con ruido 0, 10,
  20 y 30 %, lectura de Rojas y de Murra. Falsas alarmas: huéspedes sin nada plantado con p ≤ 0.05.
- *Válido si* recupera ≥ 80 % con 10 % de ruido en las dos lecturas y tiene ≤ 5 % de falsas alarmas.
- *Corpus:* fichas con p ≤ 0.05 frente a las esperadas (binomial); top 5 con su procedencia; cuántas son de la costa.

### Resultados de X34 y X35 (28-nov ~20:25)

**X34 · Familias de formato:** 7 familias con 17 fichas.

| Familia | Fichas | Sitios |
|---|---|---|
| 1 | QU0148, QU0152, QU0547, QU0575 | Nazca, Pachacamac, sin sitio |
| 2 | QU0006, QU0310, QU0343 | Paracas, Santa, sin sitio |
| 3-7 | QU0492 – QU0502; QU0490 – QU0499; QU0479 – **QU0501** (Inkawasi); QU0048 – QU0346 (Costa Sur – Nazca); QU0269 – QU0442 (Ica – Lima) | |

- Del top 5 oficial, **solo QU0501 pertenece a una familia** (con QU0479, Inkawasi): es parte de una serie de cuentas.
  Los otros cuatro, QU0100, QU0054 y QU0244 son registros sin pariente cercano en el corpus.

**X35 · Firma local de la costa:**
- *Controles:* Rojas 1.00, Murra 1.00.
- *Recuperación de los plantados:* 100 % en todos los escenarios (Rojas y Murra, ruido 0-30 %).
- **Falsas alarmas: 8.3 % (5 de 60) → no válido por la regla pre-registrada (≤ 5 %).**
- *Corpus:* solo 78 fichas tienen seis grupos seguidos completos. **26 de 78 tienen p ≤ 0.05**, frente a 3.9 esperadas
  por azar.
- *Error de ejecución:* la primera corrida se cayó al escribir el CSV (un campo extra); se corrigió esa línea y se
  volvió a correr con las mismas semillas. El método no cambió.

**X35b · Control posterior, no pre-registrado (exploratorio):** ¿el exceso es del perfil local o de cualquier perfil?
Se repitió el corpus con 30 **perfiles falsos** (las mismas seis cifras en otro orden), con 300 permutaciones.

| | Fichas con p ≤ 0.05 (de 78) |
|---|---|
| Perfil local real (orden de Rojas) | **22** |
| 30 perfiles falsos | media 15.5 (mín. 9, máx. 21) |

- **La mayor parte del exceso es genérica:** con cualquier orden de las seis cifras salen unas 15 de 78, porque los
  grupos vecinos de un quipu se parecen entre sí y el nulo de grupos rompe ese parecido. Esa es la causa de las falsas
  alarmas.
- **El orden real de Rojas da más que los 30 órdenes falsos** (puesto 1 de 31, p ≈ 0.03). Es una señal modesta pero
  específica a nivel de corpus: la secuencia de las seis categorías locales aparece más de lo que aparece cualquier
  otra secuencia de las mismas cifras. **Es la primera señal a nivel de corpus que apunta al modelo de Rojas**, y es
  coherente con lo que él dijo: la secuencia local está "en la cabeza de todo habitante" y es lo que se espera en la
  costa.
- *Candidatos específicos* (el orden real queda entre los primeros de sus 720 reordenamientos): **QU0465**
  (Pachacamac; forma 0.94; 1.º de 720), **QU0451** (Ica; 5.º) y **QU0186** (entre Ica y Pisco; 5.º). Los tres son de la
  costa. QU0431 (47.º) y QU0236 (157.º) no son específicos.
- *Límites:* X35 no pasó su regla de validez; X35b se decidió después de ver el resultado; solo entran 78 fichas.
  Es una pista para seguir, no un resultado firme.
- Archivos: `x34_x35_familias_local.py`, `x35b_perfiles_falsos.py`, `x34_x35_resultados/`, `x34_x35_log.txt`.

## Ronda 16 (antes 13; 28-nov ~20:50): ¿quipus chicos y grandes cumplen funciones distintas?

**X36 · Tamaño y formato** (pre-registro, antes de correr; exploratorio, no cambia la respuesta)
- *Pregunta:* el modelo tiene 26 cuerdas. ¿Los quipus chicos son registros de un solo evento, como Huánuco, y los
  grandes son series o tablas?
- *(a) Tablas por tamaño:* para cada ficha evaluable, ¿hay una secuencia de ≥ 3 tamaños de grupo (con al menos un
  grupo de ≥ 2 cuerdas) que aparece dos o más veces sin solaparse? Se reporta la proporción por tramo de tamaño
  (≤ 30, 31-60, 61-100, 101-200, > 200 cuerdas) y la pertenencia a familias de X34.
- *(b) El quipu entero como registro:* fichas con **exactamente seis grupos**, todos con valor en todas sus cuerdas.
  Para cada una se calcula la forma (1 − ½ Σ|p − t|) de las seis sumas de grupo contra el perfil local de Rojas y el
  de Murra (como en X35), y su p **exacto**: la proporción de los 720 órdenes de sus propios grupos con forma ≥ la
  real. Se reporta cuántas tienen p ≤ 0.05 frente a las esperadas, y las mejores. Control: la misma cuenta con 30
  perfiles falsos (las mismas cifras en otro orden).

### Resultado de X36 (28-nov ~21:00)

**(a) Los quipus grandes son casi siempre tablas; los chicos, casi siempre registros sin repetición:**

| Tamaño (cuerdas) | Fichas | Con bloque de grupos repetido ("tabla") | En una familia (X34) | Con la estructura que exige nuestro detector (X23) |
|---|---|---|---|---|
| ≤ 30 | 118 | 22 % | 0 | 14 % |
| 31-60 | 103 | 27 % | 3 | 26 % |
| 61-100 | 76 | 42 % | 3 | 32 % |
| 101-200 | 64 | 63 % | 9 | 48 % |
| > 200 | 37 | **78 %** | 2 | 38 % |

- La proporción de tablas crece con el tamaño, de 22 % a 78 %. Es coherente con Rojas ("cada quipu registraba un
  evento"): los quipus chicos se parecen más a un registro único; los grandes, a series o compilaciones.
- **Sesgo de nuestro detector:** exige la arquitectura completa de Huánuco (dos grupos de ≥ 4 cuerdas y dos cuerdas de
  cierre), y eso **solo es posible en el 14 % de los quipus de ≤ 30 cuerdas**, frente al 48 % de los de 101-200. Sin
  buscarlo, terminamos evaluando sobre todo quipus grandes, que son mayoritariamente tablas. Eso explica que nuestro
  mejor candidato (QU0501, 150 cuerdas) sea parte de una serie (X28, X34).
- En los tramos donde se puede evaluar, ninguno muestra exceso de candidatos (X23 por tramo: 1, 0, 1, 1 y 2 fichas con
  p ≤ 0.05, frente a 0.9, 1.4, 1.2, 1.6 y 0.7 esperadas).

**(b) El quipu entero como registro de seis categorías:** solo **5 fichas** tienen exactamente seis grupos completos.
Ninguna tiene p ≤ 0.05 (la mejor es QU0035, 18 cuerdas en seis grupos de 3, con p = 0.056). Con 5 fichas la prueba
no tiene potencia: **no permite concluir nada**.

**Lectura:** la intuición del equipo es correcta en la parte descriptiva (los chicos son registros únicos más seguido) y
señala un **límite real del método**: la firma de Huánuco completa casi no cabe en un quipu chico. Para evaluarlos
haría falta una firma del registro local (seis categorías, sin los dos 500), que es lo que Rojas espera en la costa
(X35, todavía sin validar).

## Ronda 17 (28-nov ~22:00): firma v4 "de composición"

**X37 · Firma v4** (pre-registro, antes de escribir el código y de correr nada). Junta lo que el consejo de 5 asesores
(`consejo/council-transcript-20261128-2120.md`), la literatura, Rojas y otras propuestas públicas mostraron que pesa más para el
género.

*De dónde sale cada pieza:*
- **Rojas.**
  - Mentoría, en este orden: (1) "la secuencia de seis"; (2) proporciones; (3) color como refuerzo.
  - Charla: "el formato es el género"; en la costa no están los dos 500; "un total dividido en dos"; "las variantes
    del sistema".
  - Discord: sin nudos = 0.
- **Documentos:** censo de Canta 1549, donde un bloque repetido es otro género y el tributo se asigna en pares
  iguales.
- **Literatura:** Ascher y Medrano y Khosla. Las sumas genéricas están en el 71-74 % de los quipus, así que no
  distinguen géneros y no se usan.
- **otras propuestas públicas (citados):**
  - una propuesta pública: sin nudos = 0, filtro de dañadas;
  - una propuesta pública: "una sola vez";
  - propuestas públicas: pares iguales;
  - una propuesta pública: ataques.
  - No se toma de ninguno barajar cuerdas sueltas (infla los p, E5).
- **Nuestros experimentos:**
  - X32 → X36: tamaño;
  - X31 → X35: los grupos vecinos inflan el nulo;
  - X16: modelos falsos;
  - X28 y X30 → X34: tablas y series;
  - lista con ceros: candidatos sobre cuerdas rotas.

*Datos:* lectura oficial "sin nudos = 0" (`no_knots` = 0). Las 96 cuerdas con valor ilegible siguen faltando. Se
usan todas las fichas evaluables, **sin filtro de tamaño**.

*Variante completa (sierra).* El candidato es la estructura N2 de siempre: dos grupos seguidos de ≥ 4 cuerdas, HA
("estatal") y HB ("local"), no paralelos (E5), y dos cuerdas S1 y S2 después. Componentes, cada uno de 0 a 1:
- **C2, secuencia de seis (principal):** la forma de la v3 (seis sumas A-F con los mejores cortes de HA y HB) contra
  el perfil del modelo, la máxima entre la lectura de Rojas y la de Murra.
- **C1, pares:** en HA, parejas de cuerdas seguidas sin solapar (1-2, 3-4, …, con el desfase 0 o 1 que dé más). Para
  cada pareja, 1 − |a − b| / máx(a, b); una pareja de dos ceros vale 0, porque no aporta. C1 es el promedio.
- **C3, cierre en par:** 1 − |S1 − S2| / máx(S1, S2), y 0 si los dos son 0.
- **C4, bipartición:** 1 − |(ΣHA + S1) − (ΣHB + S2)| / máx(…).
- **Puntaje sierra = 0.5 · C2 + (C1 + C3 + C4) / 6**: la jerarquía de la mentoría, con los pesos fijados aquí.

*Variante local (costa).* El candidato son seis grupos registrados seguidos, todos con valor. El puntaje es la forma
de sus seis sumas contra el perfil de las seis categorías locales: 360 / 440 / 240 / 180 / 40 / 120 (Rojas) o
180 / 440 / 240 / 200 / 40 / 120 (Murra), la máxima de las dos. Cubre también el quipu entero cuando tiene seis grupos.

*Requisitos (filtros, no puntaje):*
- **C5, una sola vez:** se excluye el candidato si otro par de grupos seguidos (o seis grupos, en la variante local)
  tiene los mismos tamaños y similitud ≥ 0.8 en cada parte, la medida de E5.
- **Cuerdas rotas:** al armar la lista, se excluye la ficha si más de la mitad de las cuerdas de su mejor candidato
  están rotas (edición Large, como X17 y X24).

*¿Azar?:*
- Estadísticos: [puntaje sierra, puntaje local], con el máximo sobre candidatos válidos de cada variante.
- Dos nulos, 1000 permutaciones cada uno:
  - (A) barajar los grupos enteros;
  - (B) barajar **bloques de dos grupos seguidos**, que conserva en parte el parecido entre vecinos (la causa de las
    falsas alarmas de X35).
- En cada nulo, el p corrige entre las dos variantes (min-p de Westfall-Young, como X23). **p final = el mayor de los
  dos.**

*Validación (antes del corpus; criterios fijos):*
- *Huéspedes:* 60 fichas de ≤ 40 cuerdas y 60 de > 40, elegidas al azar con semilla [20261128, 37].
- *Plantados*, insertados en un límite de grupo al azar, × escala al azar (0.05 a 2) × (1 + ruido), con ruido 0, 10,
  20 y 30 %:
  - el modelo completo con la lectura de Rojas y con la de Murra;
  - el bloque local (las seis categorías como seis grupos de 4, 2, 1, 4, 1 y 3 cuerdas) con las dos lecturas;
  - el modelo completo con reparto alterado (× 0.6 a 1.4 por categoría, como A3), con ruido 0, 10 y 20 %.
- **Válida si se cumplen las cuatro condiciones:**
  1. Los controles del modelo dan puntaje ≥ 0.95, en la variante que corresponde y con las dos lecturas.
  2. Detecta (p ≤ 0.05) **≥ 80 % con 10 % de ruido** en cada combinación de plantado (completo o local), lectura y
     tamaño de huésped (8 casillas).
  3. **Falsas alarmas ≤ 5 % en cada tamaño** (≤ 3 de 60).
  4. Tablas plantadas (el modelo completo dos veces seguido en el huésped) quedan excluidas por C5 en ≥ 90 %.
- *Control de modelos falsos (corpus, 200 permutaciones por nulo):* se repite la cuenta de fichas con p ≤ 0.05 con 30
  perfiles falsos (el mismo reordenamiento al azar de las seis cifras en los dos perfiles). Se informa el puesto del
  perfil real; es evidencia, no requisito.

*Regla de adopción (decide si cambia la respuesta):*
- **Si X37 es válida:** el top 5 oficial son las cinco fichas de menor p con 10 000 permutaciones, entre las que tienen
  p ≤ 0.10 con 1000. Antes se aplican los dos requisitos y se desempata por el puntaje.
- **Si no es válida:** la lista oficial actual (X31 con ceros) se mantiene, pero con el requisito de cuerdas rotas
  (> 50 %) aplicado. Las fichas excluidas se reemplazan por las siguientes de X31 por p.
- **Un solo intento:** si falla, no se ajusta ni se vuelve a correr.

*Se informa siempre:*
- exceso en el corpus (binomial), en total y por tamaño (≤ 30, 31-100, > 100 cuerdas);
- de qué variante sale cada candidato;
- ficha de evidencia: procedencia, tamaño, específico (X16), magnitud (X25), corridas (X26), cuerdas rotas, una sola
  vez, gemelo (X34) y color relativo como refuerzo (X22).

**X37 · Enmienda v4.1** (28-nov ~21:20; declarada **antes** de correr la validación y el corpus, sin haber visto ningún
candidato)
- *Qué falló:* el primer control. La variante completa con la lectura de Murra dio 0.90 (criterio ≥ 0.95); Rojas dio
  0.99 y la variante local 1.00 con las dos lecturas.
- *Causa (diseño, no datos):* en la lectura de Murra, la sección estatal trae dos cuerdas añadidas entre los pares
  (400, 400, 150, 150, **10**, 200, 200, **20**), y C1 exigía parejas estrictamente seguidas. En la mentoría, Rojas dijo
  que esas cuerdas de 10 y 20 son "redundantes", añadidas al sistema básico.
- *Cambio (solo C1):* HA se recorre de izquierda a derecha armando parejas de cuerdas seguidas. Entre dos parejas, o
  antes de la primera o después de la última, se puede **saltar como máximo una cuerda** ("añadida"), con un tope de
  saltos de ⌊len(HA) / 4⌋. Las parejas deben cubrir al menos la mitad de las cuerdas de HA. C1 es el máximo, sobre
  todas las formas válidas de recorrer HA, del promedio de 1 − |a − b| / máx(a, b) de sus parejas (una pareja de dos
  ceros vale 0).
- *Lo que no cambia:* pesos, C2-C5, nulos, criterios de validez, regla de adopción y la regla de un solo intento. Si
  la v4.1 falla cualquier criterio, se aplica la alternativa pre-registrada sin más cambios.

**X37 · Enmienda de factibilidad** (28-nov ~21:45; antes de ver ningún resultado de la validación)
- *Qué pasó:* la primera corrida de la validación llevaba 100 minutos sin terminar. La semilla eligió como huésped
  grande una ficha de **1650 cuerdas**, y el costo de la búsqueda crece más o menos con el cuadrado del tamaño. Esa
  ficha sola habría tardado muchas horas.
- *Cambio:* los 60 huéspedes grandes se sortean, con la misma semilla, entre las fichas de **41 a 500 cuerdas** (antes,
  > 40). El script guarda ahora el avance huésped por huésped.
- *Lo que no cambia:* los chicos, las permutaciones, los criterios y la regla de adopción. El corpus incluye todas las
  fichas, también la de 1650 cuerdas.
- La corrida interrumpida no dejó resultados: el script escribía todo al final.

**X37 · Enmienda del corpus** (29-nov ~00:15; antes de que termine la validación y sin haber visto ningún resultado)
- *Motivo:* con este código, las cuatro fichas más grandes (557, 570, 864 y 1650 cuerdas) tardarían varias horas y no
  llegan a la entrega.
- *Cambio:* el corpus se limita a las fichas de **≤ 500 cuerdas**, que es el rango donde se validó la firma (los
  huéspedes grandes llegan hasta 406 cuerdas). Quedan fuera **QU0067** (557), **QU0235** (570), **QU0453** (864) y
  **QU0079** (1650): 4 de 398.
- *Ejecución:* el corpus se lanza en paralelo con la validación, con 4 procesos. La regla de adopción no cambia: su top
  5 solo es oficial si la validación cumple los cuatro criterios.

### Resultado de la validación de X37 (29-nov ~00:45)

| Criterio | Resultado | Cumple |
|---|---|---|
| Controles ≥ 0.95 | sierra: Rojas 0.99, Murra 0.97; local: 1.00 y 1.00 | ✓ |
| Detección ≥ 80 % con 10 % de ruido, en las 8 casillas | **local:** Rojas 82 % (chicos) y 100 % (grandes), Murra 93 % y 95 %. **completa:** Rojas **47 %** y 75 %, Murra **38 %** y 82 % | **✗** |
| Falsas alarmas ≤ 5 % por tamaño | 0 % en chicos, 1.7 % en grandes | ✓ |
| Tablas excluidas ≥ 90 % | 97 % (detectadas 3.3 %) | ✓ |

- Reparto alterado: 43-55 % en chicos y 47-73 % en grandes.
- **Veredicto pre-registrado: X37 no es válida.** Se aplica la alternativa: la lista oficial es la de X31 (con ceros)
  con el requisito de cuerdas rotas. Salen QU0049 (6 de 10 rotas) y QU0491 (13 de 13); entran QU0432 y QU0198,
  siguientes por p.
  - **Lista oficial: QU0118, QU0155, QU0485, QU0432, QU0198.**
  - Un solo intento: no se ajusta ni se vuelve a correr.
- **Por qué falla la variante completa en quipus chicos:** al plantar el modelo (26 cuerdas en 5 grupos) en un quipu
  chico, sus grupos son casi todo el quipu. Barajar los grupos vuelve a armar el patrón con frecuencia, y la prueba
  pierde resolución. Es un límite de cualquier nulo basado en el orden de los grupos.
- **Lo que sí sostiene la validación:**
  - la variante local (las seis categorías locales) detecta el 82-100 % con 0-1.7 % de falsas alarmas;
  - la regla "una sola vez" excluye el 97 % de las tablas.
  Su corpus se informa como evidencia descriptiva, no como respuesta.
- Archivos: `x37_resultados/validacion.json`, `validacion.csv`, `validacion_avance.txt`, `x37_validar.log`.

### Corpus de X37 (29-nov ~01:00; descriptivo, la firma no es válida)
- **9 de 355** fichas con p ≤ 0.05, frente a 17.8 esperadas: **menos que el azar**. Es esperable, porque el p final
  es el peor de dos nulos, una prueba conservadora. Por tamaño: 2 de 93 (≤ 30 cuerdas), 4 de 168 (31-100) y 3 de 94
  (> 100).
- **Top por p:**

  | Ficha | Procedencia | Cuerdas | p | Puntaje local |
  |---|---|---|---|---|
  | QU0420 | Pachacamac | 216 | 0.010 | 0.91 |
  | QU0546 | Pachacamac | 63 | 0.013 | 0.91 |
  | QU0553 | sin sitio | 30 | 0.015 | 0.79 |
  | QU0465 | Pachacamac | 72 | 0.028 | 0.94 |
  | QU0233 | Leymebamba | 472 | 0.029 | (sierra 0.96) |
  | QU0575 | sin sitio | 85 | 0.030 | |
  | QU0435 | Pachacamac | 195 | 0.033 | 0.92 |
  | QU0186 | entre Ica y Pisco | 13 | 0.035 | 0.90 |
  | QU0452 | Pachacamac | 36 | 0.050 | |

- **Observación descriptiva:** 5 de los 9 son de **Pachacamac**, casi todos por la **variante local** (las seis
  categorías que Rojas espera en la costa, con puntajes de 0.91 a 0.94). QU0233 (Leymebamba, donde Rojas espera
  planes) es el mejor de la variante completa (0.96).
- No cambia la respuesta: es una pista para la variante local, que sí pasó su parte de la validación.
- Archivos: `x37_resultados/corpus.json`, `corpus.csv`, `x37_corpus.log`, `evidencia_respaldo.json`.
