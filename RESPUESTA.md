# Respuesta: los cinco quipus que mejor representan el género de Huánuco

> **Pregunta principal: nivel 2**, con los niveles 1 y 3. Detector integrado (X23, pre-registrado en 09a706d y
> adoptado en a950f98), con la **lectura oficial "sin nudos = 0"** (Ronda 13), el orden fijado con 10 000 permutaciones
> (X31) y el **requisito de cuerdas rotas** de la regla de adopción de X37 (Ronda 17). Datos: Open Quipu, commit
> `00f56d7`. Estado al 29-nov, 01:00.

## En una frase

Integramos las dos lentes del equipo en **un solo detector** y lo probamos con quipus tipo Huánuco plantados en quipus
reales: los encuentra en el **78-100 %** de los casos, con **3.3 %** de falsas alarmas. Lo corrimos sobre 398 quipus,
leyendo las cuerdas sin nudos como 0, y descartamos los candidatos montados sobre cuerdas rotas. Los cinco candidatos
son **QU0118, QU0155, QU0485, QU0432 y QU0198**. El que más pruebas resiste es **QU0118** (Ethnologisches Museum,
Berlín).

## Por qué "sin nudos = 0"

El especialista (Alejo Rojas) confirmó que una cuerda sin nudos vale 0, y en la hackatón se indicó que no hay datos
faltantes. Hasta la Ronda 12 tratábamos las 12 628 cuerdas `no_knots` (un tercio del corpus) como faltantes, y un
candidato con una cuerda faltante no entraba. Con la lectura oficial:

- **Más quipus evaluables:** 281 fichas tienen al menos un candidato completo, frente a 113.
- **Siguen faltando solo 96 cuerdas** (`invalid_contribution` y `omitted_knots`), cuyos nudos no permiten leer el
  valor.
- **Lo declaramos:** la decisión la tomó el equipo después de ver X29, que ya daba esta lista. Por eso dejamos la
  lista anterior completa más abajo, con su evidencia.

## Cómo elegimos

Un quipu representa el género si tiene la estructura del modelo, sus dos mitades no son copia una de otra, y ese
parecido no se explica por el azar. Lo miramos con dos lentes:

| Lente | Qué mide | Ve mejor |
|---|---|---|
| **Seis categorías** (firma v3) | Cuánto se parece el **reparto** de las seis sumas (A, B, C, D y los totales E, F) al de Huánuco: 800 / 700 / 800 / 580 / 500 / 500, sin escala | Quipus con el reparto de Huánuco, aunque tengan mucho ruido o la lectura de Murra |
| **Embudo** (firma v2, mitades no copiadas) | Si las dos mitades suman parecido, sus totales también, y cada mitad decrece | Quipus del mismo tipo con el reparto alterado |

**Detector integrado:** las 10 estadísticas (9 del embudo y la forma de la v3) se calculan sobre las mismas
permutaciones de grupos (1000 por quipu), y el p corrige por haber mirado con las dos lentes (min-p de
Westfall-Young). **Top 5 = los cinco de menor p**, con 10 000 permutaciones para fijar el orden (X27, X31); desempate por la forma.


### ¿Funciona? Quipus tipo Huánuco plantados en 60 quipus reales (con sin nudos = 0, X30)

| Escenario | Ruido por cuerda | Detector integrado | Antes (sin nudos = faltante) |
|---|---|---|---|
| Perfil exacto de Rojas | 0 / 10 / 20 / 30 % | **100 / 100 / 97 / 93 %** | 100 / 100 / 98 / 95 % |
| Lectura de Murra | 0 / 10 / 20 / 30 % | **98 / 93 / 92 / 78 %** | 98 / 100 / 98 / 93 % |
| Mismo género, reparto alterado (×0.6 a ×1.4) | 0 / 10 / 20 % | **93 / 93 / 85 %** | 98 / 98 / 93 % |
| Falsas alarmas (sin nada plantado) | | **3.3 %** (2 de 60) | 1.7 % |

