"""X37: firma v4 "de composición". Pre-registro: exploratorio/README.md, Ronda 17 (commit 3f6afe6).

uso: python x37_firma_v4.py controles|validar|corpus|falsos|oficial
"""
import csv
import json
import sys
import zlib
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import comb
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "exploratorio"))
import quipu_huanuco.cargar as cg  # noqa: E402

cg.usar_sin_nudos_cero(True)          # lectura oficial (Rojas, Discord): no_knots = 0

from quipu_huanuco.cargar import Ficha, cargar_ficha, modelo_murra, modelo_rojas  # noqa: E402
from quipu_huanuco.firma_v2 import MIN_BLOQUE, estructura, min_p_calibrado  # noqa: E402

SAL = RAIZ / "exploratorio" / "x37_resultados"
SEM = 20261128
SIM = 0.8
# perfiles de seis sumas (A, B, C, D, E, F) de la variante completa, lecturas de Rojas y de Murra
SIERRA = np.array([[800, 700, 800, 580, 500, 500], [800, 730, 620, 600, 500, 500]], float)
# seis categorías locales (extractores, tejedores, pastores, productores, cazadores, artesanos)
LOCAL = np.array([[360, 440, 240, 180, 40, 120], [180, 440, 240, 200, 40, 120]], float)
SEG_LOCAL = {"rojas": [(6, 10), (10, 12), (12, 13), (13, 17), (17, 18), (18, 21)],
             "murra": [(8, 10), (10, 12), (12, 13), (13, 17), (17, 18), (18, 21)]}


def _norm(P):
    return P / P.sum(1, keepdims=True)


TS, TL = _norm(SIERRA), _norm(LOCAL)


def similitud(a, b):
    den = (a + b).sum()
    return 1 - np.abs(a - b).sum() / den if den > 0 else 1.0


def rel(a, b):
    m = max(a, b)
    return 1 - abs(a - b) / m if m > 0 else 0.0


def cortes(H):
    pref = np.cumsum(H)
    ks = np.arange(MIN_BLOQUE, len(H) - MIN_BLOQUE + 1)
    return pref[ks - 1], pref[-1] - pref[ks - 1], ks


@lru_cache(maxsize=200_000)
def _c1(v):
    """Enmienda v4.1: parejas seguidas de izquierda a derecha; entre parejas (o antes/después) se puede saltar como
    máximo una cuerda, con ⌊n/4⌋ saltos en total; las parejas cubren ≥ la mitad de HA. Máx. del promedio de rel."""
    n = len(v)
    tope = n // 4
    # estado: (i, saltos, último_fue_salto) -> {k: suma máxima}
    from collections import defaultdict
    dp = defaultdict(dict)
    dp[(0, 0, False)][0] = 0.0
    for i in range(n):
        for s_ in range(tope + 1):
            for ps in (False, True):
                cur = dp.get((i, s_, ps))
                if not cur:
                    continue
                for k, sm in cur.items():
                    if i + 1 < n:                                   # pareja (i, i+1)
                        key = (i + 2, s_, False)
                        val = sm + rel(v[i], v[i + 1])
                        if dp[key].get(k + 1, -1) < val:
                            dp[key][k + 1] = val
                    if not ps and s_ < tope:                        # saltar una cuerda añadida
                        key = (i + 1, s_ + 1, True)
                        if dp[key].get(k, -1) < sm:
                            dp[key][k] = sm
    best = 0.0
    for s_ in range(tope + 1):
        for ps in (False, True):
            for k, sm in dp.get((n, s_, ps), {}).items():
                if k > 0 and 2 * k >= n / 2:
                    best = max(best, sm / k)
    return best


def c1_pares(HA):
    return _c1(tuple(float(x) for x in HA))


def grupos(sizes):
    ini = np.concatenate([[0], np.cumsum(sizes)]).astype(int)
    return [(int(ini[g]), int(ini[g + 1])) for g in range(len(sizes))]


def repetido(values, G, idx):
    """C5: ¿otro tramo de len(idx) grupos seguidos, sin solaparse, con los mismos tamaños y similitud ≥ 0.8 en cada grupo?"""
    k = len(idx)
    tam = [G[g][1] - G[g][0] for g in idx]
    for h in range(len(G) - k + 1):
        otro = list(range(h, h + k))
        if set(otro) & set(idx):
            continue
        if [G[g][1] - G[g][0] for g in otro] != tam:
            continue
        if all(similitud(values[G[a][0]:G[a][1]], values[G[b][0]:G[b][1]]) >= SIM for a, b in zip(idx, otro)):
            return True
    return False


