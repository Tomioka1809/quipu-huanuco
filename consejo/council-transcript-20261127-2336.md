# Transcripción del consejo
Fecha: 20261127-2336

## Pregunta original
Usar el consejo de 5 agentes para decidir las 4 decisiones de la firma y otras necesarias para definir qué es un quipu tipo Huánuco.

## Pregunta enmarcada
# Pregunta para el consejo

## Decisión
Definir la "firma" (criterio formal de parecido) de un quipu "tipo Huánuco" para la Hackatón Global del Quipu 2026 (27-29 nov 2026, Cusco). El equipo declaró la PREGUNTA 2: "¿Cuáles son los cinco quipus arqueológicos del corpus que mejor representan el género del modelo etnohistórico y qué evidencias sustentan su selección?" (las preguntas 1 = qué quipus son compatibles y 3 = demostrar que no es coincidencia quedan como secundarias).

Hay que resolver 4 decisiones abiertas del borrador y proponer otras que falten para definir bien qué es un "quipu tipo Huánuco".

## El modelo (QU1001, reconstrucción moderna de Alejo Rojas a partir de la visita colonial de 1549 a los chupaychu, Huánuco)
26 cuerdas colgantes (nivel 1) + 2 subsidiarias (no entran en las sumas):

| Bloque | Cuerdas | Valores | Suma | Colores (Ascher) |
|---|---|---|---|---|
| E1 estatal | 1-2 | 400 400 | 800 | W W:KB |
| E2 estatal | 3-6 | 150 150 200 200 | 700 | KB KB W W |
| L1 local | 7-12 | 120 60 120 60 400 40 | 800 | AB AB AB AB W W |
| L2 local | 13-21 | 240 40 40 40 60 40 40 40 40 | 580 | AB W W W W AB W W W |
| fuera de suma | 22-24 | 68 40 40 | - | BL GG GG |
| E3 estatal | 25 | 500 | 500 | W |
| L3 local | 26 | 500 | 500 | W:KB |

Estatal = 2000 (proporciones 0.40/0.35/0.25), local = 1880 (0.43/0.31/0.27); diferencia 6 %. Referencia administrativa: 4000 = cuatro waranqas. Alejo Rojas (autor del modelo, jurado/organizador) dijo: los servicios locales son "una constante, un estándar inca"; "si identifican el patrón de las seis categorías tributarias (3 estatales + 3 locales), ya tienen resuelto medio problema". El espaciado en cm del modelo es ilustrativo (la fuente no lo mide). Los grupos 1-2, 3-6, 7-12, 13-21, 22-24, 25, 26 coinciden con los bloques.
Hallazgo propio: la traducción inglesa del documento de 1549 (Murra) da 620 para el bloque 7-12 (no 800) y otros valores algo distintos: la reconstrucción es una interpretación, así que no conviene depender de valores exactos.

Guía oficial de la organización: definir el criterio de parecido ANTES de recorrer el corpus (ej. "dos bloques contiguos que sumen cerca de la mitad cada uno con subdivisión comparable"); mostrar top 5 con cuerdas, valores, color y faltantes; comparar 5.º vs 6.º; validar mezclando cuerdas dentro de cada ficha y reportar casos no evaluables. "No fuerces los datos a coincidir"; vacío ≠ 0; posición (ordinal vs distancia al punto de unión son distintos); color: buscar repeticiones y contrastes, hay series de tres, no asumir color = servicio. Soluciones transparentes, reproducibles y explicables (el jurado puede pedir explicar o modificar cualquier módulo en vivo).

