"""X1': ¿pasar la v2 depende del catalogador o de la completitud de la transcripción? Pre-registro en README.

Logística: pasa_alguna ~ log(cuerdas) + frac_valor + frac_nudo_U + frac_torsion_U + catalogador (dummies).
Razón de verosimilitud por bloque (catalogador; completitud = frac_valor, frac_nudo_U, frac_torsion_U).
"""
import csv
import json
import math
import sqlite3
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
LARGE = RAIZ / "datos" / "corpus" / "large" / "quipus.sqlite"
SAL = RAIZ / "exploratorio" / "x1_resultados"
SAL.mkdir(parents=True, exist_ok=True)


def chi2_sf(x, k):
    """P(chi2_k >= x) por la gamma incompleta regularizada (Numerical Recipes)."""
    a, x2 = k / 2.0, x / 2.0
    if x2 <= 0:
        return 1.0
    if x2 < a + 1:  # serie
        s = term = 1.0 / a
        n = a
        for _ in range(500):
            n += 1
            term *= x2 / n
            s += term
        return 1.0 - s * math.exp(-x2 + a * math.log(x2) - math.lgamma(a))
    b, c, d = x2 + 1 - a, 1e300, 1 / (x2 + 1 - a)  # fracción continua
    h = d
    for i in range(1, 500):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = 1 / d if abs(d) > 1e-300 else 1e300
        c = b + an / c
        h *= d * c
    return math.exp(-x2 + a * math.log(x2) - math.lgamma(a)) * h


def logit_ll(X, y, iters=100):
    w = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ w))
        g = X.T @ (y - p)
        H = X.T @ (X * (p * (1 - p))[:, None]) + 1e-6 * np.eye(X.shape[1])
        step = np.linalg.solve(H, g)
        w += step
        if np.abs(step).max() < 1e-9:
            break
    p = np.clip(1 / (1 + np.exp(-X @ w)), 1e-12, 1 - 1e-12)
    return float((y * np.log(p) + (1 - y) * np.log(1 - p)).sum()), w


def main():
    db = sqlite3.connect(LARGE)
    alias = dict(db.execute("SELECT quipu_id, alias FROM quipu"))
    nudo_u = {q: u / t for q, u, t in db.execute(
        "SELECT quipu_id, SUM(DIRECTION IS NULL OR DIRECTION IN ('', 'U')), COUNT(*) FROM okr_knot GROUP BY quipu_id")}
    tors_u = {q: u / t for q, u, t in db.execute(
        "SELECT quipu_id, SUM(TWIST IS NULL OR TWIST IN ('', 'U')), COUNT(*) FROM okr_cord GROUP BY quipu_id")}
    e4b = {r["ficha"] for r in csv.DictReader(open(RAIZ / "exploratorio" / "e4b_resultados" / "lista.csv"))}
    top5 = {"QU0485#1", "QU0392#1", "QU0431#1", "QU0501#1", "QU0231#1"}
    filas = []
    for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")):
        if x["evaluable"] != "True":
            continue
        q = x["quipu_id"]
        filas.append(dict(ficha=x["ficha"], cat=(alias.get(q) or "??")[:2], logn=math.log(int(x["n_cuerdas"])),
                          frac_valor=int(x["n_con_valor"]) / int(x["n_cuerdas"]),
                          nudo_u=nudo_u.get(q, 1.0), tors_u=tors_u.get(q, 1.0),
                          pasa=float(x["pasa_alguna"] == "True"), e4b=x["ficha"] in e4b, top5=x["ficha"] in top5))
    cats = sorted({f["cat"] for f in filas})
    ref = max(cats, key=lambda c: sum(f["cat"] == c for f in filas))
    dums = [c for c in cats if c != ref]
    y = np.array([f["pasa"] for f in filas])
    base = np.array([[1, f["logn"]] for f in filas])
    comp = np.array([[f["frac_valor"], f["nudo_u"], f["tors_u"]] for f in filas])
    cat = np.array([[float(f["cat"] == c) for c in dums] for f in filas])
    ll_full, w = logit_ll(np.hstack([base, comp, cat]), y)
    ll_sin_cat, _ = logit_ll(np.hstack([base, comp]), y)
    ll_sin_comp, _ = logit_ll(np.hstack([base, cat]), y)
    ll_sin_n, _ = logit_ll(np.hstack([base[:, :1], comp, cat]), y)
    lr = lambda a, b, k: dict(LR=round(2 * (a - b), 3), gl=k, p=round(chi2_sf(2 * (a - b), k), 4))

    def desc(sel):
        g = [f for f in filas if sel(f)]
        return dict(n=len(g), cuerdas_mediana=round(float(np.median([math.exp(f["logn"]) for f in g])), 1),
                    frac_valor=round(float(np.mean([f["frac_valor"] for f in g])), 3),
                    nudo_u=round(float(np.mean([f["nudo_u"] for f in g])), 3),
                    tors_u=round(float(np.mean([f["tors_u"] for f in g])), 3),
                    catalogador={c: sum(f["cat"] == c for f in g) for c in cats})

    res = dict(
        n=len(filas), categoria_referencia=ref,
        bloque_catalogador=lr(ll_full, ll_sin_cat, len(dums)),
        bloque_completitud=lr(ll_full, ll_sin_comp, 3),
        tamano_logn=lr(ll_full, ll_sin_n, 1),
        coeficientes=dict(zip(["intercepto", "log_cuerdas", "frac_valor", "nudo_U", "torsion_U"] + dums,
                              [round(float(v), 3) for v in w])),
        tasa_pasa_por_catalogador={c: f"{int(sum(f['pasa'] for f in filas if f['cat'] == c))}/"
                                      f"{sum(f['cat'] == c for f in filas)}" for c in cats},
        pasan_v2=desc(lambda f: f["pasa"] == 1), no_pasan=desc(lambda f: f["pasa"] == 0),
        lista_e4b=desc(lambda f: f["e4b"]), top5_embudo=desc(lambda f: f["top5"]),
    )
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
