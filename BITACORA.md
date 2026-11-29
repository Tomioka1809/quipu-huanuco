# Bitácora

Cronológica y append-only: no se borra nada. Si algo resulta mal, se corrige con una entrada nueva.

## 2026-11-27 ~22:00 · Firma v0 → consejo de 5 agentes

**Qué pasó:** se escribió un borrador de firma (v0) con puntaje ponderado 50/30/20.
**Por qué se cambió:** el consejo detectó que la firma castigaba a su propia fuente: con los valores de la traducción de Murra, d = 0.153 (verificado).
**Qué decidí:** filtros + puntaje simple, validación con dos lecturas (Rojas y Murra). Detalle en `consejo/`.
**Qué cambió en el plan:** la v1 reemplaza a la v0.

## 2026-11-27 ~23:15 · Ficha física de Rojas: los bloques no son grupos registrados

**Qué pasó:** la ficha física de QU10001 agrupa 1-6 y 7-21 (2 grupos, no 4).
**Por qué importa:** con 4 grupos registrados obligatorios, el propio modelo fallaba.
**Qué decidí:** 2 grupos registrados + 1 corte interno por grupo; color como puntaje aparte; anclaje como evidencia.

## 2026-11-27 ~23:45 · Controles de la v1

**Qué pasó:** Rojas p = 0.002, Murra p = 0.018 (criterio 0.01), color de Rojas p = 0.39.
**Por qué:** con 26 cuerdas el poder por ficha es bajo; con BH sobre ~320 fichas nadie pasaría, ni siquiera el modelo.
**Qué decidí (opción A, aprobada):** test a nivel corpus (Poisson-binomial), top 5 por p, BH informativo, criterio de los controles a 0.05 (umbral bajado tras verlo, registrado).

## 2026-11-27 ~23:55 · Firma v1 congelada y corrida: 0 de 398

**Qué pasó:** tag `firma-v1` (commit ef4947a). Corrida sobre 398 fichas evaluables: **0 pasan**; esperado por azar 0.34; p_corpus = 1.
**Por qué (diagnóstico, sin cambiar la regla):**
- 368 de 398 no tienen la estructura F1+F2;
- solo 85 tienen siquiera dos grupos sueltos de una cuerda contiguos;
- 30 tienen estructura, con 72 candidatos: 64 incompletos y 8 completos que fallan F3, F4 o F5.

El F2 (totales = grupos de una sola cuerda) salió del CSV ilustrativo, no de la ficha física.
**Qué decidí:** la v1 queda como resultado principal. Lo que siga es posterior a ver el resultado y va rotulado.
Candidatos con reserva (1 cuerda sin nudos): QU0118#1, QU0267#1.

## 2026-11-28 ~00:05 · Inicio de 6 h de trabajo autónomo

El usuario autoriza 6 h con estas condiciones: no borrar nada, documentar todo y entregar resultados al final.
Plan:
1. grilla v2 con nulo que repite la búsqueda (pre-registrada en `firma_v2.md`);
2. evidencia del top;
3. análisis exploratorios rotulados;
4. demo visual;
5. verificación de fuentes e informe.

## 2026-11-28 ~00:10 · Firma v2 pre-registrada, congelada y corrida

**Qué pasó:** grilla cerrada de 9 variantes (N1 estricta, N2 totales flexibles, N3 sin totales × t 0.10/0.20/0.30),
con test min-p de Westfall-Young. Controles: Rojas p = 0.003; Rojas con 22-26 en un grupo p = 0.008 (falla N1, pasa N2);
Murra p = 0.046; corpus sintético nulo p = 0.55 y con señal p = 0.0005. Tag `firma-v2` (commit a8c457b).
Antes del tag se corrigieron dos cosas, sin usar el corpus: N2 (S2 = cuerda siguiente) y el criterio de Murra en N3 (d = 0.203).
**Resultado:** N1 = 0. N2@0.10: 31 fichas frente a 11.9 esperadas; p_global corregido < 1e-4. 89 fichas pasan alguna variante.
**Qué decidí:** no creerlo sin revisar los candidatos uno por uno.

