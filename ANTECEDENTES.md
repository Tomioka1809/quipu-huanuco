# Antecedentes: resúmenes y patrones útiles

> 2026-11-28 ~03:30. Complementa `INVESTIGACION.md`. Los textos descargados están en
> `lecturas/antecedentes/` (fuera de git por derechos de autor): PDFs, HTML, `txt/` con el texto extraído y
> `undeciphered_repo/` (clon de github.com/takzen/undeciphered, licencia MIT).
>
> Etiquetas: **[TEXTO COMPLETO]** se leyó el artículo; **[ABSTRACT]** solo el resumen (paywall);
> **[CALCULADO]** lo calculamos nosotros.

## Qué se pudo descargar

| Fuente | Archivo | Acceso |
|---|---|---|
| Contreras 2026a (arXiv 2607.00185) | `contreras2026a.pdf` | TEXTO COMPLETO |
| Contreras 2026b (arXiv 2610.38580) | `contreras2026b.pdf` | TEXTO COMPLETO |
| Medrano y Urton 2018 (valle de Santa) | `medrano_urton2018_academia.html` | Vista previa amplia: tablas, notas, cálculo de p |
| Medrano y Khosla 2024 | `medrano_khosla2024.html` | ABSTRACT (paywall) |
| Urton 2017, cuentas duplicadas | `urton2017_duplicados.html` | ABSTRACT |
| Urton y Chu 2019, *The Invention of Taxation* (Inkawasi) | `urton_chu2015.html` | ABSTRACT |
| Escrituras no descifradas: 3 estudios sobre quipus | `undeciphered_repo/studies/khipu/` | TEXTO COMPLETO + código |
| No accesibles | Julien 1988; Thompson 2024 (solo noticia); Hyland 2020 (géneros) | — |

## Caso "muy alto": Medrano y Urton 2018, valle de Santa

**Resumen.**
- Un padrón de 1670 (San Pedro de Corongo) registra 132 tributarios en 6 pachacas, con un tributo total de 367 pesos.
- Seis quipus (UR087-UR092) suman 133 grupos de 6 cuerdas.
- La suma de las primeras cuerdas da 359; con las cuerdas rotas imputadas, 367/368.
- El anclaje de la primera cuerda (recto o verso) divide los grupos en 63 R y 70 V. Eso se compara con dos
  mitades de 3 pachacas: 59 y 71 tributarios.

**Cómo emparejaron, en orden:**
1. conteo (grupos ↔ personas);
2. **suma total** (cuerdas ↔ tributo);
3. una **partición binaria** (anclaje ↔ mitad).
Los desajustes (63 frente a 59) los explican con un documento incompleto y con tributarios asignados por monto.

**Su test estadístico.** Suponen que los 134 posibles conteos de verso (0 a 133) son equiprobables y calculan
p = 6/134 = 0.045. **[CALCULADO]** Con un nulo binomial (cada cuerda R o V al 50 %), P(70 ≤ V ≤ 75) = **0.24**.
El resultado depende por completo del nulo elegido. Además, el padrón se agrupó en 3 + 3 pachacas *después* de
ver los quipus, una búsqueda que su p no corrige.

**Patrones que nos sirven:**
- **P1. La suma total como ancla.** Su prueba más fuerte no es la forma, es que la suma coincide con el
  documento (367). Nosotros descartamos los valores a propósito (forma, no valores). Una prueba
  complementaria: ¿algún candidato suma ~3938 o ~3880 (los totales de Murra y Rojas), o tiene mitades con la
  razón 2030/1720?
- **P2. El anclaje como mitad.** Ellos leen recto/verso como mitad. Nuestro modelo tiene todo en V, así que en
  Huánuco el anclaje **no** marca las mitades. Es coherente con no usarlo en la firma.
- **P3. Lección sobre el nulo.** Su p cambia de 0.045 a 0.24 según el nulo. Nosotros reportamos dos nulos
  (de cuerdas y de grupos), y eso es lo correcto: hay que decir en el pitch cuál se usó y por qué.
