"""X21: búsqueda libre de grupos con nulo de trozos. Pre-registro: exploratorio/X21_busqueda_libre.md.

Uso:
  python exploratorio/x21_busqueda_libre.py control
  python exploratorio/x21_busqueda_libre.py inyeccion [--procesos 10]
  python exploratorio/x21_busqueda_libre.py corpus [--procesos 10]
  python exploratorio/x21_busqueda_libre.py resumen
Escribe exploratorio/x21_resultados/*.csv fila por fila; si se interrumpe, al relanzar retoma lo que falta.
"""
import argparse
import csv
import json
import sys
import time
import zlib
from concurrent.futures import ProcessPoolExecutor, as_completed
from math import comb
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "exploratorio"))
from x13_inyeccion import inyectar  # noqa: E402

from quipu_huanuco.cargar import Ficha, cargar_ficha, modelo_murra, modelo_rojas  # noqa: E402
from quipu_huanuco.firma_v3 import T_GLOBAL, nulo_grupos, p_valor, puntaje  # noqa: E402

SAL = RAIZ / "exploratorio" / "x21_resultados"
L_MIN, L_MAX, K_TOT, MIN_B = 4, 20, 6, 2
SIM_PAR, LARGO_TROZO = 0.8, 6
N_PERM_CORPUS, N_PERM_INY = 500, 200
SIGMAS = [0.0, 0.10, 0.20, 0.30]
LAS = np.arange(L_MIN, L_MAX + 1)
KS = np.arange(MIN_B, L_MAX - MIN_B + 1)
JS = np.arange(K_TOT)
tA, tB, tC, tD, tE, tF = T_GLOBAL


