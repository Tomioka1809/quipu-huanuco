"""E3b: vecinos de QU1001 con rasgos de la lógica del modelo. Pre-registro en exploratorio/README.md."""
import csv
import json
from math import comb
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "e3b_resultados"
SAL.mkdir(parents=True, exist_ok=True)
NOMBRES = ["frac_grupos_1", "cv_tamano", "decreciente", "balance_sumas", "mag_sueltas", "sueltas_iguales",
           "contraste_color"]
TOP5 = ["QU0485#1", "QU0392#1", "QU0431#1", "QU0501#1", "QU0231#1"]


def rasgos(f):
    gs = np.array(f.group_sizes)
    ini = np.concatenate([[0], np.cumsum(gs)])
    G = [f.values[ini[g]:ini[g + 1]] for g in range(len(gs))]
    C = [f.colors[ini[g]:ini[g + 1]] for g in range(len(gs))]
    dec, n_dec = 0, 0
    for v in G:
        if len(v) >= 2 and np.isfinite(v).all():
            dec += int((v[:-1] >= v[1:]).sum())
            n_dec += len(v) - 1
    sumas = [v.sum() if len(v) >= 2 and np.isfinite(v).all() else None for v in G]
    bal = [abs(a - b) / max(a, b) for a, b in zip(sumas, sumas[1:])
           if a is not None and b is not None and max(a, b) > 0]
    sueltas = [v[0] for v in G if len(v) == 1 and np.isfinite(v[0])]
    grandes = [s for s in sumas if s is not None and s > 0]
    mag = float(np.median(sueltas) / np.median(grandes)) if sueltas and grandes else 0.0
    pares = [(G[i][0], G[i + 1][0]) for i in range(len(G) - 1) if len(G[i]) == 1 and len(G[i + 1]) == 1
             and np.isfinite(G[i][0]) and np.isfinite(G[i + 1][0])]
    iguales = float(np.mean([a == b for a, b in pares])) if pares else 0.0
    fr = [(C[i][-1], C[i + 1][0]) for i in range(len(C) - 1) if C[i][-1] and C[i + 1][0]]
    contraste = float(np.mean([a != b for a, b in fr])) if fr else np.nan
    return np.array([np.mean(gs == 1), gs.std() / gs.mean(), dec / n_dec if n_dec else np.nan,
                     float(np.median(bal)) if bal else np.nan, mag, iguales, contraste])


def main():
    fichas = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv"))
              if x["evaluable"] == "True" and int(x["n_con_valor"]) / int(x["n_cuerdas"]) >= 0.8]
    ids, R = [], []
    for x in fichas:
        r = rasgos(cargar_ficha(x["quipu_id"], int(x["record_index"])))
        if np.isfinite(r).all():
            ids.append(x)
            R.append(r)
    R = np.array(R)
    med = np.median(R, 0)
    iqr = np.subtract(*np.percentile(R, [75, 25], 0))
    iqr = np.where(iqr > 0, iqr, R.std(0) + 1e-9)
    z = lambda X: np.clip((X - med) / iqr, -3, 3)
    Z = z(R)
    ref_r = z(rasgos(modelo_rojas()))
    raw_m = rasgos(modelo_murra())
    m_ok = np.isfinite(raw_m)
    ref_m = z(np.where(m_ok, raw_m, 0))
    d_r = np.linalg.norm(Z - ref_r, axis=1)
    d_m = np.linalg.norm((Z - ref_m)[:, m_ok], axis=1)
    rank = (np.argsort(np.argsort(d_r)) + np.argsort(np.argsort(d_m))) / 2
    orden = np.argsort(rank)
    N = len(ids)

    # (a) vecindario real: media de distancia a los 10 más cercanos (Rojas) frente a rasgos permutados
    rng = np.random.default_rng(20261128)
    k10 = np.sort(d_r)[:10].mean()
    nulo = np.empty(1000)
    for i in range(1000):
        Zp = np.column_stack([rng.permutation(Z[:, j]) for j in range(Z.shape[1])])
        nulo[i] = np.sort(np.linalg.norm(Zp - ref_r, axis=1))[:10].mean()
    p_a = (1 + (nulo <= k10).sum()) / 1001

    # (b) coincidencias
    e4b = {r["ficha"] for r in csv.DictReader(open(RAIZ / "exploratorio" / "e4b_resultados" / "lista.csv"))}
    en_e4b = np.array([x["ficha"] in e4b for x in ids])
    en_v2 = np.array([x["pasa_alguna"] == "True" for x in ids])

    def hiper(k, K, n=30):
        return sum(comb(K, i) * comb(N - K, n - i) for i in range(k, min(K, n) + 1)) / comb(N, n)
    top30 = orden[:30]
    b = dict(e4b=dict(k=int(en_e4b[top30].sum()), K=int(en_e4b.sum()),
                      esperado=round(30 * en_e4b.sum() / N, 2), p=round(hiper(int(en_e4b[top30].sum()),
                                                                               int(en_e4b.sum())), 4)),
             v2=dict(k=int(en_v2[top30].sum()), K=int(en_v2.sum()),
                     esperado=round(30 * en_v2.sum() / N, 2), p=round(hiper(int(en_v2[top30].sum()),
                                                                              int(en_v2.sum())), 4)))

    # (c) percentil de los 5 del embudo
    pos = {x["ficha"]: int(np.where(orden == i)[0][0]) + 1 for i, x in enumerate(ids)}
    pct = np.array([(pos[f] - 0.5) / N for f in TOP5 if f in pos])
    obs_c = pct.mean()
    sims = np.array([rng.choice(N, len(pct), replace=False).mean() + 0.5 for _ in range(10_000)]) / N
    p_c = (1 + (sims <= obs_c).sum()) / 10_001

    tabla = [dict(puesto=i + 1, ficha=ids[j]["ficha"], procedencia=ids[j]["procedencia"],
                  d_rojas=round(float(d_r[j]), 3), d_murra=round(float(d_m[j]), 3),
                  pasa_v2=bool(en_v2[j]), en_e4b=bool(en_e4b[j]),
                  **{n: round(float(R[j, k]), 3) for k, n in enumerate(NOMBRES)})
             for i, j in enumerate(orden)]
    res = dict(fichas=N, rasgos_rojas=dict(zip(NOMBRES, [round(float(v), 3) for v in rasgos(modelo_rojas())])),
               rasgos_murra=dict(zip(NOMBRES, [None if not np.isfinite(v) else round(float(v), 3)
                                               for v in raw_m])),
               a_vecindario=dict(media_10_vecinos=round(float(k10), 3), nulo_media=round(float(nulo.mean()), 3),
                                 p=round(float(p_a), 4)),
               b_coincidencia_top30=b,
               c_embudo=dict(puestos={f: pos.get(f) for f in TOP5}, percentil_medio=round(float(obs_c), 3),
                             p=round(float(p_c), 4)),
               corrobora=bool(b["e4b"]["p"] <= 0.05 or p_c <= 0.05),
               top15=tabla[:15])
    with open(SAL / "ranking.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(tabla[0]))
        w.writeheader()
        w.writerows(tabla)
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps({k: v for k, v in res.items() if k != "top15"}, indent=2, ensure_ascii=False))
    for t in tabla[:15]:
        print(t["puesto"], t["ficha"], t["procedencia"], t["d_rojas"], t["d_murra"], t["pasa_v2"], t["en_e4b"])


if __name__ == "__main__":
    main()
