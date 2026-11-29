"""X32: tamaño y formato. Pre-registro: README, Ronda 13."""
import csv
import json
from itertools import permutations
from math import comb
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas
from x30_x31_familias_local import perfil, sumas

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "x32_resultados"
TRAMOS = [(0, 30), (31, 60), (61, 100), (101, 200), (201, 10 ** 6)]
PERMS = np.array(list(permutations(range(6))))


def tabla(gs):
    G = len(gs)
    for L in range(3, G // 2 + 1):
        for i in range(G - 2 * L + 1):
            s = gs[i:i + L]
            if max(s) < 2:
                continue
            for j in range(i + L, G - L + 1):
                if gs[j:j + L] == s:
                    return True
    return False


def forma(P, T):
    return 1 - 0.5 * np.abs(P[..., None, :] - T).sum(-1)


def main():
    SAL.mkdir(exist_ok=True)
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
    fam = json.load(open(RAIZ / "exploratorio" / "x30_x31_resultados" / "resumen.json"))["x30"]["lista"]
    en_fam = {d for f in fam for d in f["fichas"]}
    T0 = np.array([perfil(modelo_rojas(), "rojas"), perfil(modelo_murra(), "murra")])
    T0 = T0 / T0.sum(1, keepdims=True)
    rng = np.random.default_rng([20261128, 32])
    falsos = []
    while len(falsos) < 30:
        pm = rng.permutation(6)
        if not (pm == np.arange(6)).all():
            falsos.append(pm)
    por_tramo = {f"{a}-{b if b < 10**6 else 'más'}": dict(fichas=0, tablas=0, en_familia=0) for a, b in TRAMOS}
    seis = []
    for x in ev:
        f = cargar_ficha(x["quipu_id"], int(x["record_index"]))
        n = int(x["n_cuerdas"])
        k = next(f"{a}-{b if b < 10**6 else 'más'}" for a, b in TRAMOS if a <= n <= b)
        por_tramo[k]["fichas"] += 1
        por_tramo[k]["tablas"] += tabla(list(f.group_sizes))
        por_tramo[k]["en_familia"] += x["ficha"] in en_fam
        S, ok = sumas(f)
        if len(S) == 6 and ok.all() and S.sum() > 0:
            Pp = S[PERMS] / S.sum()                          # 720 órdenes de sus grupos
            def pval(T):
                v = forma(Pp, T).max(-1)
                return float((v >= v[0] - 1e-12).mean()), float(v[0])
            p, fr = pval(T0)
            seis.append(dict(ficha=x["ficha"], procedencia=x["procedencia"], cuerdas=n, grupos=list(f.group_sizes),
                             forma=round(fr, 4), p_exacto=round(p, 4),
                             p_falsos=[pval(T0[:, pm])[0] for pm in falsos]))
    for v in por_tramo.values():
        v["prop_tablas"] = round(v["tablas"] / v["fichas"], 3) if v["fichas"] else None
    m = len(seis)
    k_real = sum(s["p_exacto"] <= 0.05 for s in seis)
    k_falsos = [sum(s["p_falsos"][i] <= 0.05 for s in seis) for i in range(30)]
    p_bin = sum(comb(m, i) * 0.05 ** i * 0.95 ** (m - i) for i in range(k_real, m + 1)) if m else None
    seis.sort(key=lambda s: (s["p_exacto"], -s["forma"]))
    for s in seis:
        del s["p_falsos"]
    res = dict(por_tramo=por_tramo,
               quipu_entero=dict(fichas_con_seis_grupos=m, p_le_005=k_real, esperado=round(0.05 * m, 1),
                                 p_binomial=None if p_bin is None else round(p_bin, 4),
                                 falsos_media=round(float(np.mean(k_falsos)), 1), falsos_max=int(max(k_falsos)),
                                 puesto_real_de_31=int(1 + sum(k >= k_real for k in k_falsos)), mejores=seis[:12]))
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
