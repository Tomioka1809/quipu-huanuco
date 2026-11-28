# Pregunta para el consejo

## Decisión
Definir la "firma" (criterio formal de parecido) de un quipu "tipo Huánuco" para la Hackatón Global del Quipu 2026 (27-29 nov 2026, Cusco). El equipo declaró la PREGUNTA 2: "¿Cuáles son los cinco quipus arqueológicos del corpus que mejor representan el género del modelo etnohistórico y qué evidencias sustentan su selección?" (las preguntas 1 = qué quipus son compatibles y 3 = demostrar que no es coincidencia quedan como secundarias).

Hay que resolver 4 decisiones abiertas del borrador y proponer otras que falten para definir bien qué es un "quipu tipo Huánuco".

## El modelo (QU1001, reconstrucción moderna de Alejo Rojas a partir de la visita colonial de 1549 a los chupaychu, Huánuco)
26 cuerdas colgantes (nivel 1) + 2 subsidiarias (no entran en las sumas):

| Bloque | Cuerdas | Valores | Suma | Colores (Ascher) |
|---|---|---|---|---|
| E1 estatal | 1-2 | 400 400 | 800 | W W:KB |
| E2 estatal | 3-6 | 150 150 200 200 | 700 | KB KB W W |
| L1 local | 7-12 | 120 60 120 60 400 40 | 800 | AB AB AB AB W W |
| L2 local | 13-21 | 240 40 40 40 60 40 40 40 40 | 580 | AB W W W W AB W W W |
| fuera de suma | 22-24 | 68 40 40 | - | BL GG GG |
| E3 estatal | 25 | 500 | 500 | W |
| L3 local | 26 | 500 | 500 | W:KB |

Estatal = 2000 (proporciones 0.40/0.35/0.25), local = 1880 (0.43/0.31/0.27); diferencia 6 %. Referencia administrativa: 4000 = cuatro waranqas. Alejo Rojas (autor del modelo, jurado/organizador) dijo: los servicios locales son "una constante, un estándar inca"; "si identifican el patrón de las seis categorías tributarias (3 estatales + 3 locales), ya tienen resuelto medio problema". El espaciado en cm del modelo es ilustrativo (la fuente no lo mide). Los grupos 1-2, 3-6, 7-12, 13-21, 22-24, 25, 26 coinciden con los bloques.
Hallazgo propio: la traducción inglesa del documento de 1549 (Murra) da 620 para el bloque 7-12 (no 800) y otros valores algo distintos: la reconstrucción es una interpretación, así que no conviene depender de valores exactos.

Guía oficial de la organización: definir el criterio de parecido ANTES de recorrer el corpus (ej. "dos bloques contiguos que sumen cerca de la mitad cada uno con subdivisión comparable"); mostrar top 5 con cuerdas, valores, color y faltantes; comparar 5.º vs 6.º; validar mezclando cuerdas dentro de cada ficha y reportar casos no evaluables. "No fuerces los datos a coincidir"; vacío ≠ 0; posición (ordinal vs distancia al punto de unión son distintos); color: buscar repeticiones y contrastes, hay series de tres, no asumir color = servicio. Soluciones transparentes, reproducibles y explicables (el jurado puede pedir explicar o modificar cualquier módulo en vivo).

## El corpus (Open Quipu Medium, 600 quipus de museos, basado en Open Khipu Repository)
- Tabla cord: recorded_order, okr_level (1=colgante), total_value, value_status (available / no_knots / ...), color_pattern, okr_group_id (grupo registrado por el arqueólogo), group_spacing_cm.
- 587 fichas con cuerdas; 322 tienen ≥6 grupos de nivel 1; promedio 11.2 grupos por ficha, 7.5 cuerdas por grupo; 21 % de los grupos son de una sola cuerda.
- ~1/3 de las cuerdas de nivel 1 no tienen nudos (no_knots). Tamaños de 1 a 1650 cuerdas (media ~64).
- Ningún quipu del corpus proviene de Huánuco (Pachacamac 90, Ica 48, Incahuasi 29, Leymebamba 22...).

## Borrador actual de la firma
Candidato = 4 grupos registrados consecutivos G1..G4 (=E1 E2 L1 L2) + 2 cuerdas posteriores S1, S2 (=E3, L3). Mitad A = G1+G2+S1, B = G3+G4+S2. Se toma el mejor candidato por quipu.
- Numérico (peso 0.50): N1 equilibrio de mitades (d≤0.10→1, 0 en 0.30); N2 distancia de proporciones a las del modelo; N3 orden bloque1>bloque2>bloque3 en cada mitad; N4 S1≈S2 ("constante").
- Estructural (0.30): S1 cada G tiene ≥2 cuerdas; S2 fracción de valores repetidos dentro de su bloque (R6).
- Cromático (0.20): C1 contraste de colores secundarios entre mitades (KB solo en E, AB solo en L), C2 existe un color común (W) (R7).
- Faltantes: si alguna cuerda del candidato no tiene valor → INCOMPLETO, lista aparte, fuera del top 5.
- Evaluable: ≥6 grupos y ≥10 cuerdas de nivel 1; cada ficha KH por separado.
- Validación: QU1001 debe dar ≥0.95; barajado debe bajar; insertado en el corpus debe quedar 1.º; luego permutaciones por quipu (p-valor).

## Decisiones abiertas
1. ¿R6 (valores repetidos) y R7 (contraste de color) entran al puntaje o quedan como análisis secundario?
2. ¿Pesos 0.50 / 0.30 / 0.20?
3. ¿Exigir orden E-E-L-L o permitir mitades intercaladas (E-L-E-L u otras)?
4. ¿Bloques = grupos registrados (okr_group_id) o se permiten cortes libres dentro de grupos?
5. Además: ¿qué otras decisiones faltan para definir bien qué es un quipu "tipo Huánuco"?

## Qué está en juego
Puntaje: resultados/respuesta a la pregunta 35, coherencia etnohistórica 25, solución computacional 25, validación/documentación 15. Solo 10 llegan al pitch final; desempate por resultados y luego coherencia etnohistórica. Quedan ~36 horas (entrega dom 29 09:15). La firma se congela antes de mirar el corpus; cambiarla después es "forzar los datos". Una firma demasiado laxa encuentra coincidencias por azar (falla la pregunta 3); una demasiado estricta no encuentra nada en datos reales con faltantes y ruido.
