"""Fichas de evidencia (firma.md §8) para una lista de candidatos de la v2.

Uso: uv run python scripts/evidencia.py LISTA.csv N SALIDA.md "Título"
LISTA.csv necesita la columna `ficha` (QU0000#k) y debe estar ordenada. Los detalles del candidato
(variante, HA, HB, S1, S2) se toman de resultados_v2/fichas.csv.
"""

from __future__ import annotations

import csv
import sqlite3
import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
MED = RAIZ / "datos" / "corpus" / "medium" / "quipus.sqlite"
LAR = RAIZ / "datos" / "corpus" / "large" / "quipus.sqlite"


def cuerdas(qid: str, rec: int):
    with sqlite3.connect(MED) as con:
        return con.execute(
            "SELECT cord_id, total_value, value_status, color_pattern, okr_group_id FROM cord "
            "WHERE quipu_id=? AND record_index=? AND okr_level=1 ORDER BY recorded_order, cord_id",
            (qid, rec)).fetchall()


def anclajes(ids: list[str]) -> list[str]:
    out = []
    with sqlite3.connect(LAR) as con:
        for cid in ids:
            fuente, _, num = cid.split(":")
            tabla = "okr_cord" if fuente == "okr" else "as1_as9_cord"
            try:
                r = con.execute(f"SELECT ATTACHMENT_TYPE FROM {tabla} WHERE CORD_ID=?", (int(num),)).fetchone()
            except sqlite3.OperationalError:
                r = None
            out.append((r[0] if r and r[0] else "?"))
    return out


def resumen_anclaje(a: list[str]) -> str:
    c = {k: a.count(k) for k in sorted(set(a))}
    return ", ".join(f"{k}×{v}" for k, v in c.items())


def ficha_md(x: dict, meta: dict, puesto: int) -> str:
    qid, rec = x["quipu_id"], int(x["record_index"])
    cs = cuerdas(qid, rec)
    a0, a1 = map(int, x["det_HA"].split("-"))
    b0, b1 = map(int, x["det_HB"].split("-"))
    s1 = int(float(x["det_S1"])) if x.get("det_S1") else None
    s2 = int(float(x["det_S2"])) if x.get("det_S2") else None
    museo, proc, img = meta[qid]

    def fila_tabla(rango, nombre):
        vals = [cs[i - 1] for i in rango]
        v = " ".join("·" if c[1] is None else str(c[1]) for c in vals)
        col = " ".join(c[3] or "?" for c in vals)
        anc = resumen_anclaje(anclajes([c[0] for c in vals]))
        return f"| {nombre} | {rango[0]}-{rango[-1]} | {v} | {col} | {anc} |"

    filas = [fila_tabla(range(a0, a1 + 1), "Mitad A"), fila_tabla(range(b0, b1 + 1), "Mitad B")]
    if s1:
        filas.append(fila_tabla([s1], "Total S1"))
        filas.append(fila_tabla([s2], "Total S2"))
    p_g = x.get("p_ficha_grupos")
    lineas = [
        f"### {puesto}. {x['ficha']}, {proc or 'procedencia desconocida'}",
        "",
        f"- **Museo:** {museo}",
        f"- **Variante con mejor p:** {x['variante_min']} · nivel más estricto alcanzado: {x['nivel']}",
        f"- **p_ficha (nulo de cuerdas, corregido por la grilla):** {float(x['p_ficha']):.4f}"
        f" · q (BH): {float(x['q_ficha']):.4f}" if x.get("q_ficha") else None,
        f"- **p con nulo de grupos (exploratorio{', ' + x['fuente_p_grupos'] if x.get('fuente_p_grupos') else ''}):** {float(p_g):.4f}" if p_g else None,
        f"- **Clase de mitades (E2):** {x['clase']} (razón de largo {x['razon_largo']}, similitud {x['similitud']})"
        if x.get("clase") else None,
        f"- **Sumas:** A = {x['det_A']} · B = {x['det_B']} · d = {float(x['det_d']):.3f}"
        + (f" · e = {float(x['det_e']):.3f}" if s1 else ""),
        f"- **Cortes válidos** (bloque 1 = primeras k cuerdas de la mitad): A {{{x['det_cortes_a']}}} · B {{{x['det_cortes_b']}}}",
        f"- **Imagen:** {img}" if img else "- **Imagen:** no disponible",
        "",
        "| Parte | Cuerdas | Valores (· = sin valor) | Colores (Ascher) | Anclaje (R/V/U) |",
        "|---|---|---|---|---|",
        *filas,
        "",
    ]
    return "\n".join(l for l in lineas if l is not None)


def main():
    lista, n, salida, titulo = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    base = {x["ficha"]: x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv"))}
    with sqlite3.connect(MED) as con:
        meta = {q: (m or "", p or "", i or "") for q, m, p, i in
                con.execute("SELECT quipu_id, museum, provenance, image_url FROM quipu")}
    sel = list(csv.DictReader(open(lista)))[:n]
    partes = [f"# {titulo}", "",
              "Generado por `scripts/evidencia.py`. Valores de nivel 1, en orden registrado. Anclaje "
              "R = recto, V = verso, U = sin dato (Large, `ATTACHMENT_TYPE`). En el modelo de Huánuco "
              "todas las cuerdas son V.", ""]
    for i, s in enumerate(sel, 1):
        x = dict(base[s["ficha"]])
        x.update({k: v for k, v in s.items() if v not in (None, "")})
        partes.append(ficha_md(x, meta, i))
    Path(salida).write_text("\n".join(partes))
    print(f"{salida}: {len(sel)} fichas")


if __name__ == "__main__":
    main()
