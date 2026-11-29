# Resultados de la solución integrada (firma v3)

> **Respuesta final del equipo: [`RESPUESTA.md`](RESPUESTA.md)** (detector integrado, 28-nov 13:42). Este documento queda como
> registro de una etapa anterior.

> Estado al 2026-11-28 ~13:05. Definición en [`firma_v3.md`](firma_v3.md) (pre-registro en el commit 8dbc050).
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

## 5. Ronda 4: ideas tomadas de otras propuestas públicas [EXPLORATORIO, pre-registrado en 11ee000]

| Ficha | Forma | p | Modelo real entre 180 (X16) | Cuerdas rotas (X17) | Aparece en 8 configuraciones (X18) | Consenso (X15) | Nota del catálogo |
|---|---|---|---|---|---|---|---|
| **QU0100** | 0.950 | 0.037 | **3.º** (específico) | 1 de 19 | 2 | 3 de 5 | Los nudos admiten otra lectura (dígitos sueltos) |
| **QU0054** | 0.949 | 0.038 | **1.º** (específico) | 0 de 14 | **8** | 3 de 5 | Cordón principal remendado antes de la cuerda 51 (los bloques empiezan en la 64) |
| **QU0501** | 0.926 | 0.017 | **1.º** (específico) | **6 de 23** | 2 | 3 de 5 | Excavación de Inkawasi; sumas como cota inferior |
| QU0271 | 0.883 | 0.018 | 77.º | 0 de 14 | 4 | < 3 | — |
| QU0411 | 0.803 | 0.034 | 103.º | 0 de 12 | 2 | 2 | — |
| 6.º QU0155 | 0.800 | 0.019 | 101.º | 1 de 10 | 1 | < 3 | — |
| QU0244 | 0.878 | 0.148 | 143.º | 2 de 14 | 0 | 3 de 5 | Valores revisados en 2004; dos subsidiarias podrían ser otro quipu |

Líneas base del corpus: el modelo real queda en el 5 % superior en el 22 % de las fichas con candidato; el 16 % de las
cuerdas de nivel 1 están rotas o cortadas. Los nudos de dirección "U" de QU0100 y QU0054 son un rasgo de las fichas
de Ascher (AS), que no registran dirección, y no afectan los valores.

- **X16 · Modelos falsos** (idea de una propuesta pública): se cambió el orden de las seis sumas de Huánuco en sus 179
  permutaciones. **QU0100, QU0054 y QU0501 calzan con el Huánuco real mejor que con casi todos los modelos falsos**:
  su parecido es específico, no una regularidad general de los quipus. QU0271, QU0411 y QU0244 calzan igual o mejor
  con modelos falsos. Como grupo, el top 5 no difiere de la línea base (Mann-Whitney p = 0.13), por esos dos.
- **X17 · Auditoría en Large** (idea de una propuesta pública): QU0501 tiene 6 de 23 cuerdas rotas, así que sus sumas son
  cotas inferiores. Para QU0100, el catálogo advierte que sus nudos admiten otra lectura.
- **X18 · Sensibilidad y 5.º contra 6.º** (idea de la búsqueda asistida por IA): solo **QU0054** aparece en las 8
  configuraciones de pesos y umbrales. QU0411 (5.º) y QU0155 (6.º) están prácticamente empatados: forma 0.803 frente a
  0.800, ninguno específico. El 5.º puesto es frágil y se presenta así.
- **Validación cruzada externa:** una propuesta pública ETNO-26, con un método distinto (ventanas de 26 cuerdas), pone a
  **QU0501** en su 2.º lugar.
- **Fichas visuales:** `resultados_v3/fichas/<quipu>.png` muestran cada candidato debajo de Huánuco
  (`scripts/fichas_v3.py`).

**Núcleo robusto.** Tres quipus pasan las cuatro pruebas: p ≤ 0.05, parecido específico, consenso de 3 métodos y
control físico informado. Son **QU0100, QU0054 y QU0501**. Es una lista depurada, declarada además del top 5, no en
su lugar.

## 6. Ronda 5: mejoras probadas [EXPLORATORIO, pre-registrado en 45c767c]

Regla fijada antes: una variante reemplaza a la v3-forma solo si no pierde más de 5 puntos de recuperación en
ninguna condición de la inyección y sus falsos positivos no pasan del 5 %.

| Variante | Recuperación Rojas σ 0 / 0.1 / 0.2 / 0.3 | Recuperación Murra σ 0 / 0.1 / 0.2 / 0.3 | Falsos positivos | Exceso en el corpus | ¿Reemplaza? |
|---|---|---|---|---|---|
| v3-forma (actual) | 100 / 98 / 100 / 95 % | 93 / 97 / 92 / 88 % | 1.7 % | 6 frente a 5.6 | — |
| X19 · p de parecido específico | 100 / 100 / 67 / 50 % | 23 / 27 / 25 / 23 % | 3.3 % | 8 frente a 5.6 (p = 0.20) | **No** |

- **X19 se descarta por la regla.** Exigir que el quipu calce mejor con Huánuco que con todos sus reordenamientos
  es tan estricto que pierde la lectura de Murra, cuyo perfil se parece más a otro orden de las mismas sumas.
  Como dato: **QU0054 es el único del top 5 que pasa también esta prueba** (p_esp = 0.044).
- **X20 · Datos limpios** (114 cuerdas superiores fuera; 2399 cuerdas rotas o cortadas pasan a "sin valor"):
  el top 5 cambia mucho. Queda QU0572, QU0271, QU0431, QU0310 y QU0411; se mantienen 2 del original. QU0054 queda
  al borde (p = 0.051), QU0100 sube a p = 0.093 y QU0501 sale (35 cuerdas rotas en la ficha). Tampoco hay exceso
  (6 frente a 4.9). **Lectura:** el ranking depende de cómo se traten las cuerdas rotas. Es una advertencia para
  el jurado, no una lista nueva.
- **Búsqueda sin los grupos del catalogador: no se hizo.** Multiplica el espacio de búsqueda por ~100 y, con él, los
  falsos positivos. No se puede validar con plantados en el tiempo que queda.

**Candidato más robusto: QU0054.** Pasa la v3-forma, es el que mejor calza con el modelo real entre 180 (X16), pasa
la prueba específica (X19), aparece en las 8 configuraciones (X18), no tiene cuerdas rotas en sus bloques (X17) y
queda al borde con datos limpios (X20). Su límite: sus sumas son pequeñas (22 / 18 / 18 / 14 / 10 / 10).

## 7. Conclusión

- **Pregunta 2:** la solución integrada propone QU0100, QU0054, QU0501, QU0271 y QU0411. Es el detector con
  mejor potencia probada a igual tasa de falsos positivos. Su núcleo robusto son **QU0100, QU0054 y QU0501**: su
  parecido es específico de Huánuco y tienen apoyo de otros métodos (QU0501 también de otra propuesta pública). QU0271 y
  QU0411 se presentan como candidatos débiles.
- **Pregunta 3:** ningún método, incluido el integrado, encuentra más quipus tipo Huánuco que los que da el azar.
  Como la potencia es alta (≥ 88 % con hasta 30 % de ruido), el resultado negativo es informativo: si el
  género existiera en el corpus con su agrupación registrada, lo habríamos visto. Los cinco son candidatos para
  revisión arqueológica, no hallazgos.