## El corpus (Open Quipu Medium, 600 quipus de museos, basado en Open Khipu Repository)
- Tabla cord: recorded_order, okr_level (1=colgante), total_value, value_status (available / no_knots / ...), color_pattern, okr_group_id (grupo registrado por el arqueólogo), group_spacing_cm.
- 587 fichas con cuerdas; 322 tienen ≥6 grupos de nivel 1; promedio 11.2 grupos por ficha, 7.5 cuerdas por grupo; 21 % de los grupos son de una sola cuerda.
- ~1/3 de las cuerdas de nivel 1 no tienen nudos (no_knots). Tamaños de 1 a 1650 cuerdas (media ~64).
- Ningún quipu del corpus proviene de Huánuco (Pachacamac 90, Ica 48, Incahuasi 29, Leymebamba 22...).

## Borrador actual de la firma
Candidato = 4 grupos registrados consecutivos G1..G4 (=E1 E2 L1 L2) + 2 cuerdas posteriores S1, S2 (=E3, L3). Mitad A = G1+G2+S1, B = G3+G4+S2. Se toma el mejor candidato por quipu.
- Numérico (peso 0.50): N1 equilibrio de mitades (d≤0.10→1, 0 en 0.30); N2 distancia de proporciones a las del modelo; N3 orden bloque1>bloque2>bloque3 en cada mitad; N4 S1≈S2 ("constante").
- Estructural (0.30): S1 cada G tiene ≥2 cuerdas; S2 fracción de valores repetidos dentro de su bloque (R6).
- Cromático (0.20): C1 contraste de colores secundarios entre mitades (KB solo en E, AB solo en L), C2 existe un color común (W) (R7).
- Faltantes: si alguna cuerda del candidato no tiene valor → INCOMPLETO, lista aparte, fuera del top 5.
- Evaluable: ≥6 grupos y ≥10 cuerdas de nivel 1; cada ficha KH por separado.
- Validación: QU1001 debe dar ≥0.95; barajado debe bajar; insertado en el corpus debe quedar 1.º; luego permutaciones por quipu (p-valor).

## Decisiones abiertas
1. ¿R6 (valores repetidos) y R7 (contraste de color) entran al puntaje o quedan como análisis secundario?
2. ¿Pesos 0.50 / 0.30 / 0.20?
3. ¿Exigir orden E-E-L-L o permitir mitades intercaladas (E-L-E-L u otras)?
4. ¿Bloques = grupos registrados (okr_group_id) o se permiten cortes libres dentro de grupos?
5. Además: ¿qué otras decisiones faltan para definir bien qué es un quipu "tipo Huánuco"?

## Qué está en juego
Puntaje: resultados/respuesta a la pregunta 35, coherencia etnohistórica 25, solución computacional 25, validación/documentación 15. Solo 10 llegan al pitch final; desempate por resultados y luego coherencia etnohistórica. Quedan ~36 horas (entrega dom 29 09:15). La firma se congela antes de mirar el corpus; cambiarla después es "forzar los datos". Una firma demasiado laxa encuentra coincidencias por azar (falla la pregunta 3); una demasiado estricta no encuentra nada en datos reales con faltantes y ruido.


## Respuestas de los asesores
### El Contrarian
**Fallo de fondo: la firma está calibrada sobre una interpretación, no sobre la fuente.** El Murra que ya tienen leído trae 150, 150, **10**, 200, 200, **20** en las cuerdas 3-8. La reconstrucción, en cambio, corta E2 en 3-6 y deja fuera los 10 y 20. Con los valores de Murra la mitad estatal queda en ~2030 y la local en ~1720, o sea d≈0.15. El N1 actual le quitaría puntos a la propia fuente. Los colores (KB, AB, W) los puso Rojas: el documento de 1549 no menciona ningún color.

**D1, R6/R7.** R7 sale del puntaje. Puntuar el contraste cromático es ajustarse a un invento moderno, y además la guía dice que no se asuma color = servicio. R6 va como análisis secundario: los 40×7 sí vienen de la fuente, pero los valores repetidos son demasiado comunes en cualquier quipu como para discriminar.

