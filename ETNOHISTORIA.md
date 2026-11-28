# Coherencia etnohistórica: por qué medimos lo que medimos

> Cada decisión del método sale de la fuente de 1549, de la reconstrucción de Alejo Rojas o de lo que dijeron los
> especialistas durante la hackatón. Fuentes al final; las del repo están verificadas en [`FUENTES.md`](FUENTES.md).

## 1. El documento: un quipu leído en voz alta en 1549

En 1549, los visitadores Juan de Mori y Hernando Alonso Malpartida, con instrucciones de La Gasca, inspeccionaron
a los chupaychu de Huánuco. Un especialista andino leyó un quipu y un escribano español lo copió como una lista de
**26 "cuerdas"**: cuántas personas daba el grupo a cada servicio del Inka (Murra 1982; World History Commons).

- Los incas contaban a los chupaychu como **4.000 casas**, es decir, cuatro *waranqa* de mil casas.
- Las 26 cuerdas suman **3.938** personas: casi una por casa. La administración inca organizaba estas obligaciones
  por **unidades decimales de casas** (Julien 1988), así que el tamaño de la unidad fija la escala del registro.
- Las dos últimas cuerdas cierran el registro con **500 y 500**: una para acompañar al Inka a la guerra y cargarlo en
  hamaca, otra para sembrar y trabajar **sin salir de su tierra**.

## 2. El modelo: seis categorías en dos mitades

La reconstrucción de Rojas (QU1001) agrupa las cuerdas en dos mitades de tres categorías:

| Mitad | Categoría 1 | Categoría 2 | Total final |
|---|---|---|---|
| Estatal | cuerdas 1-2: **800** | cuerdas 3-6: **700** | cuerda 25: **500** |
| Local | cuerdas 7-12: **800** | cuerdas 13-21: **580** | cuerda 26: **500** |

En la charla del modelo, Rojas dijo que los servicios locales son "una constante, un estándar inca", y que quien
identifique **el patrón de las seis categorías tributarias** "ya tiene resuelto medio problema".

### La presentación de Rojas (publicada en las bases el 28-nov)

La organización publicó las ocho láminas de Alejo Rojas sobre el modelo ("Quipu Huánuco", en
hackatonquipu.com/recursos/huanuco/presentation.pdf). Aportan tres cosas:

1. **Un protocolo jerárquico.** La mitad estatal son tres pares de servicios (albañiles y agricultores 800;
   yanaconas 300; mitmas a Chachapoyas y a Quito 400), que suman 1.500, más 500 soldados y hamaqueros: **2.000**. La
   mitad local son seis oficios (extractores 360, tejedores 440, pastores 240, productores 180, cazadores 40,
   artesanos 120), que suman 1.380, más 500 agricultores que no salen de su tierra: **1.880**. Las cuerdas de tambo
   y de las vírgenes del Inka (68, 80, 40) quedan fuera de las sumas, y las de 10 y 20 son subsidiarias.
2. **La función del quipu.** Rojas lo llama "un quipu de planificación estatal inca": su función es el **reparto de
   servicios laborales** y su gestión, la planificación y la ejecución. Lo presenta como un "quipu clave", con un
   algoritmo constructivo de 10 pasos y un algoritmo lógico (el protocolo).
