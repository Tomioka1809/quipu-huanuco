"""X17: auditoría física en la edición Large de las cuerdas de cada candidato. Pre-registro: README, Ronda 4."""
import csv
import json
import sqlite3
from pathlib import Path

from quipu_huanuco.cargar import CORPUS, cargar_ficha
from quipu_huanuco.firma_v3 import puntaje

RAIZ = Path(__file__).resolve().parents[1]
LARGE = RAIZ / "datos" / "corpus" / "large" / "quipus.sqlite"
SAL = RAIZ / "exploratorio" / "x17_resultados"
CANDIDATOS = ["QU0100#1", "QU0054#1", "QU0501#1", "QU0271#1", "QU0411#1", "QU0155#1", "QU0244#1"]


def ids_nivel1(con, q, r):
    return [x[0] for x in con.execute(
        "SELECT cord_id FROM cord WHERE quipu_id=? AND record_index=? AND okr_level=1 ORDER BY recorded_order, cord_id",
        (q, r))]


def banderas(lg, okr_ids):
    if not okr_ids:
        return dict(n=0, rotas=0, dir_incierta=0, notas=0, detalle_notas=[])
    ph = ",".join("?" * len(okr_ids))
    cords = lg.execute(f"SELECT CORD_ID, TERMINATION, CORD_NOTES FROM okr_cord WHERE CORD_ID IN ({ph})", okr_ids).fetchall()
    knots = lg.execute(f"SELECT CORD_ID, DIRECTION FROM okr_knot WHERE CORD_ID IN ({ph})", okr_ids).fetchall()
    rotas = sum((t or "").strip().upper() in ("B", "C") for _, t, _ in cords)
    notas = [(c, n.strip()) for c, _, n in cords if n and n.strip()]
    inc = len({c for c, d in knots if (d or "").strip().upper() in ("", "U")})
    return dict(n=len(cords), rotas=rotas, dir_incierta=inc, notas=len(notas), detalle_notas=notas)


def main():
    SAL.mkdir(exist_ok=True)
    md, lg = sqlite3.connect(CORPUS), sqlite3.connect(LARGE)
    # línea base: todas las cuerdas de nivel 1 de las fichas evaluables
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv", encoding="utf-8")) if x["evaluable"] == "True"]
    todos = []
    for x in ev:
        todos += [int(c.split(":")[-1]) for c in ids_nivel1(md, x["quipu_id"], int(x["record_index"])) if c.startswith("okr:cord:")]
    b = {"n": 0, "rotas": 0, "dir_incierta": 0, "notas": 0}
    for i in range(0, len(todos), 900):
        bb = banderas(lg, todos[i:i + 900])
        for k in b:
            b[k] += bb[k]
    base = {k: round(b[k] / b["n"], 4) for k in ("rotas", "dir_incierta", "notas")} | {"n_cuerdas": b["n"]}

    out = {}
    for f in CANDIDATOS:
        q, r = f.split("#")
        fi = cargar_ficha(q, int(r))
        _, d = puntaje(fi.values, fi.group_sizes, W=[1.0], detalle=True)
        ids = ids_nivel1(md, q, int(r))
        pos = []
        for k in "ABCD":
            a, z = d.pos[k]
            pos += list(range(a, z + 1))
        pos += [d.pos["S1"], d.pos["S2"]]
        okr = [int(ids[p - 1].split(":")[-1]) for p in pos if ids[p - 1].startswith("okr:cord:")]
        fl = banderas(lg, okr)
        meta = lg.execute("SELECT CONDITIONOFKHIPU, COMPLETE, NOTES, MUSEUM_NAME, PROVENANCE FROM okr_khipu_main WHERE quipu_id=?",
                          (q,)).fetchone()
        out[f] = dict(cuerdas_bloques=len(pos), auditadas=fl["n"], rotas_o_cortadas=fl["rotas"],
                      nudos_direccion_incierta=fl["dir_incierta"], notas_cuerda=fl["detalle_notas"],
                      estado_quipu=meta[0] if meta else None, completo=meta[1] if meta else None,
                      notas_quipu=meta[2] if meta else None,
                      en_duda_por_roturas=fl["rotas"] > 0)
    res = dict(linea_base=base, candidatos=out)
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
