# Resultados de la rama `prueba-ab` (28-nov)

> Bloques A (validación) y B (etnohistoria y comparación). Pre-registro en `exploratorio/README.md` (commit
> 87be9af). Nada de esto está en `main` hasta que el equipo lo apruebe.

## Resumen

| ID | Pregunta | Resultado | Qué cambia |
|---|---|---|---|
| **A1** | ¿El top 5 se mantiene con 10 000 permutaciones? | QU0485 (0.0074), QU0392 (0.0446), QU0431 (0.0477), **QU0244 (0.0507)**, QU0501 (0.0514). QU0231 pasa al 6.º (0.0584). Del 4.º al 8.º la diferencia es menor que 3 errores estándar (± 0.002) | Por la regla pre-registrada, el top 5 pasa a ser el de 10 000: **entra QU0244 y sale QU0231**. El 5.º puesto es incierto |
| **A2** | ¿Qué tan estable es el top 5 con 10 semillas? | QU0485 10/10 · QU0392 9/10 · **QU0244 9/10** · QU0431 8/10 · QU0231 4/10 · QU0089 4/10 · QU0445 3/10 · QU0501 1/10 | **Núcleo estable de 4**: QU0485, QU0392, QU0244 y QU0431 |
| **A3** | Potencia justa con proporciones distintas a Huánuco: ¿embudo o v3? | Embudo 93 / 90 / 88 % frente a v3 83 / 77 / 82 % (σ 0 / 0.10 / 0.20). Falsos positivos 0 % frente a 1.7 % | **Lectura pre-registrada: el embudo es igual o más general.** Argumento con datos para mantenerlo como respuesta oficial |
| **A4** | ¿El top 5 depende de los umbrales? | Solapamiento con el oficial: 3 (0.8 / 4, otra semilla), 2 (similitud 0.7), 1 (similitud 0.9), 3 (mínimo 5). El mínimo 3 es idéntico al mínimo 4, porque F3 exige bloques de ≥ 2. QU0244 aparece en 3 de 4 configuraciones | **El top 5 es sensible al umbral de paralelismo**, que es lo que define qué es una copia. QU0485, QU0392 y QU0431 tienen similitud entre 0.74 y 0.76, cerca del umbral. Lo más robusto es QU0244 |
| **A5** | ¿Y si el quipu del género se registró con otra agrupación? | Igual que el modelo: 100 / 100 / 92 %. Cuerdas 22-26 juntas: **55 / 38 / 40 %**. Mitades partidas en sus categorías: **5 / 0 / 5 %** | **Límite principal, ahora medido:** el embudo y la v3 dependen de que cada mitad esté registrada como un solo grupo. "Si existieran, los veríamos" vale solo para quipus registrados con una agrupación como la del modelo |
| **B1** | ¿QU0244 tiene el resumen interno que reporta una propuesta pública? | Grupo 6 = 2018 = cuerda #57; grupo 8 = 220 = #60 (exactos); grupo 7 = 2761 frente a #58 + #59 = 2763 | Confirmado. Se cita a una propuesta pública (H-005) |
| **B2** | ¿Qué dicen nuestros detectores de los candidatos de otras propuestas públicas? | Solo 3 de 15 tienen mitades distintas, todos con p de 0.58 a 0.88. De la v3, QU0271 no pasa la forma de la v2 | Miden otro "género" (contabilidad interna, proporciones). Descriptivo |

## Candidatos con apoyo en varias pruebas

| Quipu | A1 (top 5 con 10 000) | A2 (de 10) | A4 (de 4) | E6 (puesto) | Otros |
|---|---|---|---|---|---|
| **QU0244** Leymebamba | 4.º | 9 | 3 | — | Totales 500 / 500; resumen interno (B1) |
| **QU0485** Incahuasi | 1.º | 10 | 2 | 195 | X12: sumas 195 / 195 |
| **QU0392** Ica | 2.º | 9 | 2 | 64 | |
| **QU0431** Pachacamac | 3.º | 8 | 2 | 107 | |
| QU0501 Incahuasi | 5.º | 1 | 2 | 245 | También en el top 5 de la v3 |
| QU0231 Leymebamba | 6.º | 4 | 1 | **14** | X10 (valores del orden del modelo), E3b (9.º) |

## Recomendación para `main`

1. **Top 5 oficial:** QU0485, QU0392, QU0431, QU0244 y un 5.º puesto incierto entre QU0501 y QU0231, con
   el orden de 10 000 permutaciones (A1). Se presenta como **núcleo estable de 4 + un 5.º en disputa**.
2. **Mantener el embudo** como respuesta oficial frente a la v3: la prueba de potencia justa (A3) lo favorece.
3. **Acotar la frase de potencia** con A5: "si existieran y estuvieran registrados con una agrupación como la
   del modelo, los veríamos".
4. **QU0244** pasa a ser el candidato más sólido (estable en A1, A2 y A4; totales 500 / 500; resumen interno,
   citando a una propuesta pública). QU0231 queda como 6.º con apoyo de métodos independientes (E6, X10, E3b).
