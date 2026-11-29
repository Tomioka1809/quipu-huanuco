# Guion del pitch (5 min) y respuestas para las preguntas

> Láminas: [`slides/index.html`](slides/index.html) (flechas para avanzar) o [`slides/pitch.pdf`](slides/pitch.pdf).
> Demo en vivo: `python scripts/demo_v3.py` y abrir `demo/v3.html`. Respuesta completa: [`RESPUESTA.md`](RESPUESTA.md).
> Unos 30 segundos por lámina. Las frases en cursiva son para decir casi textuales.

> **Ojo con el tiempo:** la sección 13 de las bases dice 5 min + 3 de preguntas, pero el cronograma del domingo dice
> "3 min exposición + 2 min preguntas". Ensayar también la **versión de 3 minutos** (al final de este archivo).

## 1 · Portada (15 s)
*"Nuestra pregunta es la 2: qué quipus arqueológicos registran lo mismo que el de Huánuco, y con qué evidencia. Lo
pensamos como lo pensaría un arqueólogo: buscar un tipo de documento, no una copia."*

## 2 · La respuesta en una lámina (35 s)
- Cinco candidatos: **QU0118**, QU0155, QU0485, QU0432 y QU0198, leyendo cada cuerda sin nudos como 0 y descartando
  los candidatos montados sobre cuerdas rotas.
- El método encuentra el 78-100 % de los quipus tipo Huánuco que escondimos dentro de quipus reales, y da falsa
  alarma en 2 de cada 60.
- *"Encontramos 5 quipus con un parecido difícil de atribuir al azar, cuando el azar daría unos 6. Este tipo de
  registro es raro en el corpus. Por eso los damos como candidatos para un arqueólogo, no como hallazgos."*

## 3 · El documento (30 s)
- En 1549 un khipukamayuq chupaychu leyó este quipu ante los visitadores: 4.000 casas, servicios al Inka y servicios
  locales.
- Rojas lo reconstruye en dos secciones (al Inka 800 + 700, locales 800 + 580), cada una cerrada por 500.
- *"Rojas lo llama un quipu de planificación estatal, y nos dijo: si encuentran el patrón de las seis categorías,
  tienen medio problema resuelto."*

## 4 · Qué buscamos (35 s)
- *"Un tipo de documento se reconoce por su organización, como una boleta: los montos cambian, el formato no."*
- Lo que comparten las dos lecturas del documento (Rojas y Murra): dos secciones, cada una de mayor a menor, dos
  cierres casi iguales, un reparto parecido, secciones distintas entre sí.
