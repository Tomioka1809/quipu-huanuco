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
