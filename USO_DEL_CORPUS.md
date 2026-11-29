# Uso del corpus

> Entregable exigido por las bases: qué quipus usamos, cómo los filtramos y qué evidencia obtuvimos.

## Fuentes de datos

| Fuente | Versión | Para qué |
|---|---|---|
| Open Quipu **Medium** | repo `open-quipu/quipus`, commit `00f56d7`; checksums 46 de 46 verificados | Todo el análisis: valores, colores, orden y grupos de las cuerdas |
| Open Quipu **Large** | mismo commit | Solo auditoría física (X17, X20): cuerdas rotas o cortadas, dirección de nudos, notas del catálogo |
| **QU1001** (modelo de Huánuco) | archivos oficiales de hackatonquipu.com/recursos/huanuco | Firma de referencia y controles positivos |
| Lectura de Murra (1549) | traducción publicada en World History Commons | Segunda lectura del modelo, para validar |

Los datos no se redistribuyen (§8 de las bases): `datos/` y la demo generada están en `.gitignore`. No usamos datos
de otras propuestas públicas; de sus repos solo leímos los README.

## Unidad de análisis y filtros

- **Ficha** = un registro de un quipu (`quipu_id`, `record_index`). Medium tiene 600 quipus; **587 fichas** tienen
  cuerdas de nivel 1.
- **Cuerdas:** solo las colgantes de **nivel 1**, en el orden registrado, como en el modelo. Las subsidiarias no
  entran en las sumas.
- **Vacío ≠ 0:** un candidato con alguna cuerda sin valor no es completo y no entra al ranking.
- **Evaluables para las firmas con grupos** (v1, v2, embudo, v3): ≥ 4 grupos registrados y ≥ 10 cuerdas.
  Son **398**. Las 189 restantes quedan fuera con su motivo en `resultados/fichas.csv`:

  | Motivo | Fichas |
  |---|---|
  | Menos de 4 grupos | 98 |
  | Menos de 4 grupos y menos de 10 cuerdas | 81 |
  | Menos de 10 cuerdas | 10 |

- **Búsqueda sin grupos (X21, rama experimental):** amplía a las **496** fichas con ≥ 10 cuerdas, incluidas las 98
  con menos de 4 grupos que las firmas anteriores no podían evaluar.
- **Sin muestreo:** se evalúan todas las fichas que cumplen los filtros. Cada ficha tiene su propio nulo de
  permutaciones, con semilla fija.

## Evidencia obtenida

| Etapa | Resultado | Archivo |
|---|---|---|
| Firma v1 (estricta, congelada) | 0 de 398 fichas (0.34 esperadas por azar) | `resultados/corpus.json` |
| Firma v2 (9 variantes, congelada) | 89 fichas con la forma flexible; la mayoría son mitades copiadas | `resultados_v2/` |
| Embudo (v2 + mitades no copiadas + nulo de grupos) | 50 con mitades distintas; 6 con p ≤ 0.05 | `exploratorio/e4b_resultados/` |
| Firma v3-forma (seis categorías) | 112 fichas con candidato; 6 con p ≤ 0.05 (5.6 esperadas) | `resultados_v3/` |
| **Detector integrado (respuesta)** | 113 fichas con candidato en alguna lente; 5 con p ≤ 0.05 (5.7 esperadas) | `exploratorio/x23_resultados/` |
| **Top 5** | QU0271, QU0485, QU0155, QU0501, QU0411 (6.º QU0054) | `RESPUESTA.md` |
| Fichas visuales | Cada candidato dibujado debajo de Huánuco | `resultados_v3/fichas/`, demo |
| Evidencia por candidato (X24) | Lente, p, especificidad, auditoría física, consenso, alineamiento y color relativo | `exploratorio/x24_resultados/` |
| Especificidad (X16) | QU0100, QU0054 y QU0501 calzan con el modelo real mejor que con casi todos sus 179 reordenamientos | `exploratorio/x16_resultados/` |
| Auditoría en Large (X17) | 16 % de las cuerdas del corpus están rotas o cortadas; QU0501 tiene 6 de 23 en sus bloques | `exploratorio/x17_resultados/` |
| Datos limpios (X20) | Sin cuerdas superiores y con las rotas como "sin valor", el top 5 cambia: el ranking depende del estado físico | `exploratorio/x20_resultados/` |
| Color relativo (X22) | La lógica de color del modelo es distintiva (p = 0.0005), pero ningún candidato la reproduce | `exploratorio/x22_resultados/` |
| Exceso a nivel corpus (pregunta 3) | Ningún método supera al azar: v3 6 frente a 5.6; embudo con nulo de grupos p = 0.19; alineamiento E6b p = 0.90 | `RESULTADOS.md`, `RESULTADOS_V3.md` |
| Potencia (X13, X14, A3, X23) | Con quipus tipo Huánuco plantados, el detector integrado detecta 93-100 % (perfil de Rojas, lectura de Murra y reparto alterado), con 1.7 % de falsos positivos | `exploratorio/x23_resultados/validacion.json` |

## Qué no hicimos con el corpus

- No usamos el color absoluto para puntuar (ver `ETNOHISTORIA.md`, "tu blanco es mi marrón").
- No ajustamos la firma mirando qué quipus salían arriba: cada cambio está pre-registrado o declarado como
  posterior en `firma_v3.md`, `exploratorio/README.md` y `BITACORA.md`.
