"""X30 (familias de formato) y X31 (firma local de la costa). Pre-registro: README, Ronda 12."""
import csv
import json
import sys
import zlib
from itertools import permutations
from math import comb
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "exploratorio"))
from x29_embeddings import Emb, L, ventanas  # noqa: E402

from quipu_huanuco.cargar import Ficha, cargar_ficha, modelo_murra, modelo_rojas  # noqa: E402

SAL = RAIZ / "exploratorio" / "x30_x31_resultados"
SEM = 20261128
CANDIDATOS = ["QU0271#1", "QU0485#1", "QU0155#1", "QU0501#1", "QU0411#1", "QU0100#1", "QU0054#1", "QU0244#1"]
SEG = {"rojas": [(6, 10), (10, 12), (12, 13), (13, 17), (17, 18), (18, 21)],
       "murra": [(8, 10), (10, 12), (12, 13), (13, 17), (17, 18), (18, 21)]}
SIZES = [4, 2, 1, 4, 1, 3]


def perfil(m, lect):
    return np.array([np.nansum(m.values[a:b]) for a, b in SEG[lect]], float)


def bloque(m, lect):
    """Valores de las cuerdas de las seis categorías, en orden, y tamaños de grupo."""
    idx = np.concatenate([np.arange(a, b) for a, b in SEG[lect]])
    return m.values[idx], [b - a for a, b in SEG[lect]]


def forma_max(S, ok, T):
    """S: sumas de grupo (G,), ok: grupo completo (G,), T: (n_perfiles, 6) normalizados. Máx. forma."""
    G = len(S)
    if G < 6:
        return 0.0
    idx = np.arange(G - 5)[:, None] + np.arange(6)
    W, K = S[idx], ok[idx].all(1)
    tot = W.sum(1)
    K &= tot > 0
    if not K.any():
        return 0.0
    P = W[K] / tot[K, None]
    return float((1 - 0.5 * np.abs(P[:, None, :] - T[None]).sum(2)).max())


def sumas(f):
    ini = np.concatenate([[0], np.cumsum(f.group_sizes)])
    S = np.array([np.nansum(f.values[ini[g]:ini[g + 1]]) for g in range(len(f.group_sizes))])
    ok = np.array([np.isfinite(f.values[ini[g]:ini[g + 1]]).all() for g in range(len(f.group_sizes))])
    return S, ok


def p_local(f, T, rng, n=1000):
    S, ok = sumas(f)
    obs = forma_max(S, ok, T)
    if obs <= 0:
        return 1.0, obs
    c = 0
    for _ in range(n):
        o = rng.permutation(len(S))
        c += forma_max(S[o], ok[o], T) >= obs - 1e-12
    return (1 + c) / (n + 1), obs


def insertar(h, vals, sizes, rng):
    G = len(h.group_sizes)
    g = int(rng.integers(0, G + 1))
    c = int(np.sum(h.group_sizes[:g]))
    return Ficha(h.ficha_id + "+L", np.concatenate([h.values[:c], vals, h.values[c:]]),
                 h.status[:c] + ["available"] * len(vals) + h.status[c:],
                 h.colors[:c] + [None] * len(vals) + h.colors[c:],
                 list(h.group_sizes[:g]) + list(sizes) + list(h.group_sizes[g:]))


def familias(fichas, proc):
    Ws, dueños, nval = [], [], []
    for f in fichas:
        W, nv = ventanas(f.values, f.group_sizes)
        Ws.append(W); dueños += [f.ficha_id] * len(W); nval.append(nv)
    X, nval, dueños = np.concatenate(Ws), np.concatenate(nval), np.array(dueños)
    emb = Emb(X)
    ok = nval >= 20
    Z = emb.z(X[ok]).astype(np.float32)
    V = X[ok][:, :L]
    V = (V / np.maximum(np.linalg.norm(V, axis=1, keepdims=True), 1e-12)).astype(np.float32)
    D = dueños[ok]
    q = np.array([d.split("#")[0] for d in D])
    padre = {}

    def raiz(a):
        while padre.setdefault(a, a) != a:
            padre[a] = padre[padre[a]]
            a = padre[a]
        return a
    aristas = {}
    for a in range(0, len(Z), 1500):
        S1 = Z[a:a + 1500] @ Z.T
        ii, jj = np.nonzero(S1 >= 0.97)
        for i, j in zip(ii + a, jj):
            if i < j and q[i] != q[j]:
                cv = float(V[i] @ V[j])
                if cv >= 0.97:
                    k = tuple(sorted((D[i], D[j])))
                    aristas[k] = max(aristas.get(k, 0), cv)
                    padre[raiz(D[i])] = raiz(D[j])
    comp = {}
    for d in {x for k in aristas for x in k}:
        comp.setdefault(raiz(d), []).append(d)
    fams = sorted((sorted(v) for v in comp.values()), key=lambda v: -len(v))
    return [dict(fichas=v, sitios=sorted({proc.get(x, "") or "?" for x in v}),
                 aristas=[dict(a=a, b=b, coseno=round(c, 4)) for (a, b), c in aristas.items() if a in v])
            for v in fams]