## 2026-11-28 ~00:20 · Revisión a mano: los mejores candidatos son grupos paralelos

**Qué pasó:** los primeros del top son pares de grupos consecutivos con perfiles casi iguales
(QU0219: 1, 9, 1, 9, 1, 9 dos veces; QU0451: 153, 14… en ambos).
**Por qué importa:** el nulo de cuerdas destruye el paralelismo entre grupos. El exceso podría ser una propiedad
genérica de los quipus (registros repetidos o pareados, documentados por Urton y Chu en Inkawasi) y no algo
específico de Huánuco, cuyas mitades tienen composición distinta.
**Qué decidí:** dos exploratorios rotulados.
- E1: nulo de grupos enteros. Es más estricto, solo puede quitar afirmaciones.
- E2: clasificar las mitades en paralelas, intermedias o distintas.

## 2026-11-28 ~00:30 · E2, reestudio y E3

**E2:** de 89 candidatos, 52 son paralelos, 26 intermedios y 11 distintos (referencia: Rojas 2.5 / 0.52 → distinto).
**Reestudio (v1 §6):** QU0118#1 y QU0267#1 no pasarían con ningún valor de 0 a 5000 en su cuerda sin nudos.
La v1 no tiene candidatos a reestudio.
**E3 (segunda opinión por similitud de rasgos globales):** solapamiento de 5 con la v2 en el top 30, frente a 6.9
esperados; p = 0.86. No corrobora la firma. QU1001 es atípico en valores redondos (z = 3.5), lo que domina la distancia.
**Nota:** el primer commit de `exploratorio/e1_resultados/` contenía la corrida de prueba con 200 permutaciones;
la de 1000 se commitea aparte.

## 2026-11-28 ~01:20 · E1 con 1000 permutaciones, E4 y E5

**E1 (nulo de grupos), conteo a nivel corpus:** el exceso de la v2 sobrevive, reducido
(N3@0.10: 50 frente a 32.3; N2@0.10: 31 frente a 23.6; p global 0.001).
**E5 (mitades no paralelas, con la restricción dentro del nulo):**
- nulo de cuerdas: N2@0.20, 32 frente a 21.2; p global 0.006;
- **nulo de grupos: p global 0.19.** Ninguna variante es significativa; la mejor es N3@0.10, 22 frente a 16.4, p = 0.054.

Por ficha, 6 de 50 tienen p ≤ 0.05, y con BH sobre 398 ninguna tiene q ≤ 0.10.
**Conclusión:** cuando se conserva el contenido de los grupos y se exigen mitades no paralelas, **no hay exceso
demostrable** de arreglos tipo Huánuco. El exceso de la v2 se explica por grupos paralelos (registro repetido)
y por la composición de los grupos.

## 2026-11-28 ~01:25 · BUG en E1 por ficha (redondeo); E4 invalidada

**Qué pasó:** QU0244 daba p = 0.001 en E1 y p = 0.059 en E5. E5 es más restrictivo y debería dar un p igual o menor.
**Causa raíz:** `e1_nulo_grupos.py` leía el puntaje observado desde `resultados_v2/fichas.csv`, redondeado a
4 decimales. Si una permutación de grupos reproduce el mismo candidato, su puntaje exacto (0.886078) queda por
debajo del redondeado (0.8861) y no se cuenta como ≥. Los p por ficha salen artificialmente bajos.
**Cómo se identificó:** comparando dos análisis que deberían ser coherentes (desigualdad esperada violada).
**Alcance:**
- afecta los p por ficha de E1 (`exploratorio/e1_resultados/fichas.csv`) y la lista E4 (`exploratorio/e4_resultados/`);
- NO afecta el conteo a nivel corpus de E1 (solo usa puntaje > 0);
- NO afecta la v2, E5 ni la demo de la v2 (calculan el puntaje exacto en memoria).

**Qué decidí:** no borrar los archivos con el bug. Se corrige el código, la nueva corrida va a
`exploratorio/e1_resultados_corregido/`, y E4 se reemplaza por **E4b**, basada en E5 con nulo de grupos,
que es el test correcto de la misma idea.

## 2026-11-28 ~01:55 · E1 corregido y cierre de las 6 h

