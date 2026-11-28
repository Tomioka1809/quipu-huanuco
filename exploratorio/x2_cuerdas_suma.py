"""X2: ¿los totales S1 y S2 de los candidatos E4b son cuerdas suma? Pre-registro en exploratorio/README.md.

(a) suma directa: S1 ≈ suma(HA) o S2 ≈ suma(HB), tolerancia relativa 1 %.
(b) S igual a la suma de alguna corrida contigua de >= 2 cuerdas de su mitad. Se compara la tasa observada
    con 1000 barajadas de las cuerdas de la ficha (mismas posiciones de S, HA y HB).
"""
import csv
import json
import zlib
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "x2_resultados"
SAL.mkdir(parents=True, exist_ok=True)
N_PERM = 1000


def rango(s):
    a, b = s.split("-")
    return int(a) - 1, int(b)  # 1-based inclusivo -> [a, b)


def suma_corrida(H, S):
    if np.isnan(S) or S <= 0 or np.isnan(H).any():
        return False
    c = np.concatenate([[0], np.cumsum(H)])
    n = len(H)
    for i in range(n):
        for j in range(i + 2, n + 1):
            if c[j] - c[i] == S:
                return True
    return False


def evalua(v, ha, hb, s1, s2):
    HA, HB = v[ha[0]:ha[1]], v[hb[0]:hb[1]]
    S1, S2 = v[s1], v[s2]
    directa = (abs(S1 - HA.sum()) <= 0.01 * max(HA.sum(), 1)) or (abs(S2 - HB.sum()) <= 0.01 * max(HB.sum(), 1))
    corrida = int(suma_corrida(HA, S1)) + int(suma_corrida(HB, S2))
    return bool(directa), corrida


def main():
    filas, obs_corr, nulo_corr = [], 0, np.zeros(N_PERM)
    for r in csv.DictReader(open(RAIZ / "exploratorio" / "e4b_resultados" / "lista.csv")):
        if not r["det_S1"]:
            continue
        q, ri = r["ficha"].split("#")
        f = cargar_ficha(q, int(ri))
        ha, hb = rango(r["det_HA"]), rango(r["det_HB"])
        s1, s2 = int(r["det_S1"]) - 1, int(r["det_S2"]) - 1
        d, c = evalua(f.values, ha, hb, s1, s2)
        obs_corr += c
        rng = np.random.default_rng([20261128, 2, zlib.crc32(r["ficha"].encode())])
        disp = np.where(~np.isnan(f.values))[0]
        for k in range(N_PERM):
            v = f.values.copy()
            v[disp] = v[rng.permutation(disp)]
            nulo_corr[k] += evalua(v, ha, hb, s1, s2)[1]
        filas.append(dict(ficha=r["ficha"], p_grupos=round(float(r["p_ficha_grupos"]), 4),
                          S1=f.values[s1], S2=f.values[s2], sumHA=f.values[ha[0]:ha[1]].sum(),
                          sumHB=f.values[hb[0]:hb[1]].sum(), suma_directa=d, totales_suma_corrida=c))
    filas.sort(key=lambda x: x["p_grupos"])
    p = (1 + (nulo_corr >= obs_corr).sum()) / (N_PERM + 1)
    res = dict(n_candidatos=len(filas),
               suma_directa=sum(x["suma_directa"] for x in filas),
               totales_suma_corrida_obs=int(obs_corr), totales_posibles=2 * len(filas),
               totales_suma_corrida_nulo_media=round(float(nulo_corr.mean()), 2), p=round(float(p), 4),
               top6=filas[:6])
    with open(SAL / "candidatos.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False, default=float))
    print(json.dumps(res, indent=2, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