Con los ceros, los quipus huéspedes tienen más cuerdas evaluables y más candidatos, así que el ruido de fondo sube un
poco. El detector sigue encontrando casi todos los plantados y sus falsas alarmas quedan debajo del 5 %.

## Por qué esta lista: la firma v4 y la regla de cuerdas rotas (X37)

Probamos una **firma v4** que junta lo que más pesa para el género según Rojas, la literatura y otras propuestas públicas:
- la secuencia de seis;
- los pares iguales;
- el cierre en par;
- "una sola vez";
- una variante local para la costa.

Antes de correrla escribimos su validación y una regla de adopción.

- **La v4 no pasó su validación.** Su variante completa detecta solo el 38-47 % del modelo plantado en quipus chicos:
  allí, barajar los grupos vuelve a armar el patrón. Se aplicó la alternativa escrita antes: la lista del detector
  integrado (X31), **sin los candidatos con más de la mitad de sus cuerdas rotas**.
  - Salen QU0049 (6 de 10 rotas) y QU0491 (13 de 13).
  - Entran QU0432 y QU0198, los siguientes por p.
- **Lo que la v4 sí demostró:**
  - su **variante local** (las seis categorías que Rojas espera en la costa) encuentra el 82-100 % de los casos
    plantados, con 0-1.7 % de falsas alarmas;
  - la regla **"una sola vez" rechaza el 97 % de las tablas**.
  Ninguno de los cinco candidatos repite su bloque.

## Los cinco candidatos (pregunta 2)

| # | Quipu | Museo · procedencia | Cuerdas | p (10 000 perm.) | Qué se parece a Huánuco | A favor | En contra |
|---|---|---|---|---|---|---|---|
| 1 | **QU0118** | **Ethnologisches Museum, Berlín · procedencia "Marquez"** | 29 | 0.013 | 246 / 425 / 338 / 243 / 50 / 80 (forma 0.81) | **El más sólido:** específico (7.º de 180), números del orden del modelo (total 1382; resiste la magnitud, p 0.016), 1 sola cuerda rota de 18, aparece una sola vez | No resiste el nulo por corridas (0.098); los totales (50 y 80) no son iguales |
| 2 | QU0155 | Ethnologisches Museum, Berlín · Ica | 30 | 0.015 | 6426 / 13367 / 13250 / 27812 / 9528 / 9094 (forma 0.80) | Está en el top 5 con las dos lecturas de las cuerdas sin nudos; 1 cuerda rota de 10 | Poco específico (101.º de 180); no resiste la magnitud ni las corridas |
| 3 | QU0485 | Inkawasi, Cañete | 211 | 0.015 | Mitades de 195 y 195 | También está en el top 5 con las dos lecturas; resiste las corridas (0.010); su bloque no se repite | 5 de 10 cuerdas rotas (justo el límite); el registro une dos quipus atados (UR264 y UR265) |
| 4 | **QU0432** | Ethnologisches Museum, Berlín · Pisco | 71 | 0.031 | 7 / 6 / 6 / 5 / 4 / 4 (forma 0.97) | **El parecido más específico** (1.º de 180: calza con el orden real mejor que con cualquier otro); resiste las corridas (0.002); 3 cuerdas rotas de 21 | Números muy chicos (total 32): no resiste la magnitud |
| 5 | QU0198 | Ethnologisches Museum, Berlín · sin procedencia | 32 | 0.033 | 10 / 12 / 12 / 6 / 2 / 9 (forma 0.87) | Ninguna cuerda rota (0 de 15); aparece una sola vez | Números chicos (total 51); poco específico (15.º de 180); no resiste las corridas (0.15) |

Huánuco: A, B = 800, 700 (estatal); C, D = 800, 580 (local); E, F = 500, 500. "Específico": puesto del reparto de
Huánuco entre sus 180 reordenamientos posibles (X16). Cuerdas rotas: edición Large (X17). Evidencia: `exploratorio/
x30_resultados/oficial.json` y, para QU0198 y QU0432, `exploratorio/x37_resultados/evidencia_respaldo.json`.

### Cuánta evidencia tiene cada candidato (para priorizarlos)