def scan(v: np.ndarray, detalle: bool = False):
    """Mejor forma sobre todos los candidatos sin grupos. Devuelve (forma, detalle | None)."""
    n = len(v)
    if n < 2 * L_MIN + 2:
        return 0.0, None
    isn = np.isnan(v)
    v0 = np.where(isn, 0.0, v)
    P = np.concatenate([[0.0], np.cumsum(v0)])
    Q = np.concatenate([[0], np.cumsum(isn)])
    R = np.zeros((len(LAS), n + 1))                    # prefijos de |v[i] − v[i+d]|
    for di, d in enumerate(LAS):
        if d < n:
            c = np.cumsum(np.abs(v0[:n - d] - v0[d:]))
            R[di, 1:n - d + 1] = c
            R[di, n - d + 1:] = c[-1]
    best, arg = 0.0, None
    ia = np.arange(len(LAS))
    mA = KS[None, :] <= (LAS[:, None] - MIN_B)          # (A, Kc) cortes válidos por largo
    for s in range(0, n - (2 * L_MIN + 2) + 1):
        endA = s + LAS
        e = endA[:, None] + LAS[None, :]
        ok = e <= n - 2
        if not ok.any():
            break
        endAc = np.minimum(endA, n)
        ec = np.minimum(e, n)
        compA = (Q[endAc] - Q[s]) == 0
        compB = (Q[ec] - Q[endAc][:, None]) == 0
        sHA = P[endAc] - P[s]
        sHB = P[ec] - P[endAc][:, None]
        dif = R[ia, np.minimum(s + LAS, n)] - R[ia, s]
        den = P[np.minimum(s + 2 * LAS, n)] - P[s]
        sim = np.where(den > 0, 1 - dif / np.where(den > 0, den, 1.0), 1.0)
        par = np.zeros((len(LAS), len(LAS)), bool)
        par[ia, ia] = (sim >= SIM_PAR) & (s + 2 * LAS <= n)
        i1 = e[:, :, None] + JS
        okj = i1 <= n - 2
        i1c = np.minimum(i1, n - 2)
        S1, S2 = v[i1c], v[i1c + 1]
        okt = okj & ~np.isnan(S1) & ~np.isnan(S2)
        S1, S2 = np.nan_to_num(S1), np.nan_to_num(S2)
        T = sHA[:, None, None] + sHB[:, :, None] + S1 + S2
        valid = (ok & compA[:, None] & compB & ~par)[:, :, None] & okt & (T > 0)
        if not valid.any():
            continue
        Tn = np.where(valid, T, 1.0)[..., None]                       # (A, B, J, 1)
        Ak = P[np.minimum(s + KS, n)] - P[s]                          # (Kc,)
        hA = np.abs(Ak / Tn - tA) + np.abs((sHA[:, None, None, None] - Ak) / Tn - tB)
        hA = np.where(mA[:, None, None, :], hA, np.inf).min(-1)
        Ck = P[np.minimum(endA[:, None] + KS[None, :], n)] - P[endAc][:, None]   # (A, Kc)
        Dk = sHB[:, :, None] - Ck[:, None, :]                          # (A, B, Kc)
        hB = np.abs(Ck[:, None, None, :] / Tn - tC) + np.abs(Dk[:, :, None, :] / Tn - tD)
        hB = np.where(mA[None, :, None, :], hB, np.inf).min(-1)       # largo de HB → mismas máscaras
        Tn = Tn[..., 0]
        forma = 1 - 0.5 * (hA + hB + np.abs(S1 / Tn - tE) + np.abs(S2 / Tn - tF))
        forma = np.where(valid, forma, -np.inf)
        m = float(forma.max())
        if m > best:
            best = m
            if detalle:
                a, b, j = np.unravel_index(int(np.argmax(forma)), forma.shape)
                la, lb, T0 = int(LAS[a]), int(LAS[b]), float(T[a, b, j])
                ks = [k for k in KS if k <= la - MIN_B]
                kA = min(ks, key=lambda k: abs((P[s + k] - P[s]) / T0 - tA) + abs((sHA[a] - P[s + k] + P[s]) / T0 - tB))
                ks = [k for k in KS if k <= lb - MIN_B]
                e0 = s + la
                kC = min(ks, key=lambda k: abs((P[e0 + k] - P[e0]) / T0 - tC)
                         + abs((sHB[a, b] - P[e0 + k] + P[e0]) / T0 - tD))
                p1 = int(e[a, b] + j)
                arg = dict(A=(s + 1, s + kA), B=(s + kA + 1, s + la), C=(e0 + 1, e0 + kC),
                           D=(e0 + kC + 1, e0 + lb), E=p1 + 1, F=p1 + 2,
                           sumas=[float(P[s + kA] - P[s]), float(P[s + la] - P[s + kA]),
                                  float(P[e0 + kC] - P[e0]), float(P[e0 + lb] - P[e0 + kC]),
                                  float(v[p1]), float(v[p1 + 1])])
    return best, arg


def trozos(n: int, rng) -> np.ndarray:
    cortes = np.flatnonzero(rng.random(n - 1) < 1 / LARGO_TROZO) + 1
    lim = np.concatenate([[0], cortes, [n]])
    piezas = [np.arange(lim[i], lim[i + 1]) for i in range(len(lim) - 1)]
    return np.concatenate([piezas[i] for i in rng.permutation(len(piezas))])


def p_x21(values: np.ndarray, n_perm: int, rng):
    obs, _ = scan(values)
    if obs <= 0:
        return 0.0, 1.0
    ge = 0
    for _ in range(n_perm):
        ge += scan(values[trozos(len(values), rng)])[0] >= obs - 1e-12
    return obs, (1 + ge) / (n_perm + 1)


def p_v3(f: Ficha, sem):
    obs = puntaje(f.values, f.group_sizes, W=[1.0])
    if obs[0] <= 0:
        return 1.0
    return float(p_valor(obs, nulo_grupos(f, 500, W=[1.0], rng=np.random.default_rng(sem)))[0])


