# Guion del pitch (5 min) y respuestas para las preguntas

> Láminas: [`slides/index.html`](slides/index.html) (flechas para avanzar) o [`slides/pitch.pdf`](slides/pitch.pdf).
> Demo en vivo: `python scripts/demo_v3.py` y abrir `demo/v3.html`. Respuesta completa: [`RESPUESTA.md`](RESPUESTA.md).
> Unos 30 segundos por lámina. Las frases en cursiva son para decir casi textuales.

> **Ojo con el tiempo:** la sección 13 de las bases dice 5 min + 3 de preguntas, pero el cronograma del domingo dice
> "3 min exposición + 2 min preguntas". Ensayar también la **versión de 3 minutos** (al final de este archivo).

## 1 · Portada (15 s)
*"Nuestra pregunta es la 2: qué quipus del corpus se parecen más al de Huánuco, y con qué evidencia. Antes de buscar,
construimos un método y lo probamos con quipus plantados."*

## 2 · La respuesta en una lámina (35 s)
- Cinco candidatos: QU0049, **QU0118**, QU0491, QU0155 y QU0485, leyendo cada cuerda sin nudos como 0.
- El detector encuentra el 78-100 % de los quipus tipo Huánuco que plantamos, con 3.3 % de falsas alarmas.
- *"Y una respuesta honesta a la pregunta 3: en el corpus hay tantos candidatos como esperaríamos por azar. El género
  de Huánuco es raro aquí, y como el método casi no se los pierde, ese negativo dice algo."*

## 3 · El modelo (30 s)
- Un khipukamayuq chupaychu leyó este quipu en 1549: 4.000 casas, 26 cuerdas de servicios al Inka.
- Rojas lo reconstruye en dos mitades de tres categorías: estatal 800 + 700 (total 500) y local 800 + 580 (total 500).
- *"Rojas nos dijo: si encuentran el patrón de las seis categorías, tienen medio problema resuelto. Eso medimos."*

## 4 · De la etnohistoria al método (40 s)
- Medimos el **reparto**, no los números: el tributo se organizaba por unidades decimales de casas.
- Descartamos mitades que son copia (en Inkawasi hay quipus pareados de doble control; en Huánuco las mitades son
  distintas).
- *"Ayer nos contaron que cada quipu registraba un evento, y que dos khipukamayuq se explicaban sus quipus diciendo
  'tu blanco es mi marrón'. Por eso no comparamos colores absolutos: probamos el color relativo."*

## 5 · Método (30 s)
- Dos lentes: el reparto de seis categorías y la forma de dos mitades que suman igual.
- Desordenamos los grupos del propio quipu 1000 veces (10 000 para fijar el orden): p = qué tan seguido el azar
  produce algo igual o más parecido.
- *"Una cuerda sin nudos vale 0, como nos confirmó el especialista: así entran 281 quipus, no 113."*
- *"Cada regla está guardada en git antes de mirar el corpus. Si cambiamos algo después, lo declaramos."*

## 6 · ¿Funciona? (40 s)
- Plantamos quipus tipo Huánuco en 60 quipus reales: perfil de Rojas, lectura de Murra y reparto alterado.
- Cada lente ve mejor una cosa; el detector integrado mira con las dos: 78-100 %.
- Falsas alarmas: 3.3 %, dos de cada 60.
- *"La prueba del reparto alterado la diseñamos para criticar nuestro propio método de seis categorías. Por eso
  integramos las dos lentes."*

## 7 · Los cinco candidatos (40 s)
- Señalar la tabla: lente, p, lo que se parece, específico y cuerdas rotas.
- *"No todos valen lo mismo. QU0049 tiene números de 2 a 5, y en QU0491 todas las cuerdas del tramo están rotas.
  QU0155 y QU0485 están en el top 5 con las dos lecturas de las cuerdas sin nudos."*
- *"Ninguno sobrevive a la corrección por comparaciones múltiples: son candidatos para un arqueólogo, no hallazgos."*

## 8 · QU0118 de cerca (35 s)
- Reparto 246 / 425 / 338 / 243 / 50 / 80; calza con el orden real de Huánuco mejor que con 173 de sus 179
  reordenamientos; total 1382, del orden del modelo (resiste la prueba de magnitud); 1 sola cuerda rota de 18.
- Límites: no resiste el nulo por corridas; los totales no son iguales; procedencia "Marquez" (museo de Berlín), sin
  contexto de hallazgo.