def puntaje_sierra(values, sizes, est=None, detalle=False):
    est = estructura(list(sizes)) if est is None else est
    G = grupos(sizes)
    best, arg = 0.0, None
    for par, tots in est:
        HA, HB = values[par.a0:par.a1], values[par.b0:par.b1]
        if np.isnan(HA).any() or np.isnan(HB).any() or not tots:
            continue
        if len(HA) == len(HB) and similitud(HA, HB) >= SIM:            # mitades copiadas (E5)
            continue
        if repetido(values, G, [par.ga, par.gb]):                         # C5
            continue
        a, b, ka = cortes(HA)
        c, d, kc = cortes(HB)
        c1 = c1_pares(HA)
        for t in tots:
            S1, S2 = values[t.s1], values[t.s2]
            if np.isnan(S1) or np.isnan(S2):
                continue
            T = HA.sum() + HB.sum() + S1 + S2
            if T <= 0:
                continue
            c2 = 0.0
            for P in TS:
                lab = (np.abs(a / T - P[0]) + np.abs(b / T - P[1])).min()
                lcd = (np.abs(c / T - P[2]) + np.abs(d / T - P[3])).min()
                lef = abs(S1 / T - P[4]) + abs(S2 / T - P[5])
                c2 = max(c2, 1 - 0.5 * (lab + lcd + lef))
            c3 = rel(S1, S2)
            c4 = rel(HA.sum() + S1, HB.sum() + S2)
            s = 0.5 * c2 + (c1 + c3 + c4) / 6
            if s > best:
                best = s
                if detalle:
                    arg = dict(variante="sierra", puntaje=round(float(s), 4), C1=round(c1, 3), C2=round(float(c2), 3),
                               C3=round(c3, 3), C4=round(c4, 3),
                               posiciones=list(range(par.a0 + 1, par.a1 + 1)) + list(range(par.b0 + 1, par.b1 + 1))
                               + [t.s1 + 1, t.s2 + 1],
                               sumas=[float(HA.sum()), float(HB.sum()), float(S1), float(S2)])
    return (best, arg) if detalle else best


def puntaje_local(values, sizes, detalle=False):
    G = grupos(sizes)
    best, arg = 0.0, None
    if len(G) < 6:
        return (best, arg) if detalle else best
    S = np.array([values[a:b].sum() for a, b in G])
    ok = np.array([np.isfinite(values[a:b]).all() for a, b in G])
    for r in range(len(G) - 5):
        idx = list(range(r, r + 6))
        if not ok[idx].all() or S[idx].sum() <= 0:
            continue
        if repetido(values, G, idx):                                     # C5
            continue
        p = S[idx] / S[idx].sum()
        s = float((1 - 0.5 * np.abs(p[None] - TL).sum(1)).max())
        if s > best:
            best = s
            if detalle:
                arg = dict(variante="local", puntaje=round(s, 4), sumas=S[idx].tolist(),
                           posiciones=list(range(G[r][0] + 1, G[r + 5][1] + 1)))
    return (best, arg) if detalle else best


def stats(values, sizes):
    return np.array([puntaje_sierra(values, sizes), puntaje_local(values, sizes)])


def nulo(f, n, tipo, rng):
    sizes = np.array(f.group_sizes)
    G = grupos(sizes)
    bloques = [np.arange(a, b) for a, b in G]
    unidades = [[g] for g in range(len(G))] if tipo == "A" else [list(range(g, min(g + 2, len(G)))) for g in range(0, len(G), 2)]
    out, cache = np.zeros((2, n)), {}
    for j in range(n):
        orden = [g for u in rng.permutation(len(unidades)) for g in unidades[u]]
        gs = tuple(int(sizes[g]) for g in orden)
        idx = np.concatenate([bloques[g] for g in orden])
        if gs not in cache:
            cache[gs] = estructura(list(gs))
        out[0, j] = puntaje_sierra(f.values[idx], gs, cache[gs])
        out[1, j] = puntaje_local(f.values[idx], gs)
    return out


def p_v4(f, n, sem):
    obs = stats(f.values, f.group_sizes)
    if not (obs > 0).any():
        return 1.0, obs
    ps = []
    for k, tipo in enumerate("AB"):
        nu = nulo(f, n, tipo, np.random.default_rng(list(sem) + [k]))
        ps.append(float(min_p_calibrado(obs, nu)[0]))
    return max(ps), obs


# ---------------------------------------------------------------- plantados
def insertar(h, vals, sizes, rng):
    G = len(h.group_sizes)
    g = int(rng.integers(0, G + 1))
    c = int(np.sum(h.group_sizes[:g]))
    return Ficha(h.ficha_id + "+P", np.concatenate([h.values[:c], vals, h.values[c:]]),
                 h.status[:c] + ["available"] * len(vals) + h.status[c:],
                 h.colors[:c] + [None] * len(vals) + h.colors[c:],
                 list(h.group_sizes[:g]) + list(sizes) + list(h.group_sizes[g:]))