| Prioridad | Quipu | p | Específico (X16) | Magnitud (X25) | Corridas (X26) | Una sola vez (X28) | Cuerdas rotas | Pruebas que resiste |
|---|---|---|---|---|---|---|---|---|
| 1 | **QU0118** | 0.013 | ✓ 7.º de 180 | ✓ 0.016 | ✗ 0.098 | ✓ | 1 de 18 | **3 de 4** |
| 2 | **QU0432** | 0.031 | ✓ 1.º | ✗ (total 32) | ✓ 0.002 | ✓ | 3 de 21 | **3 de 4** |
| 3 | QU0485 | 0.015 | ✗ 86.º | no aplica (embudo) | ✓ 0.010 | ✓ | 5 de 10 | 2 de 3 |
| 4 | QU0155 | 0.015 | ✗ 101.º | ✗ (total 79 487) | ✗ 0.47 | ✓ | 1 de 10 | 1 de 4 |
| 5 | QU0198 | 0.033 | ✗ 15.º | ✗ (total 51) | ✗ 0.15 | ✓ | 0 de 15 | 1 de 4 |
| excluido | QU0049 | 0.009 | ✗ 44.º | ✗ (total 18) | ✗ 0.15 | ✓ | **6 de 10** | — |
| excluido | QU0491 | 0.014 | ✗ 19.º | no aplica | ✗ 0.10 | ✓ | **13 de 13** | — |

- **QU0118 es el mejor candidato:** calza con el orden real de Huánuco mejor que con 173 de sus 179 reordenamientos,
  con números del orden del modelo y casi sin cuerdas rotas.
- **QU0432 tiene el parecido más específico** de todo el corpus, pero con números muy chicos.
- **QU0155 y QU0485 son los más estables:** están en el top 5 con las dos lecturas de las cuerdas sin nudos.
- **Cuatro de los cinco son quipus chicos o medianos** (29-71 cuerdas), donde X36 mostró que los registros sin
  repetición son más frecuentes.
- **Ninguno sobrevive a la corrección por comparaciones múltiples.** Son candidatos para revisión arqueológica, no
  hallazgos.
- Color relativo (X22): ningún candidato reproduce la lógica de color del modelo.

## Antes: con las cuerdas sin nudos como faltantes (hasta la Ronda 12)

Esta fue la respuesta hasta las 19:00 del 28-nov. La dejamos completa porque muestra qué candidatos dependen de
cómo se leen las cuerdas sin nudos: **QU0155 y QU0485 están en las dos listas**; QU0271 y QU0501 bajan con los ceros
(p 0.25 y 0.105), y QU0411 queda 11.º (p 0.045).

### Los cinco candidatos con la lectura anterior

| # | Quipu | Museo · procedencia | Lente | p (10 000 perm., X27) | Qué se parece a Huánuco | A favor | En contra |
|---|---|---|---|---|---|---|---|
| 1 | **QU0271** | Museo Larco, Lima · sin procedencia | Seis categorías | 0.012 | 459 / 312 / 247 / 197 / 331 / 256 (forma 0.88) | El p más bajo del corpus; ninguna cuerda rota | Calza igual con otros órdenes de las mismas sumas (77.º de 180): parecido poco específico |
| 2 | **QU0485** | Inkawasi, Cañete | Embudo | 0.013 | Mitades de 195 y 195, totales 10 y 10 | 1.º del embudo; en el top 5 con 10 de 10 semillas (A1, A2) | 5 de las 10 cuerdas de esas mitades están rotas; el registro une dos quipus atados (UR264, incompleto, y UR265); el 10 es un número fijo típico de Inkawasi (X8) |
| 3 | **QU0155** | Ethnologisches Museum, Berlín · Ica | Seis categorías | 0.015 | 6426 / 13367 / 13250 / 27812 / 9528 / 9094 (forma 0.80) | p bajo | Poco específico (101.º de 180) |
| 4 | **QU0501** | Inkawasi, Cañete | Seis categorías y embudo | 0.019 | 101 / 98 / 116 / 73 / 63 / 26 (forma 0.93); mitades de 219 y 219 | **El más sólido:** lo eligen las dos lentes, otra propuesta pública (una propuesta pública, 2.º) y su parecido es específico (1.º de 180) | 6 de 23 cuerdas rotas: sus sumas son mínimos. Su bloque de grupos se repite tres veces en el quipu: probable formato de tabla (X28) |
| 5 | **QU0411** | Musée du quai Branly, París · sin procedencia | Seis categorías | 0.026 | 21914 / 6777 / 29188 / 10504 / 23284 / 24072 (forma 0.80) | Ninguna cuerda rota | Poco específico (103.º de 180) |
| 6.º | QU0100 | Perú, sin sitio (donación Gaffron) | Seis categorías | 0.046 | 1143 / 925 / 999 / 619 / 481 / 655 (forma 0.95) | Específico (3.º de 180), resiste la magnitud (X25), 4.º en el alineamiento (E6) | Queda 6.º; no resiste el nulo por corridas (X26) |

