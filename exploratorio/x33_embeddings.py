"""X33: embedding (PCA) de ventanas de 26 cuerdas. Pre-registro: README, rama experimento/embeddings."""
import csv
import json
import sys
import zlib
from collections import Counter
from math import comb
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "exploratorio"))
from x13_inyeccion import inyectar  # noqa: E402

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas  # noqa: E402

SAL = RAIZ / "exploratorio" / "x33_resultados"
L, N_PERM, SEM = 26, 200, 20261128
TOP5 = {"QU0271#1", "QU0485#1", "QU0155#1", "QU0501#1", "QU0411#1"}


def ventanas(values, sizes):
    """(n_ventanas, 78) y nº de cuerdas con valor por ventana."""
    n = len(values)
    if n < L:
        return np.zeros((0, 3 * L)), np.zeros(0)
    v = np.nan_to_num(values, nan=0.0)
    falta = np.isnan(values).astype(float)
    ini = np.zeros(n)
    ini[np.cumsum([0] + list(sizes))[:-1]] = 1.0
    idx = np.arange(n - L + 1)[:, None] + np.arange(L)
    V, F, G = v[idx], falta[idx], ini[idx]
    s = V.sum(1, keepdims=True)
    V = np.where(s > 0, V / np.where(s > 0, s, 1), 0.0)
    return np.concatenate([V, F, G], 1), L - F.sum(1)


class Emb:
    def __init__(self, X):
        self.mu = X.mean(0)
        _, S, Vt = np.linalg.svd(X - self.mu, full_matrices=False)
        var = S ** 2 / (S ** 2).sum()
        self.k = int(min(16, np.searchsorted(np.cumsum(var), 0.90) + 1))
        self.V = Vt[:self.k].T
        self.var = float(np.cumsum(var)[self.k - 1])

    def z(self, X):
        Z = (X - self.mu) @ self.V
        return Z / np.maximum(np.linalg.norm(Z, axis=1, keepdims=True), 1e-12)


def puntaje(emb, ref, values, sizes):
    W, _ = ventanas(values, sizes)
    return float((emb.z(W) @ ref).max()) if len(W) else -1.0


def p_valor(emb, ref, f, rng, n=N_PERM):
    obs = puntaje(emb, ref, f.values, f.group_sizes)
    if obs <= -1:
        return 1.0, obs
    sizes = np.array(f.group_sizes)
    ini = np.concatenate([[0], np.cumsum(sizes)])
    bloques = [np.arange(ini[g], ini[g + 1]) for g in range(len(sizes))]
    c = 0
    for _ in range(n):
        o = rng.permutation(len(sizes))
        idx = np.concatenate([bloques[g] for g in o])
        c += puntaje(emb, ref, f.values[idx], [int(sizes[g]) for g in o]) >= obs - 1e-12
    return (1 + c) / (n + 1), obs