- Lo que dejamos fuera: los números exactos (cambian entre lecturas y entre comunidades), el color absoluto ("tu blanco
  es mi marrón") y la escala.

## 5 · Otros documentos de 1549 (30 s)
- La visita de Canta y Guaura (*Textos andinos* II): el censo repite el mismo bloque por pueblo y cierra cada uno con
  su suma; el tributo se asigna en pares iguales (maíz 500 y trigo 500).
- *"Eso nos dice dos cosas: un bloque repetido es otro género, un censo o una tabla; y los dos 500 de Huánuco se leen
  como cuotas iguales, no como sumas."*

## 6 · Cómo lo buscamos (30 s)
- Cuatro pasos: encontrar la organización, medir el parecido de dos maneras, ver si puede ser casualidad, elegir los
  cinco menos explicables por azar.
- *"Para saber si es casualidad, desordenamos los grupos de cuerdas del mismo quipu miles de veces. Si el parecido
  casi nunca aparece en el desorden, no es casualidad."*
- Controles: el método reconoce el modelo con las dos lecturas. Cada regla quedó guardada con fecha antes de correrla.

## 7 · ¿El método funciona? (30 s)
- Escondimos quipus tipo Huánuco en 60 quipus reales, con la lectura de Rojas, con la de Murra y con repartos
  distintos.
- *"Sin error encuentra más de 9 de cada 10; con 30 % de error en cada cuerda, de 8 a 9 de cada 10. Y en quipus sin
  nada escondido, da falsa alarma en 2 de 60."*

## 8 · Los cinco candidatos (35 s)
- Señalar la tabla: museo y sitio, lo que se parece, probabilidad de azar (1 en 30 a 1 en 76), si es específico,
  cuántas pruebas resiste, cuerdas rotas.
- *"No todos valen lo mismo. QU0118 resiste la mayoría de las pruebas; QU0432 tiene el parecido más específico, pero
  con números muy chicos; QU0155 y QU0485 salen con las dos lecturas de las cuerdas sin nudos. Descartamos dos
  candidatos porque estaban montados sobre cuerdas rotas."*

## 9 · QU0118 de cerca (35 s)
- Reparto 246 / 425 / 338 / 243 / 50 / 80; calza con el orden real mejor que con 173 de los otros 179; números del
  tamaño del modelo (total 1382); 1 sola cuerda rota de 18; resiste 3 de 4 pruebas.
- *"Su límite: no resiste el desorden por corridas y sus cierres no son iguales. Y viene del museo de Berlín con
  procedencia 'Marquez', sin contexto de hallazgo: es lo primero que averiguaríamos."*

## 10 · Qué significa el resultado (25 s)
- *"Si este tipo de registro fuera común en el corpus, lo habríamos visto."*
- Coherente con la historia: cada quipu registraba un evento; mucho del corpus son cuentas de almacén y contextos
  funerarios; Rojas esperaría estos planes en Leymebamba y Arica; ahí el mejor es QU0241 (Leymebamba, p = 0.040).

## 11 · Para el arqueólogo (20 s)
- *"Entregamos cinco candidatos con su ficha de evidencia y un método probado que cualquiera puede repetir con otro
  documento colonial, por ejemplo el censo de Canta."*

---

## Preguntas probables

| Pregunta | Respuesta corta |
|---|---|
| ¿Por qué cambiaron de lista durante el día? | Cada lista salió de una regla escrita antes. El último cambio es de lectura de datos: el especialista confirmó que una cuerda sin nudos vale 0. Lo decidimos después de ver la lista, y por eso dejamos la anterior (QU0271, QU0485, QU0155, QU0501, QU0411) con su evidencia. Está en `BITACORA.md` y en los commits. |
| ¿Por qué "sin nudos = 0"? | El especialista lo confirmó y la organización indicó que no hay datos faltantes. Antes las tratábamos como faltantes y solo entraban 113 quipus; ahora entran 281. QU0155 y QU0485 salen con las dos lecturas, y la conclusión de la pregunta 3 es la misma. |
| Si ninguno sobrevive a la corrección, ¿qué valor tienen? | Son los cinco cuyo parecido es menos explicable por azar con un método probado. Damos su evidencia a favor y en contra para que un arqueólogo decida. |
| ¿Qué significa "específico"? | Probamos las 180 formas de reordenar las seis sumas de Huánuco. Si el quipu calza mejor con el orden real que con los otros, su parecido es de Huánuco y no una regularidad cualquiera. |
| ¿Y el color? | El khipukamayuq usaba convenciones locales ("tu blanco es mi marrón"). No puntuamos colores absolutos; probamos qué bloques comparten color. El modelo es distintivo en eso (p = 0.0005), pero ningún candidato lo reproduce. |
| ¿Y si el quipu se registró con otros grupos? | Es nuestro límite principal y está medido (A5): si el catalogador agrupó las cuerdas de otra forma, la detección cae. |
| ¿Usaron datos de otras propuestas públicas? | No. Solo leímos sus README públicos y citamos las ideas que adoptamos (modelos falsos, auditoría física, 5.º contra 6.º). |
| ¿Qué hizo la IA? | Está declarado por módulo en el README. Las decisiones (qué medir, qué reglas, cómo leer cada resultado) las tomó el equipo. |
| ¿No es una coincidencia que solo aparece al ignorar la escala? | Lo probamos: exigiendo un total del orden del modelo (388 a 38 800), QU0118 sigue con p = 0.016. QU0155, QU0432 y QU0198 no resisten, y lo decimos. Medimos el reparto porque el tributo se calculaba por unidades decimales de casas: una unidad menor da números menores con el mismo reparto. |
| ¿Y QU0501? | Con la lectura anterior era el que reunía más evidencia, pero su bloque de grupos aparece tres veces (X28): podría ser una tabla. Con los ceros baja a p = 0.105. Lo mencionamos para revisar en el archivo de Inkawasi. En la visita de Canta (1549) el censo es justamente un bloque repetido por pueblo, y el tributo se asigna en pares iguales. |
| ¿El orden del top 5 depende del azar de las permutaciones? | No: con 10 000 permutaciones son los mismos cinco (X31); son los mismos cinco del detector (X31); la lista oficial solo descarta los dos montados sobre cuerdas rotas. |
| ¿Por qué no usaron la firma v4? | La pre-registramos con la secuencia de seis, los pares y "una sola vez". Su variante local funciona (82-100 %), pero la completa no detectaba bien en quipus chicos, así que no pasó su validación y aplicamos la regla escrita antes. |
| ¿Por qué la lectura de Murra? | Porque la reconstrucción es una interpretación: validamos contra dos lecturas del documento de 1549. |

---

## Versión de 3 minutos (si el slot es de 3 + 2)

| Lámina | Tiempo | Qué decir |
|---|---|---|
| 2 · Respuesta | 35 s | Los cinco, QU0118 con más evidencia; 78-100 % de detección, falsa alarma 2 de 60; sin nudos = 0 |
| 3 · Documento | 25 s | 1549, khipukamayuq, dos secciones y cierres de 500; "quipu de planificación estatal" |
| 4 · Qué buscamos | 25 s | Un tipo de documento: organización, no números (la boleta) |
| 8 · Candidatos | 30 s | La tabla: probabilidad de azar, específico, pruebas que resiste |
| 9 · QU0118 | 35 s | Específico, tamaño del modelo, 1 cuerda rota; 3 de 4 pruebas |
| 10 · Resultado | 20 s | Raro en el corpus; si fuera común lo habríamos visto |
| 11 · Cierre | 10 s | Candidatos con evidencia y un método repetible |

Se saltan la 1, la 5, la 6 y la 7: quedan para las preguntas.
