# Quipus tipo Huánuco: Hackatón Global del Quipu 2026

**Pregunta principal: nivel 2.** ¿Cuáles son los cinco quipus arqueológicos del corpus que mejor representan el
género del modelo etnohistórico (Huánuco, 1549) y qué evidencias sustentan su selección?
Secundarias: nivel 1 (quipus compatibles) y nivel 3 (regularidad o coincidencia).

## Respuesta

| # | Quipu | Procedencia | Lente que lo elige | p (10 000 perm.) | Lectura |
|---|---|---|---|---|---|
| 1 | QU0271 | Museo Larco (sin procedencia) | Seis categorías | 0.012 | Reparto parecido, poco específico |
| 2 | QU0485 | Inkawasi | Embudo (mitades 195 / 195) | 0.013 | Forma de mitades iguales; mitad de esas cuerdas rotas |
| 3 | QU0155 | Ica | Seis categorías | 0.015 | Reparto parecido, poco específico |
| 4 | **QU0501** | **Inkawasi** | **Las dos** | 0.019 | **El que reúne más señales**: específico de Huánuco y elegido también por otro equipo; su bloque se repite tres veces (posible tabla, X28) |
| 5 | QU0411 | Musée du quai Branly (sin procedencia) | Seis categorías | 0.026 | Reparto parecido, poco específico |

6.º QU0100 (p = 0.046), específico y con la escala del modelo. Con 10 000 permutaciones el top 5 es el mismo y en el
mismo orden en 10 de 10 semillas (X27). Detalle, evidencia y límites en
**[`RESPUESTA.md`](RESPUESTA.md)**.

- **Cómo:** un detector integrado que mira con dos lentes (el reparto de las seis categorías tributarias y la forma de
  dos mitades con sumas parecidas), con un solo nulo de permutaciones de grupos. Pre-registrado y adoptado por su
  regla (commits 09a706d y a950f98).
- **Validación:** con quipus tipo Huánuco plantados en 60 quipus reales, los detecta en el 93-100 % de los casos
  (perfil de Rojas, lectura de Murra y reparto alterado), con 1.7 % de falsas alarmas.
- **Pregunta 3:** ningún método encuentra más quipus tipo Huánuco que los que da el azar (5 con p ≤ 0.05 frente a
  5.7 esperados). Con la potencia medida, el negativo es informativo para quipus registrados con una agrupación como
  la del modelo.

## Entregables

| Entregable | Dónde |
|---|---|
| Respuesta y evidencia | [`RESPUESTA.md`](RESPUESTA.md), [`RESULTADOS_V3.md`](RESULTADOS_V3.md), [`RESULTADOS.md`](RESULTADOS.md) (embudo), [`RESULTADOS_AB.md`](RESULTADOS_AB.md) |
| Coherencia etnohistórica | [`ETNOHISTORIA.md`](ETNOHISTORIA.md) |
| Uso del corpus | [`USO_DEL_CORPUS.md`](USO_DEL_CORPUS.md) |
| Demo en vivo | `python scripts/demo_v3.py` → `demo/v3.html` (se genera localmente porque contiene datos del corpus) |
| Láminas | [`slides/index.html`](slides/index.html) (flechas para avanzar) y [`slides/pitch.pdf`](slides/pitch.pdf) |
| Guion del pitch | [`PRESENTACION.md`](PRESENTACION.md) |

## Reproducir

1. Datos oficiales en `datos/` (ver [`RECURSOS.md`](RECURSOS.md)); no se incluyen por el §8 de las bases:
   - `datos/corpus/`: `git clone https://github.com/open-quipu/quipus` y `git checkout 00f56d7`
     (en Windows, con `git -c core.autocrlf=false`, o los checksums de los CSV fallan);
   - `datos/huanuco_QU1001/`: archivos de https://hackatonquipu.com/recursos/huanuco/
2. Dependencias: `uv sync`, o `pip install numpy scipy matplotlib pytest` y `PYTHONPATH=src`.
3. Controles: `pytest` (33 pruebas).
4. Firmas: `python scripts/correr_corpus.py` (v1), `python scripts/correr_corpus_v2.py` (v2),
   `python scripts/correr_v3.py` (v3).
5. Detector integrado: `python exploratorio/x23_integrado.py validar` y `python exploratorio/x23_integrado.py corpus`.
6. Demo y láminas: `python scripts/demo_v3.py` y `python scripts/slides.py --pdf`.
7. Verificación: `python scripts/verificar.py --rapido` recalcula los números clave y los compara con los guardados.

## Estructura

| Ruta | Qué es |
|---|---|
| `firma.md`, `firma_v2.md`, `firma_v3.md` | Definiciones pre-registradas de cada firma |
| `src/quipu_huanuco/` | Carga de fichas, detectores (v1, v2, v3) y nulos de permutación |
| `exploratorio/` | Experimentos rotulados (E1-E6, X1-X24, A1-A5, B1-B2), cada uno con su pre-registro en `exploratorio/README.md` |
| `resultados/`, `resultados_v2/`, `resultados_v3/` | Resultados de cada firma; `resultados_v3/fichas/` tiene los dibujos de los candidatos |
| `scripts/` | Corridas, demo, láminas, fichas y verificación |
| `tests/` | Controles positivos y negativos |
| `consejo/` | Consejo de 5 agentes que definió la firma v1 |
| `BITACORA.md`, `FUENTES.md` | Decisiones en orden (con nuestros errores) y fuentes verificadas |
| Rama `experimento/busqueda-libre` | X21: búsqueda que no depende de los grupos del catalogador (experimental; 0 % de falsos positivos, sin exceso en el corpus). **Código pendiente de subir al repo** |

## Declaración de uso de IA

Requerida por las bases (§9).

- **Claude Code (Anthropic, modelo Claude Opus 5.5)**:
  - lectura y resumen de las bases, los recursos, las charlas y los repos públicos de otros (solo README);
  - exploración de la estructura del corpus;
  - "consejo" de 5 agentes para discutir el diseño de la firma (carpeta `consejo/`);
  - redacción de las firmas, los pre-registros, la documentación y las láminas;
  - escritura del código de los detectores, los experimentos, la demo y los tests.
- Las decisiones de diseño las aprobó el equipo, que puede explicar cada módulo.

| Módulo | Qué hizo la IA | Qué decidió o revisó el equipo |
|---|---|---|
| `firma.md`, `firma_v2.md`, `firma_v3.md` | Redacción de las definiciones y pre-registros | Criterios, tolerancias y regla de selección |
| `src/quipu_huanuco/` (`cargar`, `firma`, `firma_v2`, `firma_v3`, `nulo`) | Código del detector y de los nulos | Revisión y controles con QU1001 |
| `tests/` | Controles positivos y negativos | Qué debe pasar antes de congelar |
| `exploratorio/` (E1-E6, X1-X24, A1-A5, B1-B2) | Código y redacción de cada experimento | Qué preguntar y cómo leer cada resultado |
| `scripts/` (corridas, demo, láminas, fichas, verificación) | Código | Ejecución y verificación (`verificar.py`) |
| `ETNOHISTORIA.md` | Búsqueda y redacción con fuentes verificadas | Las ideas de las charlas (quipus por evento, color relativo) |
| Comparación con otros | Lectura de sus README públicos y adaptación de sus ideas, con cita | Qué ideas adoptar |

## Datos

El dataset (Open Quipu, basado en Open Khipu Repository 2.1.0) y los materiales oficiales **no se incluyen**, por
las condiciones de uso de la hackatón (§8). Ver `RECURSOS.md` y `USO_DEL_CORPUS.md`.

## Licencia

MIT
