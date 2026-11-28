**1. La más fuerte: B.** Es la única que cuantifica el problema de fondo. Con los valores de Murra, d≈0.15, así que N1 le quitaría puntos a la propia fuente de 1549. De ahí saca consecuencias que se pueden ejecutar: QU1001 como validación es circular, hace falta Murra como control positivo y modelos sintéticos como negativos, y el puntaje debe ser el percentil contra el nulo propio de cada quipu para corregir el sesgo por tamaño. Además separa no_knots de faltante y acepta responder "k < 5 significativos" en vez de inflar la lista. E es casi igual de sólida, pero sigue usando pesos arbitrarios (0.55/0.45).

**2. Mayor punto ciego: A.** Nunca cuestiona que el modelo sea la interpretación de Rojas: mantiene N2, que son las proporciones exactas de esa reconstrucción, y no menciona a Murra. Además, su regla de respaldo de completar el top 5 con candidatos "bajo umbral" contradice "no fuerces los datos". C también es débil: fusionar grupos y aceptar E-L-E-L abre grados de libertad que la permutación no compensa del todo.

**3. Lo que nadie vio:**
- **Comparaciones múltiples.** Con unos 587 p-valores, cerca de 29 saldrán bajo 0.05 por puro azar. Sin corrección (FDR o Bonferroni) la pregunta 3 cae.
- **Congelamiento verificable.** La firma debería quedar en un commit con hash y hora antes de abrir el corpus, para que el jurado pueda comprobar que no se ajustó después de mirar.
