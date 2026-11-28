**1. La más sólida es B.** Es la única que cuantifica el fallo de fondo: con los valores de Murra, la propia fuente de 1549 da d≈0.15, así que N1 le quitaría puntos al modelo original. También detecta que validar solo con QU1001 es circular, separa no_knots de faltante y corrige el sesgo por tamaño con un percentil contra el nulo que repite la búsqueda. Además deja abierta la respuesta honesta "hay k<5 significativos". E dice casi lo mismo, pero con menos rigor numérico.

**2. El mayor punto ciego es el de A.** Nunca cuestiona que el modelo es una interpretación de Rojas: ignora la lectura de Murra y valida solo contra QU1001, que es circular. Además propone rellenar el top 5 con candidatos "bajo umbral", y eso es justo forzar los datos. C le sigue de cerca: fusionar grupos y admitir E-L-E-L agrega libertad, y que el test de permutaciones lo compense no compensa la pérdida de potencia.

**3. Lo que se les pasó a las cinco:**
- **Comparaciones múltiples.** Con unas 587 fichas, unas cuantas saldrán con p<0.05 por puro azar. Hay que corregir con FDR, por ejemplo Benjamini-Hochberg.
- **okr_group_id no es homogéneo.** Cada arqueólogo y cada museo agrupó con su propio criterio. Ninguna propone contrastar los grupos con group_spacing_cm ni revisar si el top 5 se concentra en un solo registrador o procedencia.
- **Evidencia aritmética interna.** Ninguna usa las relaciones de suma entre cuerdas (subsidiarias, cuerdas de suma) como prueba independiente de que el quipu es contable.
