"""E4b: lista de candidatos con mitades NO paralelas, ordenada por p con nulo de grupos de E5.

Reemplaza a E4, invalidada por el bug de redondeo de E1. Para cada ficha toma la variante del mínimo de E5 y
reconstruye el mejor candidato NO paralelo de esa variante (mismo criterio de paralelismo que E5).
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e5_no_paralelas import no_paralelo  # noqa: E402

from quipu_huanuco.cargar import cargar_ficha  # noqa: E402
from quipu_huanuco.firma_v2 import MIN_BLOQUE, _rel, estructura  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "e4b_resultados"
SAL.mkdir(parents=True, exist_ok=True)


def detalle_np(f, variante):
    nivel, t = variante.split("@")
    t = float(t)
    mejor = None
    for par, tots in estructura(f.group_sizes):
        HA, HB = f.values[par.a0:par.a1], f.values[par.b0:par.b1]
        if np.isnan(HA).any() or np.isnan(HB).any() or not no_paralelo(HA[None], HB[None])[0]:
            continue
        sA, sB = HA.sum(), HB.sum()
        ops = [(None, None)] if nivel == "N3" else [(x.s1, x.s2) for x in tots if nivel == "N2" or x.n1]
        for s1, s2 in ops:
            S1 = f.values[s1] if s1 is not None else 0.0
            S2 = f.values[s2] if s2 is not None else 0.0
            if np.isnan(S1) or np.isnan(S2):
                continue
            A, B = sA + S1, sB + S2
            d = float(_rel(np.array(A), np.array(B)))
            e = float(_rel(np.array(S1), np.array(S2))) if s1 is not None else 0.0
            la = S1 if s1 is not None else -np.inf
            lb = S2 if s2 is not None else -np.inf
            ca = [k for k in range(MIN_BLOQUE, len(HA) - 1) if HA[:k].sum() > HA[k:].sum() > la]
            cb = [k for k in range(MIN_BLOQUE, len(HB) - 1) if HB[:k].sum() > HB[k:].sum() > lb]
            if not ca or not cb or d > t or e > t:
                continue
            sc = 1 - d if nivel == "N3" else 1 - (d + e) / 2
            if mejor is None or sc > mejor["det_puntaje"]:
                mejor = dict(det_puntaje=sc, det_d=d, det_e=e, det_A=A, det_B=B,
                             det_HA=f"{par.a0 + 1}-{par.a1}", det_HB=f"{par.b0 + 1}-{par.b1}",
                             det_S1=(s1 + 1) if s1 is not None else "", det_S2=(s2 + 1) if s2 is not None else "",
                             det_valS1=S1 if s1 is not None else "", det_valS2=S2 if s2 is not None else "",
                             det_cortes_a=" ".join(map(str, ca)), det_cortes_b=" ".join(map(str, cb)),
                             det_sumHA=sA, det_sumHB=sB)
    return mejor


e5 = list(csv.DictReader(open(RAIZ / "exploratorio" / "e5_resultados" / "fichas_grupos.csv")))
out = []
for x in e5:
    qid, rec = x["ficha"].split("#")
    f = cargar_ficha(qid, int(rec))
    det = detalle_np(f, x["variante"])
    if det is None:
        continue
    a0, a1 = map(int, det["det_HA"].split("-"))
    b0, b1 = map(int, det["det_HB"].split("-"))
    HA, HB = f.values[a0 - 1:a1], f.values[b0 - 1:b1]
    m = min(len(HA), len(HB))
    sim = 1 - np.abs(HA[:m] - HB[:m]).sum() / (HA[:m] + HB[:m]).sum()
    out.append(dict(ficha=x["ficha"], procedencia=x["procedencia"], variante_min=x["variante"],
                    p_ficha_grupos=float(x["p_ficha"]), fuente_p_grupos="E5, mitades no paralelas",
                    razon_largo=round(max(len(HA), len(HB)) / min(len(HA), len(HB)), 3),
                    similitud=round(float(sim), 3), clase="no paralelo", **det))
with open(SAL / "lista.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)
res = [dict(puesto=i + 1, ficha=o["ficha"], procedencia=o["procedencia"], variante=o["variante_min"],
            p_grupos=round(o["p_ficha_grupos"], 4), A=o["det_A"], B=o["det_B"], d=round(o["det_d"], 3),
            totales=(o["det_valS1"], o["det_valS2"]), razon_largo=o["razon_largo"], similitud=o["similitud"])
       for i, o in enumerate(out[:10])]
(SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
for r in res:
    print(r)
