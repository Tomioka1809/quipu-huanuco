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