**E1 corregido** (`exploratorio/e1_resultados_corregido/`):
- el conteo a nivel corpus es idéntico al de la corrida con el bug (confirma que solo afectaba a los p por ficha);
- por ficha, 9 de 89 tienen p ≤ 0.05 (antes casi todas empataban en 0.001);
- QU0244: 0.066 (antes 0.001), coherente con E5 (0.059).

**Estado final:**
- v1: 0/398. [CONGELADO]
- v2: 89 fichas, exceso significativo frente al nulo de cuerdas. [CONGELADO]
- El exceso es paralelismo y composición de grupos: E5 con nulo de grupos, p global 0.19. [EXPLORATORIO]
- Lista E4b para la pregunta 2: QU0485, QU0392, QU0431, QU0501, QU0231 (6.º QU0089); ninguno sobrevive a BH.
- Destacados cualitativos de Leymebamba: QU0231 y QU0244.

**Pendiente para el equipo:**
- revisar la narrativa (`RESULTADOS.md`, `PRESENTACION.md`);
- preguntar a Rojas por la agrupación 22-26 y por 620 contra 800;
- hacer público el repo antes de la entrega;
- grabar el video si van remotos.

## 2026-11-28 ~02:40 · Regla única para la pregunta 2: el embudo

**Qué pasó:** el usuario notó que la respuesta a la pregunta 2 tenía dos listas y ninguna regla de elección explícita.
**Qué decidí:** la respuesta es la lista del embudo:
398 → 89 con la forma (v2, CONGELADO) → 50 con mitades no paralelas → orden por p con nulo de grupos (E5) → 5.
La lista congelada de la v2 queda como transparencia. El paso 2 se declara como posterior al resultado.
**Corrección:** QU0231 entra al top 5 directamente por p (49/1001, empatada con QU0501); QU0089 es 50/1001.
No hacía falta desempate cualitativo, como se había dicho antes.
**Qué cambió:** `RESULTADOS.md` (nueva §0 y punto 5) y lámina 7 de `PRESENTACION.md`.

## 2026-11-28 ~03:00 · Búsqueda de antecedentes

**Qué pasó:** búsqueda web de competiciones, artículos y métodos parecidos. Resumen en `INVESTIGACION.md`.
**Hallazgos clave:**
- no hay otra competición de quipus;
- el precedente directo es Medrano y Urton 2018 (documento ↔ quipu);
- un reanálisis de 2026 (arXiv 2610.38580) muestra que el tamaño y el catalogador generan estructura aparente que desaparece frente a un nulo.
**Qué decidí:** proponer X1 (sesgo de catalogador) y X2 (totales = cuerdas suma) como los experimentos más útiles antes de la entrega. No se ejecutaron todavía.

## 2026-11-28 ~03:30 · Descarga y lectura de antecedentes

**Qué pasó:** se descargaron a `lecturas/antecedentes/` (fuera de git) 6 artículos y el repo `undeciphered`
(3 estudios críticos sobre quipus). Resúmenes y patrones en `ANTECEDENTES.md`.
**Hallazgos clave:**
- Medrano y Urton usan un nulo uniforme sobre conteos (p = 0.045); con un nulo binomial da 0.24 [calculado]. El nulo decide el resultado.
- El estudio 01 de `undeciphered` muestra que los clusters de Contreras son regímenes de transcripción. Riesgo análogo para nosotros: P5 (completitud) y P7 (dependencia de un sitio).
- Urton y Chu: la fórmula de Inkawasi (número fijo) podría explicar los totales 10/10 y 20/20 de QU0485 y QU0501 (P15, X8).
**Qué decidí:** priorizar X8, X2, X1′ y X9. No se ejecutó ninguno todavía.

## 2026-11-28 ~05:30 · Ronda 2: X8, X2, X1′, X9, X10, X11, X6 y E3b