def escala_ruido(vals, sigma, rng):
    k = float(np.exp(rng.uniform(np.log(0.05), np.log(2.0))))
    eps = rng.uniform(-sigma, sigma, len(vals)) if sigma > 0 else np.zeros(len(vals))
    return np.maximum(0, np.rint(vals * k * (1 + eps)))


def bloque_local(m, lect):
    idx = np.concatenate([np.arange(a, b) for a, b in SEG_LOCAL[lect]])
    return m.values[idx], [b - a for a, b in SEG_LOCAL[lect]]


def alterado(m, sigma, rng):
    """Reparto alterado como A3: × 0.6-1.4 por categoría (1-2, 3-6, 7-12, 13-21) y en los totales, con cat1 > cat2 > total."""
    base = m.values.copy()
    CAT, TOT = [(0, 2), (2, 6), (6, 12), (12, 21)], [24, 25]
    while True:
        mm, mt = rng.uniform(0.6, 1.4, 4), rng.uniform(0.6, 1.4)
        s = [base[a:b].sum() * mm[i] for i, (a, b) in enumerate(CAT)]
        if s[0] > s[1] > base[24] * mt and s[2] > s[3] > base[24] * mt:
            break
    v = base.copy()
    for i, (a, b) in enumerate(CAT):
        v[a:b] *= mm[i]
    v[TOT] *= mt
    return escala_ruido(v, sigma, rng)


def huespedes():
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv", encoding="utf-8")) if x["evaluable"] == "True"]
    rng = np.random.default_rng([SEM, 37])
    chicos = [x for x in ev if int(x["n_cuerdas"]) <= 40]
    grandes = [x for x in ev if 40 < int(x["n_cuerdas"]) <= 500]   # enmienda de factibilidad (README, Ronda 17)
    elegir = lambda L: [L[i] for i in rng.choice(len(L), 60, replace=False)]
    return [("chico", x) for x in elegir(chicos)] + [("grande", x) for x in elegir(grandes)]


def tarea_validar(arg):
    tam, x = arg
    h = cargar_ficha(x["quipu_id"], int(x["record_index"]))
    s = zlib.crc32(h.ficha_id.encode())
    rojas, murra = modelo_rojas(), modelo_murra()
    filas = [dict(huesped=h.ficha_id, tam=tam, caso="nada", lectura="", sigma=None,
                  p=p_v4(h, 1000, [SEM, 37, s, 0])[0])]
    for li, (lect, m) in enumerate((("rojas", rojas), ("murra", murra))):
        vl, szl = bloque_local(m, lect)
        for si, sg in enumerate([0.0, 0.10, 0.20, 0.30]):
            r = np.random.default_rng([SEM, 37, s, 1, li, si])
            f = insertar(h, escala_ruido(m.values, sg, r), m.group_sizes, r)
            filas.append(dict(huesped=h.ficha_id, tam=tam, caso="completo", lectura=lect, sigma=sg,
                              p=p_v4(f, 1000, [SEM, 37, s, 2, li, si])[0]))
            r = np.random.default_rng([SEM, 37, s, 3, li, si])
            f = insertar(h, escala_ruido(vl, sg, r), szl, r)
            filas.append(dict(huesped=h.ficha_id, tam=tam, caso="local", lectura=lect, sigma=sg,
                              p=p_v4(f, 1000, [SEM, 37, s, 4, li, si])[0]))
    for si, sg in enumerate([0.0, 0.10, 0.20]):
        r = np.random.default_rng([SEM, 37, s, 5, si])
        f = insertar(h, alterado(rojas, sg, r), rojas.group_sizes, r)
        filas.append(dict(huesped=h.ficha_id, tam=tam, caso="alterado", lectura="rojas", sigma=sg,
                          p=p_v4(f, 1000, [SEM, 37, s, 6, si])[0]))
    # tabla plantada: el modelo completo dos veces seguido
    r = np.random.default_rng([SEM, 37, s, 7])
    v = escala_ruido(rojas.values, 0.0, r)
    f = insertar(h, np.concatenate([v, v]), list(rojas.group_sizes) * 2, r)
    filas.append(dict(huesped=h.ficha_id, tam=tam, caso="tabla", lectura="rojas", sigma=0.0,
                      p=p_v4(f, 1000, [SEM, 37, s, 8])[0]))
    return filas