3. **Por qué difieren las dos lecturas.** Rojas lee la cuerda 7 como las minas de oro ("de cada cient indios
   hechaban tres": el 3 % de 4.000 casas, 120) y la 8 como las de plata (60), y pone el 10 y el 20 como
   subsidiarias. La lista de Murra tiene en esas posiciones la guardia de Quito (200) y la del cuerpo de Huayna
   Capac (20). Por eso los bloques 7-12 no suman lo mismo en las dos lecturas, y por eso validamos con las dos.

Nuestros bloques A-F son exactamente los grupos gruesos de este protocolo (1-2, 3-6, 7-12, 13-21, 25 y 26). El
nivel fino (tres pares iguales en la mitad estatal, seis oficios en la local) es la siguiente firma que probaríamos.

## 3. Qué significa "el mismo género", y cómo lo medimos

| Lo que dice la etnohistoria | Lo que hace el método |
|---|---|
| Las obligaciones se organizaban por unidades decimales de casas; otra comunidad, con otro tamaño, tendría otros números pero, si seguía el mismo estándar, el **mismo reparto** | La firma v3 compara **proporciones** de las seis categorías, sin escala: 1.000 casas o 4.000 casas dan el mismo perfil |
| Las dos mitades registran cosas **distintas** (servicio al Inka frente a trabajo local) | Excluimos las mitades que son copia una de otra (mismo largo y perfil casi igual) |
| En Inkawasi, los quipus pareados repiten la misma cuenta para control doble (Urton y Chu) | Esas copias son otro género: por eso los filtramos y no cuentan como parecido |
| El quipu se leía en orden: posición y valor importan | Las mitades son tramos **contiguos** y E y F van **después** de la segunda mitad |
| "Vacío no es cero" (guía del modelo) | Un candidato con una cuerda sin valor no es completo y no entra |
| La fuente es una **lectura** del quipu, y hay dos ediciones (Rojas y Murra) | Validamos contra las dos lecturas |

## 4. Lo que aprendimos en las charlas del 28 de noviembre

### Cada quipu registraba un evento

Se explicó que los quipus se hacían para **eventos u ocasiones específicas**: no eran formularios que se repetían.
Esto cambia qué podemos esperar del corpus:

- el "género" de Huánuco no es una plantilla con números fijos, sino **un tipo de evento**: la asignación de tributo
  de una unidad decimal, dividida entre el Inka y lo local;
- es razonable que aparezca **poco**. Gran parte del corpus viene de otros tipos de evento: cuentas de almacén en
  Inkawasi, contextos funerarios en Leymebamba, colecciones de la costa sin contexto;
- por eso nuestro resultado global (no hay más quipus tipo Huánuco que los que daría el azar) es coherente con la
  etnohistoria, y la prueba de potencia muestra que no se debe a que el método sea ciego;
- el contexto importa para leer a cada candidato: **QU0501 viene de Inkawasi, un centro administrativo inca**;
  QU0100 (colección Gaffron) y QU0054 (Museo Nacional, Lima) no tienen contexto de hallazgo.

### El khipukamayuq y el color relativo: "tu blanco es mi marrón"

El *khipukamayuq* (en grafía colonial, *quipucamayoc*) era el especialista que hacía, guardaba y leía los quipus.
Se contó que, cuando dos khipukamayuq se encontraban, explicaban su quipu traduciendo sus colores: **"tu blanco es
mi marrón"**. El color era una convención local, no un código universal. La guía del modelo dice lo mismo: "no
asumir color = servicio".

Lo aplicamos en dos pasos:

1. **El color absoluto no entra al puntaje.** Comparar "blanco con blanco" entre quipus de lugares distintos no
   tiene sentido si cada khipukamayuq usaba su propia convención. Además, el patrón absoluto de color del modelo
   aparece por azar (firma v1: p_color = 0.39).
2. **Probamos el color relativo (X22).** Comparamos qué bloques comparten color y cuáles contrastan, una medida que
   no cambia si se renombran los colores. Con esta lectura, la estructura de color de Huánuco **sí es distintiva**
   (control: p = 0.0005). Pero **ninguno de nuestros candidatos la reproduce** (p entre 0.25 y 1.0): su parecido
   con Huánuco es numérico, no cromático.

### Respuestas de los especialistas (Discord, 28-nov, 17:19-17:23)

La organización publicó respuestas de Alejo Rojas a preguntas de otros (Coinage y una propuesta pública). Las que tocan
nuestro método:

| Respuesta | Qué implica para nosotros |
|---|---|
| "Colores no, es relativo a cada localidad. Orden sí, eso es estándar. Notación de nudos sí. Servicios sí, es estándar" | Confirma no puntuar el color absoluto (y probar el relativo) y comparar el reparto de servicios |
| "El orden mayor es más determinante" (sobre qué nulo usar) | Confirma el **nulo de grupos**: barajar el orden de los grupos, no las cuerdas sueltas |
| "La comparación es por categorías y por macro categorías" | Nuestros bloques A-F son las macro categorías; el nivel fino queda como siguiente paso |
| "500 = 500 es resultado de una división de un quipu de planificación estatal" | Los totales iguales son propios de un plan |
| "La gran mayoría de quipus se esperan de ejecución. Los bloques iguales o desiguales no determinan la función; lo que la determina es el orden" | Coherente con que el corpus no muestre exceso del género |
| "400 + 400 es típico de un plan inca de la sierra. El dataset sería de quipus de ejecución de la costa, excepto los de Leymebamba y Arica" | Los planes, como Huánuco, se esperarían en **Leymebamba y Arica** |

**Qué vimos en esos dos sitios.** En Arica (6 fichas evaluables) ningún quipu tiene candidato. En Leymebamba (21),
los mejores del detector integrado quedan al borde: QU0238 (p = 0.060), **QU0244** (p = 0.067, totales 500 / 500 y
cuerdas resumen) y QU0231 (p = 0.095); QU0250 tiene la forma más alta del sitio (0.94, p = 0.13). Nuestros cinco
candidatos son de la costa o sin procedencia: según esta lectura, serían registros de ejecución con una estructura
compatible, y **QU0244 es el mejor candidato a "plan" del corpus**, aunque no llegue a p ≤ 0.05.

### Lo que dijo el especialista en la mentoría (28-nov, ~18:30)

En la sesión de mentoría (grabación del equipo, transcrita) se dieron **tres criterios, en este orden**:

1. **El orden:** "la secuencia de seis". Si se cumple, es una "asociación primaria", y no importa si está segmentada.
2. **Los valores:** las relaciones de proporción, "en la medida que haya datos".
3. **El color:** como refuerzo que corrobora. Sugiere comparar familias de tonos (por ejemplo, verdes oscuros frente a verdes claros) entre el modelo y los candidatos.

Es el mismo orden de nuestro método: la estructura y el reparto de las seis categorías deciden, y el color relativo
(X22) solo corrobora. Sobre el modelo, aclaró que las subsidiarias de 10 y 20 son "redundantes" y que lo simplificó al
valor constante 40, el más repetido en la mitad local.

**Segundo documento.** La organización compartió fotos de *Textos andinos* (Pärssinen y Kiviharju, tomo II,
documento 36): la visita de 1549 al repartimiento de Nicolás de Ribera en Canta y el valle de Huaura, con conteos de
casas por principal (por ejemplo, 25 + 20 + 15 + 10 = 70 y 60 + 20 + 10 + 12 = 102). Buscamos esas secuencias en el
corpus, que tiene 8 quipus de Huacho: no aparecen, ni exactas ni con ±1.

## 5. Cómo leemos a los cinco candidatos

Los cinco son los que el detector integrado distingue del azar (`RESPUESTA.md`). Su lectura etnohistórica:

| Ficha | Contexto | Lectura etnohistórica |
|---|---|---|
| **QU0501** | Inkawasi (Cañete), centro administrativo inca | El candidato más sólido: lo eligen las dos lentes y otro equipo (una propuesta pública), y su reparto calza con el orden real de Huánuco mejor que con cualquier reordenamiento. Un centro administrativo es el tipo de lugar donde se esperaría un registro de tributo. Tiene cuerdas rotas: sus sumas son mínimos |
| QU0485 | Inkawasi (Cañete) | Dos mitades que suman igual (195 y 195) con totales de 10, un número fijo típico de los quipus de almacén de Inkawasi (Urton y Chu). Puede ser una cuenta de almacén más que un reparto de tributo; además, la mitad de esas cuerdas están rotas y el registro une dos quipus atados |
| QU0271 | Museo Larco, Lima; sin procedencia | Reparto parecido, pero calza igual con otros órdenes de las mismas sumas: compatible, no específico |
| QU0155 | Ethnologisches Museum, Berlín; Ica | Ídem; valores en miles |
| QU0411 | Musée du quai Branly, París; sin procedencia | Ídem; valores en decenas de miles |

**Menciones.** QU0054 (Museo Nacional, Lima) y QU0100 (colección Gaffron) quedan 6.º y 7.º, con el parecido más
específico de todos. **QU0244 (Leymebamba)** no calza con el reparto (puesto 143 de 180), pero tiene totales 500 / 500
y **cuerdas resumen que suman grupos anteriores** (G6 = 2018 = cuerda 57), como notaron una propuesta pública y confirmamos en
nuestro corpus. Es un quipu contable de un contexto donde otro quipu se leyó como censo de tributarios (Urton 2001).

## 6. Límites

- No leemos significado: encontramos **estructura compatible** con un registro tributario, como pide la guía.
- El modelo es una reconstrucción. Las dos lecturas difieren (Rojas suma 800 en las cuerdas 7-12; la traducción de
  Murra da 620), y por eso validamos con las dos.
- Ningún candidato tiene contexto documental que confirme su contenido.

## 7. Qué haría un etnohistoriador con esto

- **Más modelos documentales.** *Textos andinos* (Pärssinen y Kiviharju 2004, 2010) publica unas treinta
  transcripciones coloniales de quipus solo en su primer tomo. Nuestro método acepta cualquier modelo: cada transcripción con estructura
  numérica clara podría ser una firma nueva, probada con el mismo nulo y los mismos plantados.
- **Contexto de los candidatos.** Revisar el archivo de Inkawasi para QU0501 y la procedencia de QU0054 y QU0100.

## Fuentes

- Mori, J. de y H. A. Malpartida ([1549] 1967). Visita a los chupaychu. Extracto en inglés (trad. de Murra):
  https://worldhistorycommons.org/report-general-inspection-chupaychu
- Murra, J. V. (1982). "The Mit'a Obligations of Ethnic Groups to the Inka State". En *The Inca and Aztec States
  1400-1800*, pp. 240-243.
- Julien, C. J. (1988). "How Inca Decimal Administration Worked". *Ethnohistory* 35: 357-379.
- Urton, G. y A. Chu. "Accounting in the King's Storehouse: the Inkawasi Khipu Archive". *Latin American Antiquity*.
- Urton, G. (2001). "A Calendrical and Demographic Tomb Text from Northern Peru". *Latin American Antiquity*.
- Urton, G. (2003). *Signs of the Inka Khipu: Binary Coding in the Andean Knotted-String Records*. University of
  Texas Press.
- Pärssinen, M. y J. Kiviharju (eds.) (2004, 2010). *Textos andinos: corpus de textos khipu incaicos y coloniales*.
  Madrid y Helsinki: Instituto Iberoamericano de Finlandia y Universidad Complutense de Madrid.
- Rojas, A. (2026). "Quipu Huánuco" (ocho láminas). https://hackatonquipu.com/recursos/huanuco/presentation.pdf
- Hackatón del Quipu 2026: bases y guía del modelo (https://hackatonquipu.com/bases#modelo); charla de Alejo Rojas
  (27-nov); charlas del 28-nov.
- una propuesta pública, repo `propuesta_publica`, hallazgo H-005 (QU0244), verificado en nuestro corpus (rama `prueba-ab`).