## 9 · Pregunta 3 (30 s)
- Cuatro métodos, ninguno con más candidatos que el azar.
- *"Si el género fuera común aquí, y registrado con grupos como los del modelo, lo habríamos visto."*
- Color relativo: el modelo es distintivo; ningún candidato lo reproduce.

## 10 · Cierre (20 s)
- *"Un candidato fuerte, QU0118, para revisar con un arqueólogo. Y un método que cualquiera puede repetir con otro
  modelo documental, por ejemplo con las transcripciones de Textos andinos."*

---

## Preguntas probables

| Pregunta | Respuesta corta |
|---|---|
| ¿Por qué cambiaron de lista durante el día? | Cada lista salió de una regla escrita antes. El detector integrado se adoptó porque cumplió una regla de adopción pre-registrada. El último cambio es de lectura de datos: el especialista confirmó que una cuerda sin nudos vale 0. Lo decidimos después de ver la lista, y por eso dejamos la anterior (QU0271, QU0485, QU0155, QU0501, QU0411) con su evidencia. Está en `BITACORA.md` y en los commits. |
| ¿Por qué "sin nudos = 0"? | El especialista lo confirmó y la organización indicó que no hay datos faltantes. Antes las tratábamos como faltantes y solo entraban 113 quipus; ahora entran 281. Solo quedan fuera 96 cuerdas con nudos ilegibles. QU0155 y QU0485 están en el top 5 con las dos lecturas. |
| ¿Y QU0501? | Con la lectura anterior era el más sólido. Con los ceros baja a p = 0.105, aunque sigue resistiendo la magnitud y las corridas: lo mencionamos. |
| Si ninguno sobrevive a la corrección, ¿qué valor tienen? | Son los cinco cuyo parecido es menos explicable por azar con un método probado. Damos su evidencia a favor y en contra para que un arqueólogo decida. |
| ¿Qué significa "específico"? | Probamos las 180 formas de reordenar las seis sumas de Huánuco. Si el quipu calza mejor con el orden real que con los otros, su parecido es de Huánuco y no una regularidad cualquiera. |
| ¿Y el color? | El khipukamayuq usaba convenciones locales ("tu blanco es mi marrón"). No puntuamos colores absolutos; probamos qué bloques comparten color. El modelo es distintivo en eso (p = 0.0005), pero ningún candidato lo reproduce. |
| ¿Y si el quipu se registró con otros grupos? | Es nuestro límite principal, medido por el compañero (A5): la recuperación cae. Tenemos una búsqueda sin grupos en una rama experimental para ese caso. |
| ¿Usaron datos de otros? | No. Solo leímos sus README públicos y citamos las ideas que adoptamos (modelos falsos, auditoría física, 5.º contra 6.º). |
| ¿Qué hizo la IA? | Está declarado por módulo en el README. Las decisiones (qué medir, qué reglas, cómo leer cada resultado) las tomó el equipo. |
| ¿No es una coincidencia que solo aparece al ignorar la escala? | Lo probamos: exigiendo un total del orden del modelo (388 a 38 800), QU0118 sigue con p = 0.016 (también QU0501, mención). QU0049 y QU0155 no resisten, y lo decimos. Medimos el reparto porque el tributo se calculaba por unidades decimales de casas: una unidad menor da números menores con el mismo reparto. |
| ¿Por qué la lectura de Murra? | Porque la reconstrucción es una interpretación: validamos contra dos lecturas del documento de 1549. |

---

## Versión de 3 minutos (si el slot es de 3 + 2)

| Lámina | Tiempo | Qué decir |
|---|---|---|
| 2 · Respuesta | 40 s | Los cinco, QU0118 como el más sólido, 78-100 % de detección con 3.3 % de falsas alarmas; sin nudos = 0 |
| 3 · Modelo | 25 s | 1549, khipukamayuq, seis categorías; "un quipu de planificación estatal" (Rojas) |
| 6 · ¿Funciona? | 35 s | Plantados en 60 quipus reales; el integrado no pierde contra ninguna lente |
| 8 · QU0118 | 40 s | Específico, magnitud del modelo, casi sin cuerdas rotas; no resiste las corridas |
| 9 · Pregunta 3 | 30 s | Tantos como el azar; negativo informativo; color relativo |
| 10 · Cierre | 10 s | Un candidato fuerte y un método repetible |

Se saltan la 1, la 4, la 5 y la 7: quedan para las preguntas.
