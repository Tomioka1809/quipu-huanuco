# Hackatón del Quipu 2026: recursos

Descargado el 2026-11-27 desde https://hackatonquipu.com/bases#recursos

```
datos/
  huanuco_QU1001/   modelo de referencia (reconstrucción de Huánuco, 1549)
    cords.csv                 cuerdas del modelo: orden, valor, color, subsidiarias
    quipus.csv                metadatos del quipu QU1001
    quipus.sqlite             lo mismo en SQLite
    model_group_spacing.csv   7 grupos del modelo y su espaciado (ilustrativo)
    diagram-es.png            diagrama simplificado del modelo
  corpus/           repo open-quipu/quipus, commit 00f56d7 (el que enlazan las bases)
    small/          37.526 cuerdas de nivel 1 (orden, valor, color, grupo, espaciado)
    medium/         600 quipus, 52.706 cuerdas, todos los niveles  <- el principal
    large/          medium + tablas originales OKR (csv/) + registro KH
    README.md       documentación del esquema (leer antes de consultar)
docs/
  bases-y-reglas.md             bases oficiales
  guia-reconstruir-un-quipu.pdf guía de la organización (2 págs.)
lecturas/
  visita_1549_chupaychu.md                extracto de la visita de 1549 (World History Commons)
  murra_la_mita_al_tawantinsuyu_1983.pdf  Murra, sobre la mit'a y las waranqas (Chungara)
marca/quipu-brand-kit/  logos para las slides
```

## Notas
- Checksums del corpus verificados (`sha256sum -c SHA256SUMS`): 46/46 OK.
- Commit `00f56d7` del 27-nov 20:25, más nuevo que el `3b88bc3` citado antes. Añade el espaciado de grupos en Small.
- Celda vacía en un CSV ≠ 0. Para distinguir NULL de cadena vacía, usar SQLite.
- Las bases prohíben redistribuir el dataset: `datos/` va en el `.gitignore` del repo de entrega.
- Sin descargar (no son archivos): Cornell Quipu, Khipu Field Guide, Harvard KDB (archive.org), DOI de Zenodo 10.5281/zenodo.18025748.