def inyectar_sin_grupos(h: Ficha, mod: Ficha, sigma: float, rng):
    k = float(np.exp(rng.uniform(np.log(0.05), np.log(2.0))))
    eps = rng.uniform(-sigma, sigma, mod.n) if sigma > 0 else np.zeros(mod.n)
    vals = np.maximum(0, np.rint(mod.values * k * (1 + eps)))
    pos = int(rng.integers(0, h.n + 1))
    cum = np.cumsum(h.group_sizes)
    g = int(np.searchsorted(cum, max(pos - 1, 0), side="right"))
    sizes = list(h.group_sizes)
    sizes[g] += mod.n
    return Ficha(h.ficha_id + "+S", np.concatenate([h.values[:pos], vals, h.values[pos:]]),
                 h.status[:pos] + ["available"] * mod.n + h.status[pos:],
                 h.colors[:pos] + list(mod.colors) + h.colors[pos:], sizes), k


# ---------------------------------------------------------------- trabajos
def trabajo_huesped(args):
    q, r = args
    h = cargar_ficha(q, r)
    sem = zlib.crc32(h.ficha_id.encode())
    filas = []
    o, p = p_x21(h.values, N_PERM_INY, np.random.default_rng([20261128, 21, sem, 0]))
    filas.append(dict(huesped=h.ficha_id, modo="ninguno", lectura="", sigma="", forma=o, p_x21=p, p_v3=""))
    for lectura, mod in (("rojas", modelo_rojas()), ("murra", modelo_murra())):
        for si, s in enumerate(SIGMAS):
            m = lectura == "murra"
            f, _ = inyectar(h, mod, s, np.random.default_rng([20261128, 13, sem, 2, si, m]))   # = X13
            o, p = p_x21(f.values, N_PERM_INY, np.random.default_rng([20261128, 21, sem, 1, si, m]))
            filas.append(dict(huesped=h.ficha_id, modo="agrupado", lectura=lectura, sigma=s, forma=o, p_x21=p, p_v3=""))
            f, _ = inyectar_sin_grupos(h, mod, s, np.random.default_rng([20261128, 21, sem, 2, si, m]))
            o, p = p_x21(f.values, N_PERM_INY, np.random.default_rng([20261128, 21, sem, 3, si, m]))
            pv = p_v3(f, [20261128, 21, sem, 4, si, m])
            filas.append(dict(huesped=h.ficha_id, modo="sin_grupos", lectura=lectura, sigma=s, forma=o, p_x21=p, p_v3=pv))
    return filas


def trabajo_ficha(args):
    q, r = args
    f = cargar_ficha(q, r)
    t0 = time.time()
    o, d = scan(f.values, detalle=True)
    if o <= 0:
        return dict(ficha=f.ficha_id, n=f.n, grupos=len(f.group_sizes), forma=0.0, p=1.0, seg=0.0)
    _, p = p_x21(f.values, N_PERM_CORPUS, np.random.default_rng([20261128, 21, 9, zlib.crc32(f.ficha_id.encode())]))
    fila = dict(ficha=f.ficha_id, n=f.n, grupos=len(f.group_sizes), forma=round(o, 5), p=p,
                seg=round(time.time() - t0, 1))
    fila.update({k: (f"{d[k][0]}-{d[k][1]}" if isinstance(d[k], tuple) else d[k]) for k in "ABCDEF"})
    fila["sumas"] = " / ".join(str(int(x)) for x in d["sumas"])
    return fila


def correr(nombre, trabajos, fn, procesos, campos_clave):
    SAL.mkdir(parents=True, exist_ok=True)
    ruta = SAL / f"{nombre}.csv"
    hechos = set()
    if ruta.exists():
        hechos = {row[campos_clave] for row in csv.DictReader(open(ruta, encoding="utf-8"))}
    pendientes = [t for t in trabajos if f"{t[0]}#{t[1]}" not in hechos]
    print(f"{nombre}: {len(pendientes)} pendientes de {len(trabajos)}", flush=True)
    nuevo = not ruta.exists()
    with open(ruta, "a", newline="", encoding="utf-8") as fh, ProcessPoolExecutor(procesos) as ex:
        w = None
        futs = {ex.submit(fn, t): t for t in pendientes}
        for i, fut in enumerate(as_completed(futs), 1):
            res = fut.result()
            filas = res if isinstance(res, list) else [res]
            if w is None:
                campos = ["ficha", "n", "grupos", "forma", "p", "seg", "A", "B", "C", "D", "E", "F", "sumas"] \
                    if nombre == "corpus" else list(filas[0])
                w = csv.DictWriter(fh, fieldnames=campos, extrasaction="ignore")
                if nuevo:
                    w.writeheader()
            w.writerows(filas)
            fh.flush()
            print(f"{nombre} {i}/{len(pendientes)} {futs[fut][0]}", flush=True)


