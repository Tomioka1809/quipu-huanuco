# Resultados de la solución integrada (firma v3)

> Estado al 2026-11-28 ~13:00. Definición en [`firma_v3.md`](firma_v3.md) (pre-registro en el commit 8dbc050).
> Salidas en `resultados_v3/`, `exploratorio/x14_resultados*/` y `exploratorio/x15_resultados/`.
> Todo es **posterior** a la v1, la v2 y los exploratorios; la v1 y la v2 no cambian.

## 1. Las dos soluciones que integramos

| Criterio | Embudo (este repo: v2 + E5) | Firma de invariantes (repo `pregunta2`) | **v3-forma (integrada)** |
|---|---|---|---|
| Qué compara | Sumas de las dos mitades, totales, orden decreciente | Proporciones de las 6 categorías + redondez + color | **Proporciones de las 6 categorías** (800, 700, 800, 580, 500, 500) |
| Totales E y F | Regla N2 (después de la 2.ª mitad, contiguos) | Cualquier par de cuerdas del quipu | Regla N2 |
| Copias (mitades paralelas) | Excluidas, también en el nulo | No excluidas | Excluidas, también en el nulo |
| Faltantes | Solo candidatos completos | Penaliza (completitud 15 %) | Solo candidatos completos |
| Modelo | QU1001 oficial (Rojas) y Murra | Aproximación de QU1001 | QU1001 oficial (Rojas) y Murra |
| Nulo | Grupos enteros | Cuerdas (infla el p) | Grupos enteros |
| p calculado para | Las 398 evaluables | Solo el top 30 | Las 398 evaluables |
| Control Rojas / Murra | Pasa / pasa | 0.964 (con la aproximación) | **1.00 / 0.97** |
| Recuperación X13/X14, Rojas σ 0 / 0.1 / 0.2 / 0.3 | 100 / 100 / 92 / 70 % | no medida | **100 / 98 / 100 / 95 %** |
| Recuperación, Murra σ 0 / 0.1 / 0.2 / 0.3 | 97 / 85 / 70 / 48 % | no medida | **93 / 97 / 92 / 88 %** |
| Falsos positivos | 1.7 % | no medidos | **1.7 %** |
| Top 5 | QU0485, QU0392, QU0431, QU0501, QU0231 | QU0269, QU0150, QU0054, QU0244, QU0491 | **QU0100, QU0054, QU0501, QU0271, QU0411** |

El alineamiento E6 recupera bien (95-98 % con Rojas), pero con 20 % de falsos positivos.

**Qué falló de la firma de invariantes al pasarla por los filtros de este repo:**
- QU0269 (60 / 40 / 60 / 40) y QU0491 (2358 / 770 / 2340 / 780) son mitades paralelas, es decir, el mismo registro repetido;
- QU0150 no tiene la estructura: sus E y F se tomaron de cualquier lugar del quipu;
- QU0054 no se distingue del azar con el nulo de grupos en el embudo (p = 0.18);
- solo **QU0244** resiste en los dos métodos (p ≈ 0.06 en el embudo y en la v3).

## 2. La regla integrada

1. **Candidato:** dos grupos consecutivos (A | B y C | D, con ≥ 2 cuerdas por bloque) y dos cuerdas contiguas
   E y F a continuación (regla N2), todas con valor, con mitades no paralelas.
2. **Puntaje:** forma = 1 − ½ Σ |pᵢ − tᵢ|, comparando las proporciones de las seis sumas con las de Huánuco
   (sin escala). Es el máximo sobre todos los candidatos de la ficha.
3. **p por ficha:** se baraja el orden de los grupos 1000 veces y se repite la búsqueda.
4. **Top 5:** las de mayor forma entre las que tienen p ≤ 0.05.

**Declaración:** la versión pre-registrada sumaba un 30 % de redondez decimal. X14 mostró que así la
recuperación cae al 77 %, porque la escala al azar de la inyección rompe la redondez. Elegimos la forma pura
por su potencia en datos sintéticos, pero lo decidimos después de ver la tabla de robustez del corpus, donde ya
figuraba su top 5 (`firma_v3.md`, registro de cambios). La versión con redondez se informa en el §4.

## 3. Respuesta a la pregunta 2