**D2, pesos.** Cualquier combinación 0.50/0.30/0.20 es arbitraria y el jurado la va a cuestionar. Mejor reemplazar la suma ponderada por **filtros + un puntaje**. Los filtros son estructurales: 4 grupos con ≥2 cuerdas, S1 y S2 aislados y valores disponibles. El puntaje sale solo de N1 y N3. N2 sobra, porque copiar 0.40/0.35/0.25 contradice que la pregunta pida el "género" y no una copia.

**D3, orden.** Exigir E-E-L-L. Como las mitades del corpus no tienen etiqueta, L-L-E-E ya queda cubierto sin agregar nada. Permitir mitades intercaladas multiplica los candidatos y regala falsos positivos, justo lo que hunde la pregunta 3.

**D4, bloques.** Grupos registrados, sin cortes libres. Que la frontera de E2 cambie entre Murra y Rojas muestra que los cortes son interpretables, y si los cortamos nosotros la búsqueda puede encontrar casi cualquier cosa. okr_group_id es un juicio ajeno e independiente, y eso es lo que lo hace defendible.

**Decisiones que faltan, y que matan el borrador si no se toman:**
1. **S1 y S2 están casi regalados.** "Dos cuerdas cualquiera después de G4 que sean ≈ iguales": en un quipu de 60 cuerdas eso aparece casi seguro. Hay que exigir que cada una sea un grupo de una sola cuerda, contiguas o en posición final.
2. **Sesgo por tamaño.** Tomar el máximo sobre miles de candidatos premia a los quipus grandes. El puntaje que se reporta tiene que ser el **percentil frente al propio quipu permutado, repitiendo toda la búsqueda**, no el puntaje crudo.
3. **Validación circular.** Que QU1001 dé ≥0.95 no prueba nada, porque la firma salió de él. Hay que agregar como control positivo **la versión Murra** del modelo, que debe superar el umbral, y como controles negativos modelos sintéticos.
4. **no_knots ≠ faltante.** Una cuerda presente sin nudos no es lo mismo que una rota o sin registro. Hay que decidir de antemano cómo se trata cada caso. Si no, "INCOMPLETO" se traga un tercio del corpus.
5. **Criterio de "menos de 5".** Si el 6.º no se distingue del 5.º, o si los quipus del top no superan su propio nulo, se responde "hay k < 5 significativos". Inflar la lista a cinco es exactamente forzar los datos.
6. **Fijar qué entra en total_value** y documentar que solo se usa el nivel 1.


### Primeros principios
**La pregunta de fondo no es "qué quipu se parece a QU1001". Es "qué rasgos de QU1001 no son invención de quien lo reconstruyó".** Hay tres capas mezcladas: el texto de 1549, la agrupación de Rojas y los colores de Rojas. El documento de 1549 no menciona ningún color. Y en la versión de Murra el bloque 3-8 incluye 10 y 20, las cuerdas 22-24 son 68/80/40 y el total da unos 3938 (unas 4000 casas, redondo). Las mitades 2000/1880 dependen de cómo agrupó Rojas. Si la firma premia esas proporciones exactas (N2), los colores (R7) y los grupos ilustrativos, lo que mide es el parecido con Rojas, no con el género.

**Qué queda en pie con las dos lecturas:**
- valores de magnitud censal (decenas a centenas) y redondos;
- muchos valores repetidos (40×n, 400-400, 150-150);
- pocos valores grandes al principio y una cola de valores chicos e iguales;
- un par final de valores grandes iguales (500/500);
- un total cercano a un número administrativo redondo.

**Las 4 decisiones:**

1. **R6 entra y sube de peso; R7 sale del puntaje.** La repetición es el rasgo más robusto de las dos lecturas. El color del modelo es moderno: compararse con él es compararse con una conjetura. R7 queda como análisis secundario, buscando repeticiones y contrastes como pide la guía.

2. **Pesos: 0.55 numérico / 0.45 estructural / 0 cromático.** Saco N2 o lo dejo con tolerancia muy amplia. Agrego un análisis de sensibilidad: si el top 5 cambia con ±0.1 en los pesos, la firma es frágil.