**Qué pasó:** se corrieron los 8 experimentos pre-registrados (criterios en `exploratorio/README.md`, commits
d880936 y fb3a54b). Resultados en `RESULTADOS.md` §7.
**Hallazgos clave:**
- X8 refuta que los candidatos de Incahuasi sean la fórmula de almacén; la operacionalización reproduce a Urton y Chu (29 % frente a 1 %).
- X9: el exceso de la v2 no depende de ningún sitio; el control reproduce exactamente los p publicados.
- E3b: existe un vecindario real alrededor de QU1001, pero no coincide con la firma, salvo QU0231.
- X11 refuta la predicción de seriación.

**Desviaciones respecto del pre-registro:**
- X2 se aplicó a 33 candidatos, no a 50: 17 son N3 y no tienen totales.
- E3b excluye a QU0485 y QU0431 por el filtro de completitud (< 80 %) que se fijó antes de correr.

**Qué decidí:** la lista del embudo no cambia. QU0231 se destaca como el candidato con tres señales
independientes.

## 2026-11-28 ~09:40 · Corrección: E3b tiene 159 fichas, no 293

**Qué pasó:** en `RESULTADOS.md`, `exploratorio/README.md` y el diagrama escribí "QU0231 en el puesto 9 de 293".
La población de E3b, después del filtro de completitud (≥ 80 %) y de exigir rasgos definidos, es de
**159 fichas** (`e3b_resultados/resumen.json`, campo `fichas`). Lo detecté al ver la demo, que lee el número
desde el JSON.
**Qué decidí:** corregir el texto. Los cálculos no cambian (el esperado 8.11 = 30 × 43 / 159 ya usaba 159).
**Además:** la demo incluye ahora el embudo, QU0231, la ronda 2, el diagrama de flujo (`diagramas/flujo.html`,
generado con archify) y la conclusión.

## 2026-11-28 ~10:00 · X12: por qué se eligieron los 5 (Shapley)

**Qué pasó:** el usuario pidió SHAP. Como la selección es una regla y no un modelo entrenado, se calcularon
valores de Shapley exactos sobre la regla real (4 criterios, 16 coaliciones; nulo de grupos, 2000 permutaciones).
Pre-registro en el commit dba3855.
**Resultado:** el balance de sumas entre mitades es el criterio principal en 4 de 5 candidatos; en QU0392 lo es
el orden decreciente. "Mitades distintas" casi no aporta evidencia. Control: el p con los 4 criterios reproduce
de cerca el p del embudo.
**Qué decidí:** agregarlo a la demo (sección 7b) y a RESULTADOS §7. La lista no cambia.

## 2026-11-28 ~10:45 · E6 y E6b: alineamiento de secuencias (bioinformática)

**Qué pasó:** el equipo propuso Needleman-Wunsch con valor, posición y color (variables recomendadas por Rojas).
Se implementó Smith-Waterman (local, porque QU1001 sería un tramo de quipus más largos), con valor en rango
percentil (sin escala), frontera de grupo como símbolo y p por ficha como en BLAST. Pre-registro en 091b6b5.
**Resultado:**
- El control pasa (QU1001, p = 0.001).
- **Corrobora** según el criterio pre-registrado: 8 de la lista del embudo en el top 30, frente a 3.8 esperados (p = 0.023).
- QU0231 queda 14.º de 398.
- El exceso global con el nulo de cuerdas (75 frente a 19.9) desaparece con el nulo de grupos (E6b, declarado después de ver E6): 15 frente a 19.9, p = 0.90. La coincidencia con el embudo se mantiene.

**Qué decidí:**
- QU0231 pasa a tener cuatro señales.
- El alineamiento se presenta como segundo método independiente que coincide con el embudo.
- La conclusión global (no hay exceso más allá de la composición de los grupos) se refuerza.
- No se usó k-means: E3 y E3b ya cubren "vecinos" y la literatura advierte contra el clustering en este corpus.

## 2026-11-28 ~11:20 · X13: inyección y recuperación

**Qué pasó:** se plantaron bloques sintéticos con la estructura del modelo (Rojas y Murra; escala al azar; ruido
de 0-30 %) en 60 fichas reales. Pre-registro en 7743c42.
**Resultado:**
- El embudo recupera el 100 % con σ ≤ 0.10 (Rojas), el 92 % con 0.20 y el 70 % con 0.30.
- Con Murra recupera 97 / 85 / 70 / 48 %.
- Falsos positivos: 1.7 %.
- Veredicto pre-registrado: **informativo**.
- E6 recupera bien, pero tiene 20 % de falsos positivos con el nulo de cuerdas.