- **P4. Desajustes declarados.** Aceptan diferencias de 1 a 4 con una explicación. Nuestra tolerancia t cumple
  el mismo papel, pero fijada antes.

## Caso "alto": escrituras no descifradas (repo `undeciphered`, 3 estudios de quipus)

**Estudio 01: el clustering de Contreras 2026a mide la transcripción, no los quipus.**
- Siete variables de completitud (¿hay nudos en la base?, % de torsión en blanco o U…) predicen los clusters
  con 91 % de acierto.
- El cluster "imperial Inka" coincide exactamente con los 18 quipus del Museo de Arte de Dallas, 15 de ellos
  sin nudos registrados.
- La variable "¿hay nudos registrados?" sola da F1 = 0.83 para "imperial".

**Estudio 02: la lectura silábica de ALBA.**
- La misma búsqueda exhaustiva encuentra igual cantidad de "palabras" con quechua falso, sílabas al azar,
  suajili o el quipu barajado.
- Leer al revés da lo mismo.
- La validación "fuera de muestra" no es independiente: el 49 % de los patrones se repite.

**Estudio 03: el BERT de colores de Clindaniel.**
- Los clusters por color aparecen con pesos aleatorios.
- Los "3 conjuntos de colores" son niveles de frecuencia.
- Un modelo entrenado con colores barajados reproduce la estructura (ρ = 0.85).

**Sus principios:**
1. fijar los datos (commit);
2. un nulo antes de afirmar;
3. validar fuera de muestra por colección o sitio, no con folds al azar;
4. los resultados negativos son resultados.

**Patrones que nos sirven:**
- **P5. Sesgo de completitud de la transcripción.** Hay que verificar si las 89 fichas y los 5 del embudo
  tienen registros más completos que el resto. Nuestra firma exige cuerdas con valor, así que favorece las
  fichas bien transcritas. Esto es lo mismo que X1 (catalogador), pero medido con variables de completitud,
  que es más directo.
- **P6. Concentración por colección o museo.** Incahuasi aporta 11 de 23 (48 %). Hay que verificar si esas
  fichas son de un solo catalogador o excavación (Urton y Chu). Si lo son, "Incahuasi" puede ser un régimen
  de transcripción.
- **P7. Validación por grupo.** Hay que repetir el conteo a nivel corpus **sacando Incahuasi completa** (y
  luego cada sitio grande, uno a la vez). Si el exceso desaparece sin Incahuasi, el resultado depende de un
  solo sitio.
- **P8. Nulos que conservan las propiedades triviales.** Su nulo "quipu barajado" es nuestro nulo de grupos.
  Su conclusión vale para nosotros: el nulo de cuerdas es demasiado fácil de superar, porque destruye una
  estructura trivial (la repetición). Es exactamente lo que nos pasó con el paralelismo.
- **P9. Color.** Contra el puntaje de color basado en Clindaniel: la frecuencia explica casi todo. Si
  rehacemos el color, el nulo debe conservar la frecuencia de cada color. El nuestro ya lo hace, porque baraja
  cuerdas con su color.

## Artículos (resumen breve)