3. **Exigir E-E-L-L.** Si se permiten intercalados, se multiplican los candidatos, y con el máximo por quipu crecen las coincidencias por azar. Además S1/S2 ya están intercalados en el modelo. Lo demás va como exploratorio.

4. **Solo grupos registrados (okr_group_id).** Es la única segmentación que no hicimos nosotros. Con cortes libres casi cualquier secuencia se puede partir en dos mitades equilibradas, y eso hunde la pregunta 3.

**Decisiones que faltan:**
- **Filtro de género previo:** pasan solo quipus con mediana de valores entre unos 20 y 1000 y al menos 60 % de valores múltiplos de 10. Un quipu de valores 1-9 no es un censo de mano de obra, aunque tenga mitades.
- **Doble modelo de validación:** construir QU1001-Murra (los valores de la traducción inglesa) y exigir que también supere 0.85. Si no lo supera, la firma está sobreajustada a una sola lectura.
- **Nulo que repita la búsqueda:** el barajado tiene que tomar también el mejor candidato del quipu barajado. Los quipus grandes prueban más ventanas y si no se corrige ganan por tamaño. Reportar cuántos candidatos se probaron por ficha.
- **Total redondo** como indicador binario y secundario: el total de los seis bloques cerca de {1, 2, 4, 5}×10^k, a no más de 5 % de distancia.
- **INCOMPLETO con matiz:** con un tercio de cuerdas no_knots, una sola cuerda vacía descarta demasiado. Si falta una sola cuerda chica (menos del 5 % de su mitad), el candidato queda como "evaluable con reserva". Si falta más, queda incompleto.

**Resumen para el pitch:** "Nuestra firma usa solo lo que sobrevive a dos lecturas independientes de la fuente de 1549". Eso suma puntos en coherencia etnohistórica (25) y protege la pregunta 3.


### El Expansionista
**El mayor potencial que veo:** que la firma deje de ser "se parece a QU1001" y pase a ser un "detector del género tributario inca". Contamos con dos lecturas de la misma fuente, la de Rojas y la de Murra. Lo que se mantiene en las dos es el género. Lo que cambia entre ellas es interpretación. Eso vale para coherencia etnohistórica, que pesa 25, y les da a los jueces una razón para recordarnos.

**1. R6 y R7.** R6 entra al puntaje, pero ampliado a "aritmética de servicio": valores repetidos y valores redondos (múltiplos de 10/20/40, unidades de hogares). Las dos lecturas de 1549 coinciden en ese rasgo y los valores exactos no los usamos. R7 queda fuera de la suma, pero cada quipu del top 5 lleva una "ficha de evidencia" de color: si hay contraste entre mitades, si comparten un color base y si aparecen series de tres. La pregunta 2 pide literalmente "qué evidencias", y el color se defiende mejor como evidencia narrativa que como puntos.

**2. Pesos.** Propongo cambiar la suma ponderada por una escalera de niveles, más una nota dentro de cada nivel. Nivel A: mitades equilibradas con 3+3 bloques. Nivel B: par final constante (S1≈S2). Nivel C: aritmética de servicio. Se ordena primero por nivel y después por puntaje, con 0.60/0.25/0.15 solo como desempate. Así comparar el 5.º con el 6.º se reduce a una frase: "el 6.º no alcanza el nivel B".

**3. Orden.** Permitir E-L-E-L, pero como variante enumerada y congelada, no libre. Cada resultado lleva la disposición que usó. Si aparece un intercalado de buena calidad, el hallazgo es "el género existe con otra disposición", y eso es un resultado más fuerte que una copia del modelo.

**4. Bloques.** Base: grupos registrados. Permitir fusionar grupos contiguos (hasta 2), y no cortar dentro de un grupo. El 21 % de los grupos son de una sola cuerda y la forma de agrupar de cada arqueólogo no es una verdad inca. Los cortes libres sí dan demasiada libertad. El test de permutaciones absorbe la libertad extra si se aplica el mismo buscador.