def main():
    SAL.mkdir(exist_ok=True)
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
    proc = {x["quipu_id"] + "#" + x["record_index"]: x["procedencia"] for x in ev}
    fichas = [cargar_ficha(x["quipu_id"], int(x["record_index"])) for x in ev]

    # X31: controles
    rojas, murra = modelo_rojas(), modelo_murra()
    T = np.array([perfil(rojas, "rojas"), perfil(murra, "murra")])
    T = T / T.sum(1, keepdims=True)
    ctrl = {}
    for lect, m in (("rojas", rojas), ("murra", murra)):
        vals, sz = bloque(m, lect)
        f = Ficha("ctrl", vals, ["available"] * len(vals), [None] * len(vals), sz)
        S, ok = sumas(f)
        ctrl[lect] = round(forma_max(S, ok, T), 4)
    # especificidad del perfil (cuán distinto es de sus reordenamientos)
    # validación
    rng0 = np.random.default_rng(SEM)
    hues = [ev[i] for i in rng0.choice(len(ev), 60, replace=False)]
    rec, fp = {}, []
    for x in hues:
        h = cargar_ficha(x["quipu_id"], int(x["record_index"]))
        s = zlib.crc32(h.ficha_id.encode())
        fp.append(p_local(h, T, np.random.default_rng([SEM, 31, s, 0]), 500)[0] <= 0.05)
        for lect, m in (("rojas", rojas), ("murra", murra)):
            vals0, sz = bloque(m, lect)
            for si, sg in enumerate([0.0, 0.10, 0.20, 0.30]):
                r = np.random.default_rng([SEM, 31, s, 1, si, lect == "murra"])
                k = float(np.exp(r.uniform(np.log(0.05), np.log(2.0))))
                eps = r.uniform(-sg, sg, len(vals0)) if sg > 0 else np.zeros(len(vals0))
                f = insertar(h, np.maximum(0, np.rint(vals0 * k * (1 + eps))), sz, r)
                p, _ = p_local(f, T, np.random.default_rng([SEM, 31, s, 2, si, lect == "murra"]), 500)
                rec.setdefault(f"{lect}@{sg:.2f}", []).append(p <= 0.05)
    rec = {k: round(float(np.mean(v)), 3) for k, v in rec.items()}
    fp = round(float(np.mean(fp)), 3)
    valido = bool(rec["rojas@0.10"] >= 0.8 and rec["murra@0.10"] >= 0.8 and fp <= 0.05)
    print("X31 controles", ctrl, "recuperación", rec, "falsas alarmas", fp, "válido", valido, flush=True)

    # corpus
    filas = []
    for f in fichas:
        p, obs = p_local(f, T, np.random.default_rng([SEM, 31, zlib.crc32(f.ficha_id.encode()), 9]))
        filas.append(dict(ficha=f.ficha_id, procedencia=proc.get(f.ficha_id, ""), forma=round(obs, 4), p=round(p, 4)))
    con = [r for r in filas if r["forma"] > 0]
    n, k5 = len(con), sum(r["p"] <= 0.05 for r in con)
    p_bin = sum(comb(n, i) * 0.05 ** i * 0.95 ** (n - i) for i in range(k5, n + 1))
    con.sort(key=lambda r: (r["p"], -r["forma"]))
    top5 = con[:5]
    # especificidad de los top 5: puesto del orden real entre los 720 órdenes del perfil (Rojas y Murra)
    perms = np.array(list(permutations(range(6))))
    for r in top5:
        q, ri = r["ficha"].split("#")
        S, ok = sumas(cargar_ficha(q, int(ri)))
        vals = np.array([forma_max(S, ok, T[:, pm]) for pm in perms])
        real = vals[0]
        r["puesto_orden_real_de_720"] = int(1 + (vals > real + 1e-12).sum())

    # X30
    fams = familias(fichas, proc)
    cand = CANDIDATOS + [r["ficha"] for r in top5]
    en_fam = {c: next((i for i, fm in enumerate(fams) if c in fm["fichas"]), None) for c in cand}

    res = dict(x31=dict(perfiles={"rojas": perfil(rojas, "rojas").tolist(), "murra": perfil(murra, "murra").tolist()},
                        controles=ctrl, recuperacion=rec, falsas_alarmas=fp, valido=valido,
                        corpus=dict(con_candidato=n, p_le_005=k5, esperado=round(0.05 * n, 1),
                                    p_binomial=round(p_bin, 4), top5=top5, top15=con[:15])),
               x30=dict(familias=len(fams), fichas_en_familias=sum(len(f["fichas"]) for f in fams),
                        lista=fams, candidatos_en_familia={c: (None if i is None else fams[i]["fichas"])
                                                           for c, i in en_fam.items()}))
    with open(SAL / "x31_corpus.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["ficha", "procedencia", "forma", "p"], extrasaction="ignore")
        w.writeheader(); w.writerows(con)
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(dict(x31={k: v for k, v in res["x31"].items() if k != "corpus"} | {"corpus": {k: v for k, v in res["x31"]["corpus"].items() if k != "top15"}},
                          x30={k: v for k, v in res["x30"].items() if k != "lista"}), indent=2, ensure_ascii=False))
    for fm in fams[:15]:
        print(len(fm["fichas"]), fm["fichas"], fm["sitios"])


if __name__ == "__main__":
    main()
