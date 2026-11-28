# Bitácora

Cronológica y append-only: no se borra nada. Si algo resulta mal, se corrige con una entrada nueva.

## 2026-11-27 ~22:00 · Firma v0 → consejo de 5 agentes

**Qué pasó:** se escribió un borrador de firma (v0) con puntaje ponderado 50/30/20.
**Por qué se cambió:** el consejo detectó que la firma castigaba a su propia fuente: con los valores de la traducción de Murra, d = 0.153 (verificado).
**Qué decidí:** filtros + puntaje simple, validación con dos lecturas (Rojas y Murra). Detalle en `consejo/`.
**Qué cambió en el plan:** la v1 reemplaza a la v0.

## 2026-11-27 ~23:15 · Ficha física de Rojas: los bloques no son grupos registrados

**Qué pasó:** la ficha física de QU10001 agrupa 1-6 y 7-21 (2 grupos, no 4).
**Por qué importa:** con 4 grupos registrados obligatorios, el propio modelo fallaba.
**Qué decidí:** 2 grupos registrados + 1 corte interno por grupo; color como puntaje aparte; anclaje como evidencia.

## 2026-11-27 ~23:45 · Controles de la v1

**Qué pasó:** Rojas p = 0.002, Murra p = 0.018 (criterio 0.01), color de Rojas p = 0.39.
**Por qué:** con 26 cuerdas el poder por ficha es bajo; con BH sobre ~320 fichas nadie pasaría, ni siquiera el modelo.
**Qué decidí (opción A, aprobada):** test a nivel corpus (Poisson-binomial), top 5 por p, BH informativo, criterio de los controles a 0.05 (umbral bajado tras verlo, registrado).

## 2026-11-27 ~23:55 · Firma v1 congelada y corrida: 0 de 398

**Qué pasó:** tag `firma-v1` (commit ef4947a). Corrida sobre 398 fichas evaluables: **0 pasan**; esperado por azar 0.34; p_corpus = 1.
**Por qué (diagnóstico, sin cambiar la regla):**
- 368 de 398 no tienen la estructura F1+F2;
- solo 85 tienen siquiera dos grupos sueltos de una cuerda contiguos;
- 30 tienen estructura, con 72 candidatos: 64 incompletos y 8 completos que fallan F3, F4 o F5.

El F2 (totales = grupos de una sola cuerda) salió del CSV ilustrativo, no de la ficha física.
**Qué decidí:** la v1 queda como resultado principal. Lo que siga es posterior a ver el resultado y va rotulado.
Candidatos con reserva (1 cuerda sin nudos): QU0118#1, QU0267#1.

## 2026-11-28 ~00:05 · Inicio de 6 h de trabajo autónomo

El usuario autoriza 6 h con estas condiciones: no borrar nada, documentar todo y entregar resultados al final.
Plan:
1. grilla v2 con nulo que repite la búsqueda (pre-registrada en `firma_v2.md`);
2. evidencia del top;
3. análisis exploratorios rotulados;
4. demo visual;
5. verificación de fuentes e informe.