**5. Lo que falta decidir:**
- **Segundo control positivo:** construir QU1001-Murra (620 en 7-12, cuerdas desplazadas) y exigir que también supere el umbral. Si la firma solo reconoce la lectura de Rojas, es una huella de esa reconstrucción y no la firma del género.
- **Posición terminal:** decidir si S1 y S2 tienen que ser las últimas cuerdas (o estar a k de ellas) y cuántas cuerdas fuera de suma se toleran entre G4 y S1.
- **"Candidatos a reestudio":** de los quipus INCOMPLETOS, calcular qué intervalo de valores faltantes los llevaría al top 5. Es un entregable que probablemente nadie más tenga y respeta la regla de que vacío ≠ 0.
- **Firma como módulo parametrizable:** un archivo de configuración con bloques, orden y tolerancias. Si el jurado pide en vivo "cambie el orden" o "pruebe 4 categorías", se hace en 30 segundos. Lo mismo deja las preguntas 1 y 3 resueltas con el mismo motor.


### El Outsider
Lo primero: un jurado que no conoce el proyecto no va a entender "N1–N4, S1–S2, C1–C2, pesos 0.50/0.30/0.20" en un pitch de 5 minutos. Ocho subpuntajes con pesos sin justificar parecen una caja negra, aunque el código sea transparente. Si no se puede decir en una frase qué es un "quipu tipo Huánuco", la firma todavía no está definida. Mi propuesta de frase: **"seis bloques de cuerdas registradas por el arqueólogo, en dos mitades de tres, que suman casi lo mismo, y cada mitad decrece de mayor a menor."** Es lo que dijo el propio Alejo Rojas ("3+3 categorías") y el jurado la reconoce al instante.

**1. R6 y R7: fuera del puntaje.** La guía advierte que no hay que asumir que color = servicio. Si se meten en el puntaje, hay que defender en vivo por qué KB "debe" ser estatal. Que queden como evidencia descriptiva del top 5 ("además, 3 de 5 muestran contraste de color"), no como criterio.

**2. Pesos: sacarlos.** Cualquier número tipo 0.50/0.30/0.20 lleva a que alguien pregunte "¿por qué no 0.40?", y no hay respuesta. Mejor usar filtros duros que se aprueban o no (estructura 3+3, completo, ≥2 cuerdas por bloque) y ordenar por un solo número: el desequilibrio entre mitades. A eso sumaría como mucho la distancia de proporciones, con peso igual. Así el 5.º contra el 6.º se explica con una sola cifra.

**3. Orden: exigir E-E-L-L + E-L.** Es el modelo. Aceptar órdenes intercalados multiplica los candidatos por quipu, infla las coincidencias por azar y suena a "buscamos hasta que calzara". Los intercalados pueden ir en un anexo.

**4. Solo grupos registrados.** Así el argumento es "los cortes los hizo el arqueólogo, no nosotros", que es el más fuerte posible frente a la acusación de forzar los datos. Con cortes libres, casi cualquier secuencia larga se puede partir en mitades iguales.

**Decisiones que faltan:**
- **El "mejor candidato por quipu" sesga a favor de los quipus grandes.** Uno de 1650 cuerdas tiene miles de ventanas y alguna va a calzar. La permutación tiene que repetir la búsqueda completa del máximo, y hay que reportar cuántos candidatos evaluó cada ficha.
- **Los faltantes vacían el ranking.** Con 1/3 de cuerdas sin nudos, la regla "una sola cuerda vacía = INCOMPLETO" puede dejar casi nada. Hay que fijar antes un umbral explícito (por ejemplo ≤1 cuerda vacía por bloque, tratada como desconocida y no como 0) y probar cómo cambia el ranking con ese umbral.
- **El bloque "fuera de suma" (22-24).** ¿Se exige un hueco entre G4 y S1, o no? Hay que decidirlo ya.
- **¿Importa la escala absoluta (≈4000, las cuatro waranqas)?** Declarar que no y explicar por qué.
- **Valores dudosos.** Si la traducción de Murra da 620, conviene que la firma use proporciones y orden, y no los valores 800 o 580 exactos. Y conviene mostrar que QU1001 sigue quedando 1.º con la versión 620.


