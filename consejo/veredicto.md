## Dónde coincide el consejo

- **Bloques = grupos registrados (`okr_group_id`).** Los cinco asesores coinciden en no hacer cortes libres. Cuatro de cinco tampoco fusionan grupos. La defensa es "los cortes los hizo el arqueólogo, no nosotros".
- **Orden E-E-L-L.** Cuatro de cinco lo exigen. Como las mitades no tienen etiqueta, L-L-E-E ya queda cubierto.
- **R7 (color) sale del puntaje.** Hay unanimidad. Los colores son de Rojas y el texto de 1549 no los menciona.
- **Los pesos 0.50/0.30/0.20 no se pueden defender.** Cuatro de cinco proponen filtros más un puntaje simple.
- **El nulo tiene que repetir la búsqueda del máximo por quipu.** Así se corrige el sesgo por tamaño.
- **Hay que acotar S1/S2 y redefinir los faltantes.** Con la regla actual, el ranking queda vacío.

## Dónde choca el consejo

- **R6 (repetición).** First Principles y Expansionist lo ponen en el puntaje. Contrarian, Outsider y Executor lo dejan fuera porque se repiten valores en casi cualquier quipu. **Gana dejarlo fuera:** lo que no discrimina no puntúa.
- **N2 (proporciones del modelo).** El Executor lo conserva. Contrarian y First Principles lo sacan. **Se saca:** N2 copia a Rojas, no al género.
- **Intercalados y fusión de grupos.** Solo el Expansionist los defiende. Las cinco revisiones lo marcan como el mayor punto ciego: el test de permutaciones no compensa esa libertad extra, la paga en potencia.
- **Rellenar el top 5 "bajo umbral"** (Executor). Se rechaza. Es forzar los datos.

## Puntos ciegos que detectó la revisión

1. **El borrador castiga a su propia fuente.** Con los valores de Murra, d = 0.153 (verificado), y el N1 actual le quita puntos.
2. **Comparaciones múltiples.** Con unas 320 fichas evaluables, varios p < 0.05 salen por azar.
3. **Qué conserva el barajado** (tamaños de grupo, posición de los vacíos).
4. **Concentración de procedencia o registrador** en el top 5.
5. **El congelamiento tiene que poder verificarse.**
6. **No hay un control positivo arqueológico real.**

## La recomendación (reglas para firma.md v1)

**Definición para el pitch:** *"Un quipu tipo Huánuco tiene cuatro grupos consecutivos, registrados por el arqueólogo, seguidos de dos cuerdas sueltas casi iguales. Juntos forman dos mitades de tres categorías, con sumas parecidas, y cada mitad decrece de mayor a menor."*

**D1 · R6/R7.** Ninguno entra al puntaje. Van como columnas de evidencia del top 5: fracción de valores repetidos, contraste de color entre mitades, color común, series de tres, total redondo (sí/no) y procedencia.

**D2 · Pesos.** Se eliminan. Un candidato tiene que pasar todos los filtros:
- **F1.** G1..G4 son grupos registrados consecutivos, con ≥ 2 cuerdas cada uno.
- **F2.** S1 y S2 son grupos de una sola cuerda, contiguos, y S1 está entre los 3 grupos siguientes a G4. Entre ambos se toleran grupos fuera de suma.
- **F3.** Orden estricto: bloque 1 > bloque 2 > bloque 3 en las dos mitades. Murra lo cumple: 620 > 600 > 500.
- **F4.** d = |A−B| / max(A,B) ≤ 0.20.
- **F5.** e = |S1−S2| / max(S1,S2) ≤ 0.20.

**Puntaje = 1 − (d + e)/2.** Da 0.97 con la lectura de Rojas y 0.92 con la de Murra. N2 desaparece.

**D3 · Orden.** Solo E-E-L-L. Los intercalados no se corren antes de entregar. Si se corren después, van en un anexo rotulado "exploratorio, posterior al congelamiento".

