# Quipus tipo Huánuco: Hackatón Global del Quipu 2026

**Pregunta principal: nivel 2.** ¿Cuáles son los cinco quipus arqueológicos del corpus que mejor
representan el género del modelo etnohistórico y qué evidencias sustentan su selección?
Secundarias: nivel 1 (quipus compatibles) y nivel 3 (no es coincidencia).

> Estado: en desarrollo. Firma v1 escrita, controles en curso. **El corpus todavía no se ha evaluado.**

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
3. `uv run pytest -s`: corre los controles de la firma (modelo de Rojas, lectura de Murra, negativos).

## Estructura

| Ruta | Qué es |
|---|---|
| `firma.md` | Definición congelable del criterio de parecido |
| `src/quipu_huanuco/cargar.py` | Lectura de fichas (corpus y modelo, versiones Rojas y Murra) |
| `src/quipu_huanuco/firma.py` | Detector: candidatos, filtros F1-F5, puntajes |
| `src/quipu_huanuco/nulo.py` | Test de permutaciones y Benjamini-Hochberg |
| `tests/` | Controles positivos y negativos |
| `consejo/` | Consejo de 5 agentes que definió la firma v1 |

## Uso del corpus

*Pendiente*: qué fichas se evaluaron, cuáles no y por qué, y qué evidencia se obtuvo.

## Declaración de uso de IA

Requerida por las bases (§9).

- **Claude Code (Anthropic, modelo Claude Opus 5.5)**:
  - lectura y resumen de las bases y los recursos;
  - exploración de la estructura del corpus;
  - "consejo" de 5 agentes para discutir el diseño de la firma (carpeta `consejo/`);
  - redacción de `firma.md`;
  - escritura del código del detector y de los tests.
- Las decisiones de diseño las aprobó el equipo, que puede explicar cada módulo.

## Datos

El dataset (Open Quipu, basado en Open Khipu Repository 2.1.0) y los materiales oficiales **no se
incluyen**, por las condiciones de uso de la hackatón (§8). Ver `RECURSOS.md`.

## Licencia

MIT