**Lectura:** el "no encontramos" es un "no hay" con potencia demostrada para desviaciones ≤ 20 %. Los 6
candidatos con p ≤ 0.05 coinciden con el número de falsos positivos esperado (1.7 % × 398 ≈ 6.8). Esto respalda
que son candidatos y no hallazgos.
**Límite:** la inyección conserva la agrupación del modelo.

## 2026-11-28 ~14:30 · Rama prueba-ab: A1-A5, B1, B2

**Qué pasó:** se creó la rama `prueba-ab` y se corrieron los bloques pre-registrados (87be9af). Resumen en
`RESULTADOS_AB.md`.
**Hallazgos clave:**
- Con 10 000 permutaciones, QU0244 entra al top 5 y QU0231 sale (A1).
- Núcleo estable: QU0485, QU0392, QU0244, QU0431 (A2).
- La prueba de potencia justa favorece al embudo sobre la v3 (A3).
- El top 5 es sensible al umbral de paralelismo (A4).
- **Límite principal medido (A5):** si las mitades están registradas en varios grupos, la recuperación cae a ~0-5 %.
- QU0244 tiene resumen interno, confirmado de forma independiente (B1, citando a una propuesta pública).

**Error de ejecución:** A4 con mínimo 3 falló (array vacío). La causa es una incompatibilidad lógica con F3, no
un bug del embudo. Se eliminó esa configuración y se declaró.
**Qué decidí:** proponer al equipo los cambios para `main` que están en `RESULTADOS_AB.md`. No se tocó `main`.

## 2026-11-28 ~11:10-13:45 · Rondas 3 a 7: firma v3, pruebas de otras propuestas públicas y detector integrado (rama `ramamikin`)

**Qué pasó:**
- Se comparó este repo con la "firma de invariantes" del repo `pregunta2` (perfil de seis categorías, nulo de
  cuerdas). Dos de sus cinco candidatos eran mitades copiadas y uno no tenía la estructura.
- **Firma v3** (8dbc050): perfil de seis categorías + estructura N2 + mitades no paralelas + nulo de grupos. Con
  forma pura (W = 1.0) recupera 95-100 % de los plantados exactos; la decisión de quitar la redondez se tomó
  después de ver el corpus y está declarada en `firma_v3.md`.
- **Ronda 4** (ideas de otras propuestas públicas): modelos falsos (X16), auditoría en Large (X17), sensibilidad (X18).
- **Ronda 5**: X19 (p específico) se descartó por la regla; X20 mostró que el ranking depende de cómo se tratan las
  cuerdas rotas.
- **Ronda 6**: color relativo (X22), a partir de la charla ("tu blanco es mi marrón"). El modelo es distintivo
  (p = 0.0005); ningún candidato lo reproduce.
- **Ronda 7**: la prueba A3 del compañero (rama `prueba-ab`) mostró que el embudo detecta mejor el género con el
  reparto alterado. Se pre-registró un **detector integrado (X23)** que mira con las dos lentes bajo un solo nulo,
  con una regla de adopción fijada antes. **Cumplió la regla**: 93-100 % de recuperación en los tres escenarios
  (exacto Rojas, exacto Murra, reparto alterado) y 1.7 % de falsos positivos.
- **X21** (rama `experimento/busqueda-libre`): búsqueda que no depende de los grupos del catalogador, para el límite
  que A5 midió. Corriendo.
**Errores:** las horas escritas en los encabezados de las rondas 3-7 estaban mal; se corrigieron según los
commits (3c7d48d). Un JSON del compañero estaba en codificación de Windows; los lectores aceptan ambas.
**Qué decidí:** la respuesta pasa a ser el top 5 del detector integrado, por la regla pre-registrada (Ronda 7).

## 2026-11-28 (~19:00-19:50) — `ramamikin` pasa a ser la rama oficial; X27, X28 y Canta 1549