### El Ejecutor
**Posición de El Ejecutor: menos perillas, congelar en una hora.**

**1. R6 y R7: fuera del puntaje.** Van como columnas descriptivas en la tabla del top 5 ("repite valores: sí/no", "KB/AB separados: sí/no"). Cada rasgo puntuado es un módulo que el jurado puede pedir modificar en vivo. Además, para R7 no hay cómo validar el peso: las bases dicen que no hay que asumir que color = servicio. Si los dejan como evidencia que sustenta la selección, igual suman en coherencia etnohistórica sin contaminar el ranking.

**2. Pesos: elimínenlos.** Si sacan R6 y R7, la pregunta desaparece. Puntaje = promedio de N1 a N4, y S1 (≥2 cuerdas por grupo) pasa a ser un filtro de entrada, no un término del puntaje. Unos pesos 0.50/0.30/0.20 no se pueden justificar en 36 horas, y "¿por qué 0.30?" es una pregunta que no tienen cómo responder.

**3. Solo E-E-L-L.** Si admiten intercaladas, se multiplican los candidatos, sube el azar y empeora la pregunta 3. Además hay que escribir más código y explicarlo. Las intercaladas quedan como corrida secundaria si sobra tiempo.

**4. Solo grupos registrados.** Los cortes libres hacen crecer la búsqueda de forma combinatoria, las permutaciones se vuelven lentas y es exactamente "forzar los datos". El grupo registrado lo marcó el arqueólogo y no lo decidimos nosotros, y eso se defiende solo.

**Decisiones que faltan (las más urgentes):**

- **Acotar S1 y S2.** "Dos cuerdas cualquiera después de G4" en un quipu de 1650 cuerdas es una lotería. Propuesta: S1 y S2 tienen que ser grupos de una sola cuerda (como la 25 y la 26) y estar dentro de los 3 grupos siguientes a G4.
- **Faltantes y riesgo de top 5 vacío.** Un tercio de las colgantes no tiene nudos, así que la regla actual puede dejar casi todo como INCOMPLETO. Congelen ahora una regla de respaldo: si menos de 5 candidatos completos pasan el umbral, el top 5 se llena con los mejores completos, se marca "bajo umbral" y los incompletos van en su propia lista. Si deciden esto después de mirar, es trampa.
- **Umbral explícito** para la pregunta 1, por ejemplo Total ≥ 0.70, fijado contra QU1001 barajado (percentil 95 de las mezclas).
- **El nulo tiene que repetir la búsqueda.** Las permutaciones deben tomar el máximo sobre todos los candidatos del quipu, igual que el detector. Si no, el p-valor sale inflado.
- **Desempate** entre el 5.º y el 6.º: primero N1, después el número de cuerdas con valor.

**Próxima hora:** reescribir firma.md como v1 con esto (20 min), hacer el puntaje sobre QU1001 con la prueba de que da ≥0.95 (30 min) y correr las 1000 mezclas (10 min). Recién ahí se congela y se abre el corpus.


## Revisión cruzada
Mapeo: A=Ejecutor, B=Contrarian, C=Expansionista, D=Outsider, E=Primeros principios

### Revisión 1
**1. La más sólida es B.** Es la única que pone un número a la amenaza de fondo: con los valores de Murra la propia fuente da d≈0.15, así que el N1 actual la castigaría. También desarma la validación circular (QU1001 ≥0.95 no prueba nada) y propone controles positivos (Murra) y negativos (sintéticos). Pide reportar el percentil frente al nulo del propio quipu, separa no_knots de faltante y deja responder "k < 5" en vez de inflar la lista. E coincide en el diagnóstico, pero mantiene pesos arbitrarios (0.55/0.45).