def huespedes():
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
    rng = np.random.default_rng(20261128)
    return [(ev[i]["quipu_id"], int(ev[i]["record_index"])) for i in rng.choice(len(ev), 60, replace=False)]


def resumen():
    out = {}
    iny = SAL / "inyeccion.csv"
    if iny.exists():
        f = list(csv.DictReader(open(iny, encoding="utf-8")))
        base = [float(x["p_x21"]) for x in f if x["modo"] == "ninguno"]
        fp = float(np.mean(np.array(base) <= 0.05)) if base else None
        alfa = float(np.quantile(base, 0.05)) if base else None

        def tasa(modo, lec, s, col, a=0.05):
            g = [float(x[col]) for x in f if x["modo"] == modo and x["lectura"] == lec and float(x["sigma"]) == s]
            return round(float(np.mean(np.array(g) <= a)), 3) if g else None

        rec = {f"{m}/{l}@{s:.2f}": dict(x21=tasa(m, l, s, "p_x21"), x21_calibrado=tasa(m, l, s, "p_x21", alfa),
                                        v3_forma=tasa(m, l, s, "p_v3") if m == "sin_grupos" else None)
               for m in ("agrupado", "sin_grupos") for l in ("rojas", "murra") for s in SIGMAS}
        r = rec["sin_grupos/rojas@0.10"]
        out["inyeccion"] = dict(huespedes=len(base), falsos_positivos=fp, alfa_calibrado=alfa,
                                valido=fp is not None and fp <= 0.05, recuperacion=rec,
                                aporte=(r["x21"] or 0) >= 0.5 and (r["v3_forma"] or 0) < 0.5)
    cor = SAL / "corpus.csv"
    if cor.exists():
        f = list(csv.DictReader(open(cor, encoding="utf-8")))
        con = [x for x in f if float(x["forma"]) > 0]
        n, k = len(con), sum(float(x["p"]) <= 0.05 for x in con)
        sel = sorted([x for x in con if float(x["p"]) <= 0.05], key=lambda x: -float(x["forma"]))
        out["corpus"] = dict(fichas_hechas=len(f), con_candidato=n, p_le_005=k, esperado=round(0.05 * n, 1),
                             p_binomial=sum(comb(n, i) * 0.05 ** i * 0.95 ** (n - i) for i in range(k, n + 1)) if n else None,
                             candidatos=sel[:10])
    (SAL / "resumen.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(out, indent=2, ensure_ascii=False))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("que", choices=["control", "inyeccion", "corpus", "resumen"])
    ap.add_argument("--procesos", type=int, default=10)
    a = ap.parse_args()
    if a.que == "control":
        for f in (modelo_rojas(), modelo_murra()):
            t0 = time.time()
            o, d = scan(f.values, detalle=True)
            print(f.ficha_id, round(o, 4), d, f"{time.time() - t0:.2f}s")
    elif a.que == "inyeccion":
        correr("inyeccion", huespedes(), trabajo_huesped, a.procesos, "huesped")
        resumen()
    elif a.que == "corpus":
        f = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv", encoding="utf-8"))
             if int(x["n_cuerdas"]) >= 10]
        f.sort(key=lambda x: int(x["n_cuerdas"]))
        correr("corpus", [(x["quipu_id"], int(x["record_index"])) for x in f], trabajo_ficha, a.procesos, "ficha")
        resumen()
    else:
        resumen()


if __name__ == "__main__":
    main()
