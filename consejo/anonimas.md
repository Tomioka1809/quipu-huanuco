# Respuestas anonimizadas

## Response A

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

## Response B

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

## Response C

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

## Response D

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

## Response E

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