**D4 · Bloques.** Solo `okr_group_id`, sin cortes ni fusiones.

**Faltantes.**
- **COMPLETO:** las 21+2 cuerdas del candidato tienen `available`. Solo los completos entran al top 5.
- **CON RESERVA:** hasta 1 cuerda `no_knots` por bloque, y ninguna rota o sin registro. Va en una lista aparte con el intervalo de valor que lo llevaría al top 5 (lista "candidatos a reestudio").
- El vacío nunca se suma como 0.
- Se reporta cuántas fichas se pierden por completitud. La regla no se cambia.

**Nulo y sesgo por tamaño.**
- 10 000 permutaciones por ficha. Se barajan los valores de nivel 1 de la ficha, conservando el tamaño de los grupos y la posición de las cuerdas sin valor.
- En cada permutación se repite la búsqueda completa: el mejor candidato que pase los filtros, y 0 si ninguno pasa.
- p = (1 + #{nulo ≥ observado}) / 10 001.
- Se reporta cuántos candidatos se probaron en cada ficha.
- Hacen falta 10 000 y no 1000. Con 1000 el p mínimo es ≈ 0.001, y Benjamini-Hochberg sobre unas 320 fichas no deja pasar a ninguna.

**Comparaciones múltiples.** Benjamini-Hochberg con q ≤ 0.10 sobre todas las fichas evaluables que tengan al menos un candidato completo.
- **Top 5:** fichas significativas, ordenadas por puntaje. Desempate: e menor, después más cuerdas con valor.
- **5.º contra 6.º:** se muestran puntaje, p y q de cada uno.

**Si hay menos de 5 significativos.** Se responde "hay k < 5 quipus significativos". Después van los mejores completos no significativos, rotulados así, y la lista con reserva. Esta regla se congela ahora.

**Controles.**
- **Positivos:** QU1001-Rojas y QU1001-Murra.
  - Grupos de Murra: 1-2, 3-8, 9-12, 13-21, 22-24, 25, 26.
  - Cada versión tiene que pasar F1 a F5, dar p ≤ 0.01 contra su propio nulo y quedar 1.º al insertarla en el corpus.
  - Si Murra falla, la firma está sobreajustada a la lectura de Rojas y no se congela.
- **Negativos:**
  - Rojas con una mitad reducida a la mitad tiene que fallar F4.
  - La mediana de QU1001 barajado tiene que quedar por debajo de 0.5.
- **Control arqueológico real:** no hay. Se declara como riesgo: el resultado es indicativo, no verificado.

**Evaluable.** ≥ 6 grupos y ≥ 10 cuerdas de nivel 1. Cada KH por separado. Los no evaluables se listan con su motivo.

**Congelamiento verificable.** Commit de firma.md v1 y del código del detector con el tag `firma-v1`. Su sha256 se envía a mentores u organizadores antes de abrir el corpus. Todo cambio posterior va al registro de cambios con fecha y motivo.

**Procedencia.** Se tabula el sitio y el registrador de cada ficha del top 5. Si 3 o más vienen del mismo sitio, se compara con la tasa base del corpus (Pachacamac = 15 %) y se declara como limitación. El ranking no se toca.

**Fuera de alcance:** escala absoluta (las 4000 casas), filtro de género previo, intercalados, fusión de grupos. Todo esto se puede implementar en unas 36 horas: los candidatos por ficha son pocos y las permutaciones se vectorizan.

## Lo primero que hay que hacer

Codificar QU1001-Murra como fixture (los valores de la traducción, con los grupos 1-2, 3-8, 9-12, 13-21, 22-24, 25, 26) y correr los filtros F1 a F5 y el puntaje sobre las dos versiones del modelo. Esto se hace antes de congelar y antes de tocar el corpus. Si alguna de las dos no pasa, se corrige la firma ahora, que todavía es legítimo.