**Qué pasó:**
- El equipo adoptó `ramamikin` (detector integrado X23) como respuesta oficial.
- **X27:** con 10 000 permutaciones el top 5 no cambia. Mismo orden, y entra completo en 10 de 10 semillas. Los p
  que no cuadraban entre X23 y X26 eran ruido de Monte Carlo.
- **X28 (regla "una sola vez", idea duna propuesta pública):** QU0501 repite su bloque. La secuencia de tamaños de grupo
  8, 11, 10, 5 aparece tres veces, así que es probablemente una tabla. El control una propuesta pública (QU0009) no se reproduce
  con nuestra edición.
- **Etnohistoria:** se agregó la visita de Canta y Guaura de 1549 (Pärssinen y Kiviharju, *Textos andinos* II,
  doc. 36), leída en fotos del libro:
  - el tributo se asigna en pares iguales (D y D, C y C, VI y VI);
  - el censo es un bloque por pueblo cerrado por su suma exacta (sumas comprobadas);
  - la misma población se cuenta varias veces.
- El PDF "TAWA PUKLLAY" (yupana) no aporta a la pregunta.

**Por qué:** había que cerrar tres dudas antes de la entrega:
- si el orden del top 5 dependía del ruido de las permutaciones;
- si algún candidato era un formato de tabla;
- cómo justificar desde los documentos el filtro de bloques repetidos.

**Errores:** el pre-registro de X27 decía "13 fichas"; con su propio criterio (p ≤ 0.10) eran 20, y se corrieron
las 20. Está declarado en el README.

**Qué decidí:** la lista oficial no cambia. En `RESPUESTA.md` se agregó la tabla "cuánta evidencia tiene cada
candidato": QU0501 sigue primero (4 de 5 pruebas), pero con la advertencia de tabla.

**Qué cambió en el plan:** falta que el compañero suba la rama `experimento/busqueda-libre` (X21), que
`RESPUESTA.md` cita y no está en GitHub.

## 2026-11-28 (~18:35-21:00) — "Sin nudos = 0" pasa a ser la lectura oficial

**Qué pasó:**
- El especialista confirmó en Discord que una cuerda sin nudos vale 0, y en la hackatón se indicó que no hay datos
  faltantes. X29 (antes X27, sensibilidad) ya mostraba que con esa lectura la lista cambia y la pregunta 3 no.
- **El equipo adoptó la lectura** (Ronda 13). Lo declaramos: se decidió después de ver X29.
- Al juntar `origin/ramamikin` (X27 precisión, X28 "una sola vez", Canta 1549) con el trabajo local, los nombres
  chocaban. Los locales se renumeraron: X27 → X29 y X28 → X30. No se perdió nada de ninguna de las dos copias.
- **X30:** validación con ceros (78-100 %, 3.3 % de falsas alarmas) y evidencia de la nueva lista (especificidad,
  cuerdas rotas, color, magnitud, "una sola vez" y corridas).
- **X31:** la regla de X27 aplicada a la lectura oficial (10 000 permutaciones, 35 fichas). Mismos cinco: QU0049,
  QU0118, QU0491, QU0155, QU0485. 6.º QU0432.

**Qué decidí:**
- Respuesta oficial = top 5 de X31. QU0118 es el candidato a destacar: resiste 3 de 4 pruebas (específico,
  magnitud, una sola vez) y tiene 1 sola cuerda rota de 18.
- La lista anterior queda completa en `RESPUESTA.md`. QU0155 y QU0485 están en las dos.
- `cargar.usar_sin_nudos_cero()` activa la lectura oficial. Por defecto sigue apagada para que E1-X28 se reproduzcan
  tal cual; la usan la demo, las láminas y X29-X31.

**Errores:** con 500 permutaciones y otra semilla, QU0491 dio p = 0.048 en vez de 0.011. Por eso corrimos X31 antes
de cambiar los documentos. Con 10 000 permutaciones queda 3.º (0.014), en el top 5 en 8 de 10 semillas.

## 2026-11-28 (~19:40-20:05) — X33: embedding de ventanas (rama `experimento/embeddings`)