**2. El punto ciego mayor lo tiene C.** Fusionar grupos, permitir órdenes intercalados y sumar niveles amplía la búsqueda justo cuando la pregunta 3 castiga la laxitud. Confía en que la permutación "absorba" esa libertad, pero no ve el sesgo por tamaño que A, B, D y E sí señalan. Además, la "aritmética de servicio" (múltiplos de 10/20/40) es común en casi cualquier quipu y discrimina poco.

**3. Lo que nadie vio:**
- **Qué se baraja en el nulo.** Hay que fijar si la mezcla conserva el tamaño de los grupos y la posición de las cuerdas sin valor. Si no, el p-valor no es comparable.
- **Comparaciones múltiples.** Con unos 587 quipus, varios p<0.05 salen por azar. Hace falta una corrección tipo FDR.
- **Contexto arqueológico como evidencia.** Procedencia, época inca y si el sitio era administrativo (Incahuasi, por ejemplo). La pregunta 2 pide evidencias, no solo puntaje.


### Revisión 2
**1. La más fuerte: B.** Es la única que calcula el problema en vez de solo nombrarlo: con los valores de Murra, la propia fuente queda en d≈0.15 y el N1 actual la castigaría. A partir de ahí saca consecuencias concretas: la validación con QU1001 es circular, hay que usar Murra como control positivo y sintéticos como negativos, no_knots no es lo mismo que una cuerda faltante, hay sesgo por tamaño (se corrige con un percentil contra el nulo del propio quipu) y, si no hay cinco, se responde "k<5 significativos" sin inflar la lista. E coincide en buena parte, pero propone pesos nuevos (0.55/0.45) que tampoco puede justificar.

**2. El mayor punto ciego: C.** Admite intercalados y la fusión de grupos, y supone que "la permutación absorbe la libertad extra". No la absorbe. Cada grado de libertad que se suma infla los máximos del nulo y baja la potencia, y la pregunta 3 se vuelve más difícil de ganar. Además propone una escalera de niveles, fichas de evidencia, "candidatos a reestudio" y un módulo parametrizable, todo con 36 horas por delante y sin priorizar.

**3. Lo que omitieron las cinco:**
- **Comparaciones múltiples.** Con unos 587 tests, alrededor de 29 quipus darían p<0.05 por puro azar. Falta corregir con FDR (Benjamini-Hochberg).
- **Sesgo de procedencia.** Nadie propone revisar que el top 5 no lo acapare un solo sitio (Pachacamac aporta 90 fichas) o una sola convención de registro de okr_group_id.
- **Prueba de que la firma se congeló antes de mirar.** Conviene publicar firma.md con un commit o un hash fechado antes de abrir el corpus, para que el congelamiento se pueda verificar.


### Revisión 3
**1. La más fuerte es B.** Es la única que muestra con un número que el borrador falla con su propia fuente. Con los valores de Murra, d≈0.15, así que N1 penaliza al documento de 1549. También separa no_knots de faltante (si no, INCOMPLETO se traga un tercio del corpus), pide reportar el percentil frente al nulo del propio quipu para corregir el sesgo por tamaño, y acepta responder "k < 5 significativos" en vez de inflar la lista. E se le acerca, pero su filtro de género (mediana entre 20 y 1000, 60 % de múltiplos de 10) es otro umbral inventado.

**2. El punto ciego más grande es el de C.** Suma grados de libertad: fusionar grupos, variantes E-L-E-L y "valores redondos" en el puntaje, que aparecen en casi cualquier quipu. Así justo debilita la pregunta 3. Confía en que la permutación "absorbe" esa libertad, pero no mide cuánto cuesta en 36 horas ni cuánta potencia se pierde.

