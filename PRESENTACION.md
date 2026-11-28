# Guion del pitch (5 min) y de las láminas

> Borrador generado durante el trabajo autónomo del 28-nov. Los números salen de `resultados/`,
> `resultados_v2/` y `exploratorio/`. Revisar y adaptar con el equipo.

## Lámina 1 · Pregunta (20 s)
- Pregunta 2: ¿qué 5 quipus del corpus representan mejor el género del modelo de Huánuco, y con qué evidencia?
- Secundarias: 1 (compatibles) y 3 (no es coincidencia).

## Lámina 2 · El modelo y qué tomamos de él (40 s)
- Dibujo de QU1001 (demo, sección 1): dos mitades de tres categorías, estatal 2000 / local 1880, totales 500 / 500.
- **Leímos la fuente:** la traducción de Murra del documento de 1549 da 620, no 800 → la reconstrucción es una interpretación.
- Por eso la firma usa **forma, no valores**, y la validamos contra **dos lecturas** (Rojas y Murra).
- Frase: *"Un quipu tipo Huánuco tiene dos grupos consecutivos, registrados por el arqueólogo, seguidos de dos cuerdas
  sueltas casi iguales. Forman dos mitades de tres categorías, con sumas parecidas, y cada mitad decrece."*

## Lámina 3 · Método: congelar antes de mirar (40 s)
- Firma escrita y **congelada con un tag de git antes de abrir el corpus** (v1: `firma-v1`; v2: `firma-v2`).
- Validación: modelo de Rojas p = 0.002, lectura de Murra p = 0.018, controles negativos que fallan como deben.
- Test de permutaciones que **repite toda la búsqueda** (corrige el sesgo por tamaño y por haber buscado).

## Lámina 4 · Resultado 1: la forma estricta no aparece (30 s)
- **v1: 0 de 398 fichas evaluables.** Esperado por azar: 0.34.
- Causa: solo 85 fichas tienen siquiera dos grupos sueltos de una cuerda contiguos (los "totales").
- Las 2 fichas con una cuerda sin nudos no pasarían con ningún valor → sin candidatos a reestudio.

## Lámina 5 · Resultado 2: la forma flexible aparece, pero no es Huánuco (60 s)
- v2 (grilla de 9 variantes, congelada después de ver la v1, búsqueda corregida): 89 fichas.
  N2@0.10: 31 frente a 11.9 esperadas (p < 0.0001).
- **Autocrítica 1:** 52 de 89 son grupos **paralelos**, como los quipus pareados de doble control de Inkawasi
  (Urton y Chu). Incahuasi está sobrerrepresentada (48 % de sus fichas pasan; base 22 %).
- **Autocrítica 2:** si exigimos mitades no paralelas (como en Huánuco) y usamos un nulo que conserva los grupos,
  **el exceso desaparece** (p global 0.19).
- Una segunda opinión independiente (similitud de rasgos) tampoco corrobora la firma (p = 0.86).

## Lámina 6 · Respuesta a la pregunta 3 (30 s)
- Lo que es **regular y no casual**: grupos consecutivos paralelos (registros repetidos o pareados).
- Lo que **no** pudimos distinguir del azar: el arreglo específico de Huánuco más allá de la composición de los grupos.
- "No forzamos los datos": definimos, congelamos, corrimos y reportamos aunque el resultado no nos favorezca.

## Lámina 7 · Los 5 candidatos: el embudo (60 s)
- Embudo dibujado: **398** fichas → **89** tienen la forma → **50** con mitades que no son copias → ordenadas por p
  → **5**.
- p, en una frase: *"de 1000 veces que desordenamos los grupos del propio quipu, cuántas quedan igual de
  parecidas a Huánuco. Mientras más bajo, menos probable es que sea casualidad."*
- Resultado: QU0485 Incahuasi (0.009), QU0392 Ica (0.042), QU0431 Pachacamac (0.043), QU0501 Incahuasi (0.049),
  **QU0231 Leymebamba** (0.049). 6.º: QU0089 (0.050), por una permutación de diferencia.
- Decirlo en voz alta: el filtro "mitades que no son copias" lo agregamos **después** de ver que la firma recuperaba
  grupos paralelos.
- Frase: *"Elegimos los 5 quipus que tienen la forma de Huánuco, cuyas mitades no son copias, y cuya forma es la
  menos explicable por el azar."*
- Robustez, en una línea:
  - no son la fórmula de almacén de Inkawasi;
  - sus totales no son cuerdas suma;
  - el resultado no depende de un sitio ni de un catalogador;
  - **QU0231 aparece también por valores y por vecinos globales.**
- Destacado cualitativo: **QU0244 Leymebamba (UR015)**, con totales **500 / 500**, valores en centenas y anclaje
  verso. La colección de la Laguna de los Cóndores incluye un censo de tributarios (UR6, Urton 2001).
- Ninguno sobrevive a BH: son **candidatos para un arqueólogo**, con su ficha de evidencia, no hallazgos confirmados.

## Lámina 8 · Transparencia (20 s)
- Repo con tags `firma-v1` y `firma-v2`, bitácora (incluido un bug que encontramos y corregimos),
  consejo de 5 agentes, exploratorios rotulados y declaración de IA.
- Preguntas abiertas para Rojas: agrupación física de 22-26; edición del documento (620 contra 800).