| Artículo | Resumen | Patrón útil |
|---|---|---|
| Contreras 2026a | UMAP + HDBSCAN y XGBoost sobre 619 quipus; F1 imperial 0.86; recuento R/V del valle de Santa 49/51 | Ejemplo de resultado sin nulo, refutado por el estudio 01 |
| Contreras 2026b (KFG, 650) | El clustering no supera el nulo de permutación ni el gaussiano. Log(cuerdas) explica el 52 % de la varianza en tipos de suma. El prefijo indica el catalogador; AS tiene 84-89 % de direcciones de nudo desconocidas. Un resultado de un solo catalogador no se reproduce en otra máquina | **P10. Tamaño.** Revisar si la tasa de "pasa" crece con log(cuerdas) más allá del nulo por ficha. **P11.** Fijar el entorno (uv.lock) y comprobar que todo se reproduce |
| Medrano y Khosla 2024 [ABSTRACT] | Relaciones de Ascher en el ≥ 74 % de 650 quipus. Las cuerdas superiores registran pocas sumas y marcan quipus "de trabajo". **Cuerdas colgantes blancas como límite de grupos de cuerdas suma.** Reunieron un quipu roto por aritmética | **P12.** Nuestros totales S1 y S2, ¿son cuerdas suma? (X2). **P13.** En el modelo, ¿hay cuerdas blancas en la frontera? Nuestra C1 (frontera de color) podría alinearse con esta convención |
| Urton 2017, duplicados [ABSTRACT] | Cada comunidad tenía ≥ 4 contadores con los mismos registros. Hay conjuntos de 2-3 quipus con cuentas coincidentes (Chachapoyas). Secuencias de 3 números como "etiquetas de identidad" | Explica el exceso de grupos paralelos. **P14.** Las secuencias de 3 números como etiqueta: el modelo de Huánuco tiene 3 categorías por mitad |
| Urton y Chu (Inkawasi) [ABSTRACT] | Fórmula exclusiva de Inkawasi: número grande, "número fijo" y números adicionales, donde fijo + adicionales = grande. El fijo sería un impuesto | **P15 (importante).** Los candidatos de Incahuasi QU0485 (totales 10/10) y QU0501 (20/20) podrían ser **la fórmula de Inkawasi con su número fijo repetido**, no totales tipo Huánuco. Es falsable: ¿10 y 20 son los números fijos de Inkawasi? |
| Hyland 2016 (citado en Medrano y Urton) | Las **bandas de color** registran datos individuales y la **seriación**, datos agregados (Anchucaya) | **P16.** El modelo de Huánuco es agregado (categorías por mitad), así que esperaríamos seriación, no bandas. Es un criterio de color con base etnográfica |
| Hyland, Ware y Clark 2014 | Dirección de nudo S/Z = mitad (Hanan/Urin) en un texto híbrido | Otra codificación de mitad. Revisar si las mitades de los candidatos difieren en dirección de nudo |
| Hyland 2020, *Subject indicators and the decipherment of genre* | Los "kaytes" (atados de hilo en la cuerda principal) indicaban el **género** del quipu | **P17.** La pregunta 2 habla de "género". Si el corpus registra kaytes o envolturas en la cuerda principal, sería un indicador de género independiente de la forma |
| Murra, *Las etno-categorías de un khipu estatal* (Xauxa) | Otro modelo etnohistórico, reconstruido por Murra | **P18.** Un segundo modelo para comparar: si nuestra firma también "encuentra" Xauxa, no es específica de Huánuco |

## Patrones convertidos en experimentos (ordenados por valor para la entrega)

| ID | Experimento | Patrón | Qué lo falsaría | Costo |
|---|---|---|---|---|
| X8 | ¿Los totales 10/10 y 20/20 de Incahuasi son la fórmula de Inkawasi (número fijo)? Ver si 10 y 20 se repiten como "fijos" en otras fichas de Incahuasi | P15 | Si 10 y 20 no son recurrentes en Incahuasi, se mantiene la lectura de "totales" | ~30 min |
| X2 | ¿S1 y S2 son cuerdas suma de su mitad? | P12 | Si no lo son, los totales no son sumas genéricas | ~30 min |
| X1′ | Completitud y catalogador: ¿los candidatos tienen registros más completos, controlando por tamaño? | P5, P6, P10 | Si no hay diferencia, no hay sesgo de transcripción | ~30 min |
| X9 | Conteo a nivel corpus excluyendo un sitio a la vez (Incahuasi, Pachacamac…) | P7 | Si el exceso de la v2 persiste sin Incahuasi, no depende de un solo sitio | ~20 min (reusa nulos) |
| X10 | Anclaje de valores: ¿algún candidato tiene sumas cercanas a las de Murra o Rojas, o la razón de mitades 2030/1720? | P1 | Probablemente ninguno; sería un dato negativo útil | ~15 min |
| X11 | Color: seriación frente a bandas en el modelo y en los candidatos | P16 | Si el modelo no es seriado, la hipótesis de Hyland no aplica | 1 h |
| X6 | Reproducibilidad con un comando y el entorno fijado | P11 | — | 45 min |