Huánuco: A, B = 800, 700 (estatal); C, D = 800, 580 (local); E, F = 500, 500. "Modelo real entre 180": puesto del
reparto de Huánuco entre sus 180 reordenamientos posibles (X16); 1.º = el quipu calza mejor con el orden real que
con cualquier otro. Las cuerdas rotas vienen de la edición Large (X17, X24). Evidencia completa:
`exploratorio/x24_resultados/evidencia.json`; dibujos de cada candidato debajo del modelo en `resultados_v3/fichas/`
y en la demo. Los p son los de 10 000 permutaciones (X27): el top 5 es el mismo que con 1000, en el mismo orden, y
entra completo en 10 de 10 semillas.

**Cómo leerlos:**
- **QU0501** es el candidato que más señales independientes reúne. Viene de Inkawasi, un centro administrativo
  inca, el tipo de lugar donde se esperaría un registro de tributo.
- **QU0485** representa la forma de "dos mitades que suman igual", pero la mitad de sus cuerdas en ese tramo están
  rotas y el registro une dos quipus atados: su igualdad podría ser incompleta.
- **QU0271, QU0155 y QU0411** tienen el reparto de seis categorías, pero también calzan con otros órdenes de las
  mismas sumas. Son candidatos numéricos, no específicos.
- **Ninguno sobrevive a la corrección por comparaciones múltiples** (q mínimo 0.45). Son candidatos para revisión
  arqueológica, no hallazgos.
- **Mención:** QU0100 (6.º, p 0.046) y QU0054 (p 0.066) tienen el parecido más específico. QU0244 (Leymebamba,
  p 0.076) tiene totales 500 / 500 y cuerdas resumen internas (una propuesta pública, verificado en B1).

#### Cuánta evidencia tenía cada candidato

El orden de arriba es el del detector (menor p). Para un arqueólogo, el orden útil es el de **cuántas pruebas
independientes resiste** cada candidato. Ninguna de estas pruebas cambia la lista: todas se escribieron antes de
correrlas y son descriptivas.

| Prioridad | Quipu | p (X27) | Dos lentes | Específico (X16) | Magnitud (X25) | Corridas (X26) | Una sola vez (X28) | Cuerdas rotas | Pruebas que resiste |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **QU0501** | 0.019 | ✓ (y una propuesta pública) | ✓ 1.º de 180 | ✓ | ✓ | ✗ tabla | 6 de 23 | **4 de 5** |
| 2 | **QU0271** | 0.012 | ✗ | ✗ 77.º | ✓ | ✓ (y al revés) | ✓ | 0 de 14 | 3 de 5 |
| 3 | **QU0485** | 0.013 | ✗ (embudo; 10 de 10 semillas) | ✗ 71.º | no aplica (lente embudo) | ✓ | ✓ | 5 de 10 | 2 de 4 |
| 4 | QU0155 | 0.015 | ✗ | ✗ 101.º | ✗ | ✗ | ✓ | 1 de 10 | 1 de 5 |
| 5 | QU0411 | 0.026 | ✗ | ✗ 103.º | ✗ | ✗ | ✓ | 0 de 12 | 1 de 5 |
| mención | QU0100 | 0.046 | ✗ | ✓ 3.º | ✓ | ✗ | ✓ | 1 de 19 | 3 de 5 |
| mención | QU0244 | 0.076 | ✗ (embudo) | ✗ 143.º | no aplica | ✓ (y al revés) | ✓ | 2 de 14 | 2 de 4 |

