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

## Lámina 5 · Resultado 2: la forma flexible sí aparece, pero... (60 s)
- v2 (grilla de 9 variantes, congelada después de ver la v1, búsqueda corregida): 89 fichas pasan alguna variante.
  N2@0.10: 31 frente a 11.9 esperadas (p < 0.0001).
- **Autocrítica:** la mayoría (52 de 89) son grupos **paralelos**, como los quipus pareados de doble control de
  Inkawasi (Urton y Chu): otro tipo de registro. Con un nulo que conserva los grupos, el exceso se reduce a [E1].
- Una segunda opinión independiente (similitud de rasgos) **no** corrobora la firma (p = 0.86).

## Lámina 6 · Los 5 candidatos (60 s)
- [Tabla final: ficha, procedencia, variante, p (cuerdas), p (grupos), clase de mitades]
- Mostrar 5.º contra 6.º.
- Cada uno con su ficha de evidencia: cuerdas, valores, colores, anclaje, museo, imagen.

## Lámina 7 · Qué significa (30 s)
- Respuesta honesta: el arreglo **estricto** de Huánuco no tiene análogos en el corpus. El **núcleo** (dos mitades
  equilibradas y decrecientes) sí aparece más de lo esperado, pero en su mayoría como registro repetido.
- Candidatos con mitades distintas (como Huánuco) que resisten el nulo de grupos: [lista E1 + E2].
- Límites: no hay control arqueológico real; el modelo es una reconstrucción; procedencias concentradas.

## Lámina 8 · Transparencia (20 s)
- Repo público con tags, bitácora, consejo de 5 agentes, exploratorios rotulados y declaración de IA.
- Preguntas abiertas para Rojas: agrupación física de 22-26; edición del documento (620 contra 800).