def main():
    SAL.mkdir(exist_ok=True)
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
    fichas = [cargar_ficha(x["quipu_id"], int(x["record_index"])) for x in ev]
    proc = {x["quipu_id"] + "#" + x["record_index"]: x.get("procedencia", "") for x in ev}
    Ws, dueños, nval = [], [], []
    for f in fichas:
        W, nv = ventanas(f.values, f.group_sizes)
        Ws.append(W); dueños += [f.ficha_id] * len(W); nval.append(nv)
    X, nval, dueños = np.concatenate(Ws), np.concatenate(nval), np.array(dueños)
    emb = Emb(X)
    rojas, murra = modelo_rojas(), modelo_murra()
    ref = emb.z(ventanas(rojas.values, rojas.group_sizes)[0])[0]
    print(f"ventanas {len(X)} de {len(set(dueños))} fichas; k = {emb.k} ({emb.var:.2f} de la varianza)", flush=True)
    ctrl = dict(rojas=puntaje(emb, ref, rojas.values, rojas.group_sizes),
                murra=puntaje(emb, ref, murra.values, murra.group_sizes))

    # validación (mismos 60 huéspedes que X13)
    rng0 = np.random.default_rng(SEM)
    hues = [ev[i] for i in rng0.choice(len(ev), 60, replace=False)]
    rec = {}
    fp = []
    for x in hues:
        h = cargar_ficha(x["quipu_id"], int(x["record_index"]))
        s = zlib.crc32(h.ficha_id.encode())
        fp.append(p_valor(emb, ref, h, np.random.default_rng([SEM, 29, s, 0]))[0] <= 0.05)
        for lect, mod in (("rojas", rojas), ("murra", murra)):
            for si, sg in enumerate([0.0, 0.10, 0.20, 0.30]):
                f, _ = inyectar(h, mod, sg, np.random.default_rng([SEM, 13, s, 2, si, lect == "murra"]))
                p, _ = p_valor(emb, ref, f, np.random.default_rng([SEM, 29, s, 1, si, lect == "murra"]))
                rec.setdefault(f"{lect}@{sg:.2f}", []).append(p <= 0.05)
    rec = {k: round(float(np.mean(v)), 3) for k, v in rec.items()}
    fp = round(float(np.mean(fp)), 3)
    print("recuperación", rec, "falsas alarmas", fp, flush=True)

    # corpus
    filas = []
    for f in fichas:
        p, obs = p_valor(emb, ref, f, np.random.default_rng([SEM, 29, zlib.crc32(f.ficha_id.encode()), 9]))
        filas.append(dict(ficha=f.ficha_id, procedencia=proc.get(f.ficha_id, ""), similitud=round(obs, 4), p=p))
    con = [r for r in filas if r["similitud"] > -1]
    k5 = sum(r["p"] <= 0.05 for r in con)
    n = len(con)
    p_bin = sum(comb(n, i) * 0.05 ** i * 0.95 ** (n - i) for i in range(k5, n + 1))
    con.sort(key=lambda r: (r["p"], -r["similitud"]))
    top5 = [r["ficha"] for r in con[:5]]

    # descubrimiento (a): k-medias
    Z = emb.z(X)
    rng = np.random.default_rng(SEM)
    C = Z[rng.choice(len(Z), 8, replace=False)]
    for _ in range(30):
        lab = np.argmax(Z @ C.T, 1)
        C = np.array([Z[lab == j].mean(0) if (lab == j).any() else C[j] for j in range(8)])
        C /= np.linalg.norm(C, axis=1, keepdims=True)
    base = Counter(proc.get(d, "") or "?" for d in dueños)
    grupos = []
    for j in range(8):
        m = lab == j
        cnt = Counter(proc.get(d, "") or "?" for d in dueños[m])
        enr = sorted(((cnt[s] / m.sum()) / (base[s] / len(dueños)), s, cnt[s]) for s in cnt if cnt[s] >= 30)[::-1][:3]
        prof = X[m].mean(0)
        grupos.append(dict(grupo=j, ventanas=int(m.sum()), fichas=int(len(set(dueños[m]))),
                           falta_media=round(float(prof[L:2 * L].mean()), 3),
                           inicios_de_grupo=round(float(prof[2 * L:].sum()), 2),
                           valor_max_medio=round(float(X[m][:, :L].max(1).mean()), 3),
                           sitios_sobrerrepresentados=[dict(sitio=s, veces=round(e, 2), ventanas=c) for e, s, c in enr],
                           contiene_huanuco=bool(np.argmax(C @ ref) == j)))

    # descubrimiento (b): ventanas casi idénticas entre quipus distintos
    ok = nval >= 20
    Zo, Do = Z[ok].astype(np.float32), dueños[ok]
    Xo = X[ok]
    qid = np.array([d.split("#")[0] for d in Do])
    pares = {}
    for a in range(0, len(Zo), 1500):
        S = Zo[a:a + 1500] @ Zo.T
        ii, jj = np.nonzero(S >= 0.99)
        for i, j in zip(ii + a, jj):
            if i < j and qid[i] != qid[j]:
                # coseno en el espacio original de valores (no solo en el embedding)
                va, vb = Xo[i, :L], Xo[j, :L]
                cos = float(va @ vb / max(np.linalg.norm(va) * np.linalg.norm(vb), 1e-12))
                key = (Do[i], Do[j])
                if cos >= 0.99 and (key not in pares or pares[key] < cos):
                    pares[key] = cos
    top_pares = sorted(pares.items(), key=lambda t: -t[1])[:20]

    res = dict(ventanas=int(len(X)), fichas_con_ventanas=int(len(set(dueños))), k=emb.k, varianza=round(emb.var, 3),
               controles={k: round(v, 4) for k, v in ctrl.items()}, recuperacion=rec, falsas_alarmas=fp,
               corpus=dict(con_ventanas=n, p_le_005=k5, esperado=round(0.05 * n, 1), p_binomial=round(p_bin, 4),
                           top5=top5, coincide_con_oficial=sorted(set(top5) & TOP5),
                           top10=con[:10], oficiales={r["ficha"]: r for r in con if r["ficha"] in TOP5}),
               valido=bool(rec.get("rojas@0.10", 0) >= 0.80 and fp <= 0.05),
               kmedias=grupos,
               pares_entre_quipus=dict(n=len(pares), quipus_distintos=len({a.split("#")[0] for k in pares for a in k}),
                                       top=[dict(a=a, b=b, coseno=round(c, 4)) for (a, b), c in top_pares]))
    with open(SAL / "corpus.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(con[0]))
        w.writeheader(); w.writerows(con)
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps({k: v for k, v in res.items() if k not in ("kmedias",)}, indent=2, ensure_ascii=False)[:4000])


if __name__ == "__main__":
    main()