- **QU0501 es el mejor candidato, con una advertencia nueva:** su bloque de grupos (8, 11, 10, 5 y uno de 12 o 14)
  aparece **tres veces** en el quipu. Es la forma de una tabla, un bloque por unidad, como las cuentas repetidas de
  Inkawasi o el censo por pueblos de Canta (1549, `ETNOHISTORIA.md`). Puede ser un registro del mismo tipo que Huánuco
  repetido para varias unidades, o una cuenta de almacén con otra lógica. Es la primera pregunta para el arqueólogo.
- **QU0271 es el más limpio** (ninguna cuerda rota, resiste la magnitud y los dos ataques), pero su reparto también
  calza con otros órdenes de las mismas sumas.
- **QU0155 y QU0411** solo tienen el p: su parecido es numérico y desaparece al exigir la magnitud del modelo.
- **QU0244** es el único candidato cercano en un sitio donde Rojas espera este tipo de plan (Leymebamba).

### ¿Depende de ignorar la escala? (X25, lectura anterior)

otra propuesta pública (una propuesta pública) reporta que la coincidencia con Huánuco "solo existe sin magnitud". Lo probamos exigiendo que
el total de las seis sumas esté entre 388 y 38 800 (un orden de magnitud alrededor de los 3 880 del modelo), con la
misma ventana dentro del nulo:

- **QU0501, QU0271 y QU0100 siguen con p ≤ 0.05** (sus totales: 477, 1 802 y 4 822). Su parecido no depende de
  ignorar la escala.
- QU0155 y QU0411 quedan fuera (sus totales son de decenas de miles) y QU0054 también (total 92).
- A nivel corpus no cambia nada: 4 de 67 con p ≤ 0.05 frente a 3.4 esperados.

### Lo que dijeron los especialistas (28-nov)

Según respuestas de Alejo Rojas publicadas en Discord: el color es relativo a cada localidad, el orden y los
servicios son estándar, "el orden mayor es más determinante" (el nulo de grupos que usamos) y los planes como Huánuco
se esperarían en **Leymebamba y Arica**, no en la costa. Ahí, el mejor candidato es **QU0244** (p = 0.067, totales
500 / 500), al borde. Detalle en `ETNOHISTORIA.md`.

### Los ataques de una propuesta pública (X26, lectura anterior)

El equipo una propuesta pública sometió a sus candidatos a 8 ataques. Cinco ya estaban en nuestro método (mezcla por grupos,
BH, p específico con 179 permutaciones, pesos, y el color, que no puntuamos). Corrimos los dos que faltaban:

| Quipu | p integrado | Leído al revés | Nulo por corridas de valores iguales |
|---|---|---|---|
| QU0271 | 0.016 | **pasa** (0.020) | **pasa** (0.004) |
| QU0485 | 0.010 | no (0.15) | **pasa** (0.002) |
| QU0155 | 0.020 | no (0.15) | no (0.47) |
| QU0501 | 0.016 | no (0.09) | **pasa** (0.002) |
| QU0411 | 0.028 | no (0.15) | no (0.08) |
| QU0244 (mención) | 0.052 | **pasa** (0.016) | **pasa** (0.002) |

Leer al revés pide que el parecido aparezca también en el sentido contrario; según Rojas, los quipus se leen
"siempre desde la izquierda", así que no pasarlo no los descalifica. El de corridas es más exigente y lo pasan
QU0271, QU0485 y QU0501. Sus cuatro candidatos (QU0479, QU0007, QU0465, QU0128) no se distinguen del azar en nuestro
detector (p de 0.18 a 1.0).

## Pregunta 1: quipus compatibles

