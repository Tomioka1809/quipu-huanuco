"""X20: v3-forma con datos limpios (sin cuerdas superiores; rotas o cortadas = sin valor). Pre-registro: README, Ronda 5."""
import csv
import json
import sqlite3
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import CORPUS, _ficha_desde_filas
from quipu_huanuco.firma_v3 import nulo_grupos, p_valor, puntaje

RAIZ = Path(__file__).resolve().parents[1]
LARGE = RAIZ / "datos" / "corpus" / "large" / "quipus.sqlite"
SAL = RAIZ / "exploratorio" / "x20_resultados"
_ROTAS = None


def rotas():
    global _ROTAS
    if _ROTAS is None:
        lg = sqlite3.connect(LARGE)
        _ROTAS = {f"okr:cord:{c}" for (c,) in lg.execute(
            "SELECT CORD_ID FROM okr_cord WHERE upper(trim(TERMINATION)) IN ('B','C')")}
    return _ROTAS


def cargar_limpia(q, r):
    with sqlite3.connect(CORPUS) as con:
        filas = con.execute(
            "SELECT cord_id, total_value, value_status, color_pattern, okr_group_id, okr_classification FROM cord "
            "WHERE quipu_id=? AND record_index=? AND okr_level=1 ORDER BY recorded_order, cord_id", (q, r)).fetchall()
    R = rotas()
    out, n_sup, n_rot = [], 0, 0
    for cid, v, s, c, g, cl in filas:
        if (cl or "").strip().upper() == "T":
            n_sup += 1
            continue
        if cid in R and s == "available":
            s, n_rot = "broken", n_rot + 1
        out.append((v, s, c, g))
    return _ficha_desde_filas(f"{q}#{r}", out), n_sup, n_rot


def una(args):
    q, r = args
    f, n_sup, n_rot = cargar_limpia(q, r)
    if len(f.group_sizes) < 4 or f.n < 10:
        return dict(ficha=f.ficha_id, S=0.0, p=1.0, sup=n_sup, rotas=n_rot)
    s, d = puntaje(f.values, f.group_sizes, W=[1.0], detalle=True)
    if d is None:
        return dict(ficha=f.ficha_id, S=0.0, p=1.0, sup=n_sup, rotas=n_rot)
    nu = nulo_grupos(f, 1000, W=[1.0], rng=np.random.default_rng([20261128, 20, zlib.crc32(f.ficha_id.encode())]))
    return dict(ficha=f.ficha_id, S=round(float(s[0]), 5), p=float(p_valor(s, nu)[0]), sup=n_sup, rotas=n_rot,
                sumas=[int(x) for x in d.sumas])


def main():
    SAL.mkdir(exist_ok=True)
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv", encoding="utf-8")) if x["evaluable"] == "True"]
    proc = {x["ficha"]: x["procedencia"] for x in ev}
    with ProcessPoolExecutor(14) as ex:
        filas = list(ex.map(una, [(x["quipu_id"], int(x["record_index"])) for x in ev], chunksize=4))
    for x in filas:
        x["procedencia"] = proc[x["ficha"]]
    sel = sorted([x for x in filas if x["p"] <= 0.05 and x["S"] > 0], key=lambda x: (-x["S"], x["p"]))
    original = ["QU0100#1", "QU0054#1", "QU0501#1", "QU0271#1", "QU0411#1"]
    top = [x["ficha"] for x in sel[:5]]
    con = [x for x in filas if x["S"] > 0]
    res = dict(cuerdas_superiores_quitadas=sum(x["sup"] for x in filas),
               cuerdas_rotas_sin_valor=sum(x["rotas"] for x in filas),
               con_candidato=len(con), p_le_005=sum(x["p"] <= 0.05 for x in con),
               esperado=round(0.05 * len(con), 1),
               top5=sel[:5], sexto=sel[5] if len(sel) > 5 else None,
               se_mantienen=[f for f in original if f in top],
               original=[dict(ficha=f, **{k: v for k, v in next(x for x in filas if x["ficha"] == f).items()
                                          if k in ("S", "p", "rotas")}) for f in original])
    with open(SAL / "fichas.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["ficha", "procedencia", "S", "p", "sup", "rotas", "sumas"])
        w.writeheader()
        w.writerows(sorted(filas, key=lambda x: (x["p"], -x["S"])))
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