**Qué pasó:**
- Se probó, a pedido del equipo, un embedding lineal (PCA) de ventanas de 26 cuerdas, pre-registrado.
- Como detector **no es válido**: 6.7 % de falsas alarmas y 58 % con la lectura de Murra.
- En el corpus no encuentra exceso (20 frente a 15.7, p = 0.16).
- Sus grupos (k-medias) siguen las cuerdas faltantes y el sitio.
- Encontró 4 pares de ventanas casi idénticas entre quipus distintos:
  - QU0048 – QU0346, de dos museos, con los mismos números;
  - QU0479 – QU0501, de Inkawasi.

**Por qué:** el embedding se aprende de lo que más varía en el corpus (completitud, sitio), y el parecido con una sola
ventana del modelo reproduce la reconstrucción de Rojas, no el género. Coincide con lo que se anticipó antes de
correrlo.

**Qué decidí:**
- La respuesta no cambia.
- Los pares entre quipus son un hallazgo descriptivo para reportar.
- QU0501 suma otra señal de pertenecer a un sistema de cuentas de Inkawasi.

## 2026-11-28 (~20:10-20:30) — Charla de Rojas: firma local de la costa (X35) y familias (X34)

**Qué pasó:**
- Con la transcripción de la charla del modelo se vio que nuestra firma exige las dos mitades y los dos 500, pero
  Rojas dice que en la costa (el 98 % del corpus) esos 500 no existen. Lo esperable ahí son las seis categorías locales
  en orden estándar.
- **X35** (firma local, pre-registrada) recupera el 100 % de los plantados, pero tiene 8.3 % de falsas alarmas: no es
  válida por su regla.
- En el corpus da 26 de 78 frente a 3.9. Un control posterior con perfiles falsos (X35b) mostró que la mayor parte de
  ese exceso es genérica (los grupos vecinos se parecen), pero el orden real supera a los 30 órdenes falsos
  (22 frente a 15.5 de media; p ≈ 0.03).
- **X34:** solo QU0501 pertenece a una familia de cuentas.

**Por qué:** la charla dice que el formato es el género y que la variante local es lo que se espera en la costa.

**Qué decidí:**
- Nada de esto cambia la respuesta de la pregunta 2.
- Se reporta como pista exploratoria y como coherencia etnohistórica: es la primera señal de corpus ligada al modelo.
- Los candidatos locales específicos son QU0465, QU0451 y QU0186.

## 2026-11-28/29 (~21:00-01:00) — Firma v4 (X37) y lista oficial final

**Qué pasó:**
- **Pre-registro de la v4** (3f6afe6), después del consejo de 5 asesores. Junta la secuencia de seis, los pares,
  el cierre en par, la bipartición, "una sola vez" y una variante local.
- **Enmienda v4.1** (fa8655e): C1 admite una cuerda añadida entre pares. Se hizo porque el control con la lectura de
  Murra falló (0.90); en la mentoría, Rojas dijo que las cuerdas de 10 y 20 son "redundantes".
- **Enmiendas de factibilidad, antes de ver resultados:**
  - huéspedes grandes de ≤ 500 cuerdas (una ficha de 1650 cuerdas hacía inviable la corrida);
  - corpus de ≤ 500 cuerdas (quedan fuera 4 de 398).
- **Validación:** controles ✓; falsas alarmas 0 % y 1.7 % ✓; tablas excluidas 97 % ✓.
  - La variante local detecta el 82-100 % ✓.
  - **La completa, solo el 38-47 % en quipus chicos → la v4 no es válida.**
- Se aplicó la alternativa: la lista de X31 sin los candidatos con > 50 % de cuerdas rotas.
  - **Lista oficial: QU0118, QU0155, QU0485, QU0432, QU0198.**
- **Corpus de la v4, descriptivo:** 9 de 355 frente a 17.8; 5 de los 9 mejores son de Pachacamac, por la variante
  local.

**Errores:**
- La primera corrida de la validación no guardaba avance y tenía una ficha de 1650 cuerdas.
- Un `pkill` mío cortó mi propio comando.
- Las estimaciones de tiempo fueron demasiado optimistas.

**Qué decidí:** respetar la regla de un solo intento.
- La respuesta es la lista alternativa.
- La variante local queda como siguiente paso validado a medias.