Con la lectura oficial, **281 de las 398 fichas evaluables** tienen al menos un candidato completo con mitades no
copiadas (`exploratorio/x29_resultados/corpus.csv`, ordenadas por p; con 10 000 permutaciones,
`exploratorio/x31_resultados/orden.csv`). Trece tienen p ≤ 0.05. Con la lectura anterior eran 113
(`exploratorio/x23_resultados/corpus.csv`).

## Pregunta 3: ¿regularidad o coincidencia?

| Método | Quipus con p ≤ 0.05 | Esperados por azar | p |
|---|---|---|---|
| **Detector integrado, sin nudos = 0 (oficial)** | **13 de 281** | **14.1** | **0.65** |
| Detector integrado, lectura anterior | 5 de 113 | 5.7 | 0.67 |
| Seis categorías (v3-forma) | 6 de 112 | 5.6 | 0.49 |
| Embudo, nulo de grupos (E5) | | | p global 0.19 |
| Alineamiento de secuencias, nulo de grupos (E6b) | 15 | 19.9 | 0.90 |

- **Ningún método encuentra más quipus tipo Huánuco que los que da el azar.** Los candidatos son, en número,
  los que se esperan como falsos positivos, con las dos lecturas de las cuerdas sin nudos.
- **El negativo es informativo, con un límite medido.** El detector encuentra casi todos los quipus tipo Huánuco
  que plantamos, así que, si el género fuera común en el corpus **y estuviera registrado con una agrupación como la
  del modelo**, lo habríamos visto. Si el catalogador agrupó las cuerdas de otra forma, la recuperación de los
  detectores con grupos cae (A5). Para ese caso corrimos una **búsqueda sin grupos** (X21, rama
  `experimento/busqueda-libre`; **su código todavía no está subido al repo**): detecta el 67 % de esos plantados (ruido 10 %) sin falsas alarmas, y en el corpus
  tampoco encuentra exceso (2 con p ≤ 0.05 frente a 18 esperados). Sus dos candidatos tienen otra explicación:
  QU0098 repite el patrón 10, 2, 1, 2 en 12 grupos, y en QU0244 el tramo usa sus cuerdas resumen.
- **Coherente con la etnohistoria:** cada quipu registraba un evento. El género de Huánuco (el reparto del tributo
  de una unidad decimal) se espera en pocos quipus, y gran parte del corpus son cuentas de almacén y contextos
  funerarios (`ETNOHISTORIA.md`).

## Cómo llegamos aquí (transparencia)

| Hora (28-nov) | Paso | Commit |
|---|---|---|
| madrugada | Firma v1 (0 de 398) y v2 (89 con la forma), congeladas con tags | `firma-v1`, `firma-v2` |
| mañana | Embudo: mitades no copiadas + nulo de grupos; pruebas de robustez y potencia (X13) | 3b5423b … f6869e6 |
| 11:11 | Firma v3 (seis categorías), integrando la firma de invariantes del repo `pregunta2` | 8dbc050 |
| 12:25-13:42 | Rama `prueba-ab` del compañero: A1-A5, B1, B2 | 87be9af, 6a1ead8 |
| 12:42-13:25 | Pruebas tomadas de otras propuestas públicas (X16-X18), mejoras (X19, X20), color relativo (X22) | 11ee000 … 37c7274 |
| 13:32 | Pre-registro del detector integrado (X23) y su regla de adopción | 09a706d |
| 13:42 | X23 cumple la regla y pasa a ser la respuesta | a950f98 |
| 18:35 | Sensibilidad "sin nudos = 0" (X29, antes X27) | 0cfecdc, 305d751 |
| 19:00-19:45 | El equipo adopta "sin nudos = 0" (Ronda 13); se juntan las ramas; validación y evidencia (X30) | 19edeb7, c6b73b4, 3c977cd |
| 20:30 | Orden con 10 000 permutaciones (X31): los mismos cinco | ver `git log` |

Cada cambio de lista está declarado: primero el embudo, después la v3, luego el integrado y, al final, la lectura "sin nudos = 0", siempre con una regla
escrita antes de mirar el resultado.
