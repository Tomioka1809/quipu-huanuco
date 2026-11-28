"""X16: especificidad con modelos falsos (permutaciones de las seis sumas de Huánuco). Pre-registro: README, Ronda 4."""
import csv
import json
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu

from quipu_huanuco.cargar import cargar_ficha
from quipu_huanuco.firma_v3 import OBJETIVO, puntaje

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "x16_resultados"
OBJS = sorted(set(permutations(OBJETIVO.tolist())))          # 180, el real incluido
REAL = OBJS.index(tuple(OBJETIVO.tolist()))
CANDIDATOS = ["QU0100#1", "QU0054#1", "QU0501#1", "QU0271#1", "QU0411#1", "QU0155#1", "QU0244#1"]


def rango(ficha):
    q, r = ficha.split("#")
    f = cargar_ficha(q, int(r))
    s = np.array([puntaje(f.values, f.group_sizes, W=[1.0], objetivo=o)[0] for o in OBJS])
    # rango del real: 1 + número de modelos falsos que calzan estrictamente mejor (empates a favor del real)
    return ficha, int(1 + (s > s[REAL] + 1e-12).sum()), float(s[REAL]), float(np.sort(s)[-1])


def main():
    SAL.mkdir(exist_ok=True)
    v3 = list(csv.DictReader(open(RAIZ / "resultados_v3" / "fichas.csv", encoding="utf-8")))
    con = [x["ficha"] for x in v3 if float(x["S"]) > 0]
    with ProcessPoolExecutor(14) as ex:
        res = list(ex.map(rango, con))
    r = {f: dict(rango=k, forma_real=round(a, 4), mejor_forma=round(b, 4)) for f, k, a, b in res}
    base = np.array([v["rango"] for v in r.values()])
    top5 = np.array([r[f]["rango"] for f in CANDIDATOS[:5]])
    u = mannwhitneyu(top5, base, alternative="less")
    out = dict(n_modelos=len(OBJS), fichas=len(con),
               candidatos={f: dict(**r[f], especifico=r[f]["rango"] <= 9) for f in CANDIDATOS},
               base=dict(mediana=float(np.median(base)), frac_especifico=round(float((base <= 9).mean()), 3)),
               top5_mediana=float(np.median(top5)), mann_whitney_p=float(u.pvalue))
    with open(SAL / "rangos.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["ficha", "rango_real", "forma_real", "mejor_forma"])
        for f, v in sorted(r.items(), key=lambda kv: kv[1]["rango"]):
            w.writerow([f, v["rango"], v["forma_real"], v["mejor_forma"]])
    (SAL / "resumen.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
