# Quipus tipo Huánuco: Hackatón Global del Quipu 2026

**Pregunta principal: nivel 2.** ¿Cuáles son los cinco quipus arqueológicos del corpus que mejor
representan el género del modelo etnohistórico y qué evidencias sustentan su selección?
Secundarias: nivel 1 (quipus compatibles) y nivel 3 (no es coincidencia).

> Estado: firma v1 **congelada** (tag `firma-v1`). El corpus se evalúa después del tag.

> **Solución integrada (firma v3, 28-nov):** combina este repo con la firma de invariantes del repo `pregunta2`.
> Cuadro comparativo, top 5 y validación en [`RESULTADOS_V3.md`](RESULTADOS_V3.md). Reproducir: `python scripts/correr_v3.py`
> y `python exploratorio/x14_inyeccion_v3.py --w=1.0` (con `PYTHONPATH=src`).

## Idea

Un **quipu tipo Huánuco** tiene dos grupos consecutivos de cuerdas, registrados por el arqueólogo,
seguidos de dos cuerdas sueltas casi iguales. Juntos forman dos mitades de tres categorías, con sumas
parecidas, y cada mitad decrece de mayor a menor. La definición completa, sus reglas y su justificación
etnohistórica están en [`firma.md`](firma.md). Las decisiones de diseño, con su porqué, están en [`consejo/`](consejo/).

## Reproducir

1. Descargar los datos oficiales (ver [`RECURSOS.md`](RECURSOS.md)) en `datos/`:
   - `datos/corpus/`: `git clone https://github.com/open-quipu/quipus` en el commit `00f56d7`
   - `datos/huanuco_QU1001/`: archivos de https://hackatonquipu.com/recursos/huanuco/
2. `uv sync`
3. `uv run pytest -s`: corre los controles de las firmas v1 y v2.
4. `uv run python scripts/correr_corpus.py` (v1) y `uv run python scripts/correr_corpus_v2.py` (v2).
5. `uv run python scripts/demo.py` y abrir `demo/index.html` (demo local; no se versiona porque contiene datos del corpus). El diagrama de flujo del análisis está en `diagramas/flujo.html`.
6. `uv run python scripts/verificar.py`: recalcula los números clave y los compara con los guardados (29 chequeos; `--rapido` omite el checksum y los nulos).

## Estructura

| Ruta | Qué es |
|---|---|
| `firma.md` | Definición congelable del criterio de parecido |
| `src/quipu_huanuco/cargar.py` | Lectura de fichas (corpus y modelo, versiones Rojas y Murra) |
| `src/quipu_huanuco/firma.py` | Detector: candidatos, filtros F1-F5, puntajes |
| `src/quipu_huanuco/nulo.py` | Test de permutaciones y Benjamini-Hochberg |
| `tests/` | Controles positivos y negativos |
| `consejo/` | Consejo de 5 agentes que definió la firma v1 |
| `firma_v2.md`, `src/quipu_huanuco/firma_v2.py` | Grilla de 9 variantes con búsqueda corregida |
| `scripts/` | Corridas (`correr_corpus*.py`), evidencia, reestudio, demo |
| `resultados/`, `resultados_v2/` | Resultados congelados v1 y v2 |
| `exploratorio/` | Análisis posteriores, rotulados (E1, E2, E3) |
| `BITACORA.md`, `FUENTES.md` | Decisiones en orden y fuentes verificadas |

## Uso del corpus

- **Fuente:** Open Quipu Medium (600 quipus, commit `00f56d7`). Solo cuerdas de nivel 1; cada registro KH es una ficha.
- **Fichas:** 587 con cuerdas de nivel 1. **398 evaluables** (≥ 4 grupos y ≥ 10 cuerdas); 189 no evaluables, con su
  motivo en `resultados/fichas.csv`.
- **Faltantes:** vacío ≠ 0. Solo entran al ranking los candidatos con todas sus cuerdas con valor.
- **Firma v1 (estricta, congelada):** 0 de 398 fichas. Esperado por azar: 0.34. Sin candidatos a reestudio (`resultados/reestudio.csv`).
- **Firma v2 (grilla de 9 variantes, congelada, posterior a la v1):** 89 fichas pasan al menos una variante. Exceso
  significativo frente al nulo de cuerdas (p corregido < 1e-4), pero gran parte se explica por grupos paralelos
  (exploratorios E1 y E2). Ver `resultados_v2/` y `exploratorio/`.
- **Evidencia por candidato:** `resultados_v2/evidencia_top6.md` (cuerdas, valores, colores, anclaje, museo, procedencia, imagen).

## Declaración de uso de IA

Requerida por las bases (§9).

- **Claude Code (Anthropic, modelo Claude Opus 5.5)**:
  - lectura y resumen de las bases y los recursos;
  - exploración de la estructura del corpus;
  - "consejo" de 5 agentes para discutir el diseño de la firma (carpeta `consejo/`);
  - redacción de `firma.md`;
  - escritura del código del detector y de los tests.
- Las decisiones de diseño las aprobó el equipo, que puede explicar cada módulo.

| Módulo | Qué hizo la IA | Qué decidió o revisó el equipo |
|---|---|---|
| `firma.md`, `firma_v2.md`, `firma_v3.md` | Redacción de las definiciones y pre-registros | Criterios, tolerancias y regla de selección |
| `src/quipu_huanuco/` (`cargar`, `firma`, `firma_v2`, `firma_v3`, `nulo`) | Código del detector y de los nulos | Revisión y controles con QU1001 |
| `tests/` | Controles positivos y negativos | Qué debe pasar antes de congelar |
| `exploratorio/` (E1-E6, X1-X18) | Código y redacción de cada experimento | Qué preguntar y cómo leer cada resultado |
| `scripts/` (corridas, demo, fichas, verificación) | Código | Ejecución y verificación (`verificar.py`) |
| Comparación con otros (Ronda 4) | Lectura de sus repos públicos y adaptación de sus ideas | Qué ideas adoptar |

## Datos

El dataset (Open Quipu, basado en Open Khipu Repository 2.1.0) y los materiales oficiales **no se
incluyen**, por las condiciones de uso de la hackatón (§8). Ver `RECURSOS.md`.

## Licencia

MIT