**3. Lo que omitieron las cinco:**
- **Comparaciones múltiples.** Elegir un top 5 entre unas 320 fichas evaluables exige corregir los p-valores por quipu (FDR o Bonferroni). Si no, cinco "significativos" salen por puro azar.
- **Un control positivo arqueológico real.** Todas validan contra QU1001 o versiones sintéticas. Ninguna propone un quipu del corpus con estructura administrativa ya publicada (por ejemplo, Puruchuco o Incahuasi en la literatura) que la firma deba encontrar.
- **Fiabilidad de okr_group_id.** Todas lo defienden como un juicio independiente, pero no revisan si los distintos arqueólogos agruparon con criterios homogéneos.


### Revisión 4
**1. La más fuerte: B.** Es la única que cuantifica el problema de fondo. Con los valores de Murra, d≈0.15, así que N1 le quitaría puntos a la propia fuente de 1549. De ahí saca consecuencias que se pueden ejecutar: QU1001 como validación es circular, hace falta Murra como control positivo y modelos sintéticos como negativos, y el puntaje debe ser el percentil contra el nulo propio de cada quipu para corregir el sesgo por tamaño. Además separa no_knots de faltante y acepta responder "k < 5 significativos" en vez de inflar la lista. E es casi igual de sólida, pero sigue usando pesos arbitrarios (0.55/0.45).

**2. Mayor punto ciego: A.** Nunca cuestiona que el modelo sea la interpretación de Rojas: mantiene N2, que son las proporciones exactas de esa reconstrucción, y no menciona a Murra. Además, su regla de respaldo de completar el top 5 con candidatos "bajo umbral" contradice "no fuerces los datos". C también es débil: fusionar grupos y aceptar E-L-E-L abre grados de libertad que la permutación no compensa del todo.

**3. Lo que nadie vio:**
- **Comparaciones múltiples.** Con unos 587 p-valores, cerca de 29 saldrán bajo 0.05 por puro azar. Sin corrección (FDR o Bonferroni) la pregunta 3 cae.
- **Congelamiento verificable.** La firma debería quedar en un commit con hash y hora antes de abrir el corpus, para que el jurado pueda comprobar que no se ajustó después de mirar.


### Revisión 5
**1. La más sólida es B.** Es la única que cuantifica el fallo de fondo: con los valores de Murra, la propia fuente de 1549 da d≈0.15, así que N1 le quitaría puntos al modelo original. También detecta que validar solo con QU1001 es circular, separa no_knots de faltante y corrige el sesgo por tamaño con un percentil contra el nulo que repite la búsqueda. Además deja abierta la respuesta honesta "hay k<5 significativos". E dice casi lo mismo, pero con menos rigor numérico.

**2. El mayor punto ciego es el de A.** Nunca cuestiona que el modelo es una interpretación de Rojas: ignora la lectura de Murra y valida solo contra QU1001, que es circular. Además propone rellenar el top 5 con candidatos "bajo umbral", y eso es justo forzar los datos. C le sigue de cerca: fusionar grupos y admitir E-L-E-L agrega libertad, y que el test de permutaciones lo compense no compensa la pérdida de potencia.

**3. Lo que se les pasó a las cinco:**
- **Comparaciones múltiples.** Con unas 587 fichas, unas cuantas saldrán con p<0.05 por puro azar. Hay que corregir con FDR, por ejemplo Benjamini-Hochberg.
- **okr_group_id no es homogéneo.** Cada arqueólogo y cada museo agrupó con su propio criterio. Ninguna propone contrastar los grupos con group_spacing_cm ni revisar si el top 5 se concentra en un solo registrador o procedencia.
- **Evidencia aritmética interna.** Ninguna usa las relaciones de suma entre cuerdas (subsidiarias, cuerdas de suma) como prueba independiente de que el quipu es contable.


## Síntesis del presidente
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