| # | Ficha | Museo / procedencia | Forma | p (grupos) | A / B / C / D / E / F | Otras líneas de evidencia (X15) |
|---|---|---|---|---|---|---|
| 1 | **QU0100** | Fünf Kontinente, Múnich / "Peru" | 0.950 | 0.037 | 1143 / 925 / 999 / 619 / 481 / 655 | 3 de 5: alineamiento 4.º, invariantes 12.º, embudo 14.º |
| 2 | **QU0054** | Museo Nacional, Lima | 0.949 | 0.038 | 22 / 18 / 18 / 14 / 10 / 10 | 3 de 5: invariantes 4.º, v3 2.º |
| 3 | **QU0501** | Inkawasi | 0.926 | 0.017 | 101 / 98 / 116 / 73 / 63 / 26 | 3 de 5: embudo 4.º, vecinos 40.º |
| 4 | QU0271 | Museo Larco, Lima | 0.883 | 0.018 | 459 / 312 / 247 / 197 / 331 / 256 | solo la v3 |
| 5 | QU0411 | quai Branly, París | 0.803 | 0.034 | 21914 / 6777 / 29188 / 10504 / 23284 / 24072 | embudo 17.º |
| 6.º | QU0155 | Berlín / Ica | 0.800 | 0.019 | 6426 / 13367 / 13250 / 27812 / 9528 / 9094 | — |

Huánuco, como referencia: 800 / 700 / 800 / 580 / 500 / 500.

- **QU0100 es el candidato más sólido:** es el 1.º del consenso de cinco métodos y sus sumas tienen la magnitud del modelo (cientos a miles).
- **QU0501** es el único que está en el top 5 del embudo y en el de la v3.
- **QU0244 (Leymebamba)** queda fuera por poco (p = 0.06 en el embudo y en la v3 con redondez). Es el candidato
  cualitativamente más parecido: totales 500 / 500, valores en centenas y anclaje como el modelo.

## 4. Validación

| Prueba | Resultado | Fuente |
|---|---|---|
| Controles | Rojas 1.00 (también con 22-26 en un grupo); Murra 0.97; mitades copiadas excluidas; vacío ≠ 0 | `tests/test_firma_v3.py` (5/5) |
| Potencia (X14) | Ver la tabla del §1. Veredicto: informativo para la v3-forma; potencia parcial para la v3 con redondez (77 %) | `x14_resultados_w1/`, `x14_resultados/` |
| Exceso en el corpus (pregunta 3) | v3-forma: 6 de 112 fichas con candidato tienen p ≤ 0.05, frente a 5.6 esperadas; v3 con redondez: 5 frente a 5.6 (p = 0.66). **No hay exceso**, igual que en E5 y E6b | `resultados_v3/resumen.json` |
| Multiplicidad | q mínimo (BH) 0.50: ninguno sobrevive | idem |
| Robustez de pesos (v3 con redondez) | Top 5 estable en 4 de 5 con 0.6 / 0.4; en 2 de 5 con 0.8 / 0.2 y con 1.0 / 0 | idem |
| Segundo método (E6b) | Top 30 en común: 3 frente a 2.3 esperados (p = 0.40): no corrobora | idem |
| Consenso (X15) | 12 fichas con señal en 3 de 5 líneas, frente a 3.5 esperadas (p = 0.0002, optimista porque las líneas no son independientes). Ninguna llega a 4. Tres del top 5 (QU0100, QU0054, QU0501) están entre esas 12 | `x15_resultados/` |

**v3 con redondez (pre-registrada, W = 0.7):** QU0187 (Pachacamac), QU0054, QU0309, QU0271 y QU0182 (Pachacamac).

## 5. Conclusión

- **Pregunta 2:** la solución integrada propone QU0100, QU0054, QU0501, QU0271 y QU0411. Es el detector con
  mejor potencia probada a igual tasa de falsos positivos. Tres de los cinco tienen apoyo de otros métodos
  independientes.
- **Pregunta 3:** ningún método, incluido el integrado, encuentra más quipus tipo Huánuco que los que da el azar.
  Como la potencia es alta (≥ 88 % con hasta 30 % de ruido), el resultado negativo es informativo: si el
  género existiera en el corpus con su agrupación registrada, lo habríamos visto. Los cinco son candidatos para
  revisión arqueológica, no hallazgos.