def controles():
    r, m = modelo_rojas(), modelo_murra()
    out = dict(sierra_rojas=puntaje_sierra(r.values, r.group_sizes), sierra_murra=puntaje_sierra(m.values, m.group_sizes))
    for lect, mod in (("rojas", r), ("murra", m)):
        vl, szl = bloque_local(mod, lect)
        out[f"local_{lect}"] = puntaje_local(vl, szl)
    return {k: round(float(v), 4) for k, v in out.items()}


def validar():
    SAL.mkdir(exist_ok=True)
    H = huespedes()
    filas = []
    with ProcessPoolExecutor(8) as ex, open(SAL / "validacion_avance.txt", "w") as av:
        for i, fs in enumerate(ex.map(tarea_validar, H), 1):
            filas += fs
            av.write(f"{i}/{len(H)} {fs[0]['huesped']} {fs[0]['tam']}\n")
            av.flush()
    tasa = lambda sel: round(float(np.mean([f["p"] <= 0.05 for f in filas if sel(f)])), 3)
    rec = {}
    for caso in ("completo", "local"):
        for lect in ("rojas", "murra"):
            for tam in ("chico", "grande"):
                rec[f"{caso}/{lect}/{tam}"] = {f"{s:.2f}": tasa(lambda f, s=s: f["caso"] == caso and f["lectura"] == lect
                                                                and f["tam"] == tam and f["sigma"] == s)
                                               for s in (0.0, 0.10, 0.20, 0.30)}
    alt = {tam: {f"{s:.2f}": tasa(lambda f, s=s, tam=tam: f["caso"] == "alterado" and f["tam"] == tam and f["sigma"] == s)
                 for s in (0.0, 0.10, 0.20)} for tam in ("chico", "grande")}
    fa = {tam: tasa(lambda f, tam=tam: f["caso"] == "nada" and f["tam"] == tam) for tam in ("chico", "grande")}
    tabla_detectada = tasa(lambda f: f["caso"] == "tabla")
    ctrl = controles()
    crit = dict(controles=all(v >= 0.95 for v in ctrl.values()),
                deteccion_10=all(v["0.10"] >= 0.80 for v in rec.values()),
                falsas_alarmas=all(v <= 0.05 for v in fa.values()),
                tablas_excluidas=(1 - tabla_detectada) >= 0.90)
    res = dict(controles=ctrl, recuperacion=rec, alterado=alt, falsas_alarmas=fa,
               tablas_detectadas=tabla_detectada, criterios=crit, valida=all(crit.values()))
    SAL.mkdir(exist_ok=True)
    with open(SAL / "validacion.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    (SAL / "validacion.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


def tarea_corpus(x):
    f = cargar_ficha(x["quipu_id"], int(x["record_index"]))
    p, obs = p_v4(f, 1000, [SEM, 37, zlib.crc32(f.ficha_id.encode()), 9])
    return dict(ficha=f.ficha_id, procedencia=x["procedencia"], cuerdas=int(x["n_cuerdas"]), p=p,
                sierra=round(float(obs[0]), 4), local=round(float(obs[1]), 4))


def corpus():
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv", encoding="utf-8")) if x["evaluable"] == "True"]
    ev = [x for x in ev if int(x["n_cuerdas"]) <= 500]   # enmienda: solo el rango validado (README, Ronda 17)
    with ProcessPoolExecutor(4) as ex:
        filas = list(ex.map(tarea_corpus, ev))
    con = [r for r in filas if r["sierra"] > 0 or r["local"] > 0]
    def exceso(sel):
        g = [r for r in con if sel(r)]
        k, n = sum(r["p"] <= 0.05 for r in g), len(g)
        pb = sum(comb(n, i) * 0.05 ** i * 0.95 ** (n - i) for i in range(k, n + 1)) if n else None
        return dict(con_candidato=n, p_le_005=k, esperado=round(0.05 * n, 1), p_binomial=None if pb is None else round(pb, 4))
    res = dict(total=exceso(lambda r: True), por_tamano={
        "<=30": exceso(lambda r: r["cuerdas"] <= 30), "31-100": exceso(lambda r: 30 < r["cuerdas"] <= 100),
        ">100": exceso(lambda r: r["cuerdas"] > 100)})
    con.sort(key=lambda r: (r["p"], -max(r["sierra"], r["local"])))
    res["top15"] = con[:15]
    SAL.mkdir(exist_ok=True)
    with open(SAL / "corpus.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(con[0]))
        w.writeheader()
        w.writerows(con)
    (SAL / "corpus.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    modo = sys.argv[1]
    {"controles": lambda: print(controles()), "validar": validar, "corpus": corpus}[modo]()
