"""Fichas visuales de la v3-forma: cada candidato debajo de Huánuco (perfil de seis categorías y cuerdas).

Uso: python scripts/fichas_v3.py  → resultados_v3/fichas/<ficha>.png
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from quipu_huanuco.cargar import cargar_ficha, modelo_rojas  # noqa: E402
from quipu_huanuco.firma_v3 import OBJETIVO, puntaje  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "resultados_v3" / "fichas"
FICHAS = ["QU0100#1", "QU0054#1", "QU0501#1", "QU0271#1", "QU0411#1", "QU0155#1", "QU0244#1"]
ETQ = ["A", "B", "C", "D", "E", "F"]
COL = {"A": "#2a6f97", "B": "#61a5c2", "C": "#bc4749", "D": "#e5989b", "E": "#6a994e", "F": "#a7c957"}


def tramo(ax, f, d, titulo):
    v = np.nan_to_num(f.values)
    a0 = min(d.pos["A"][0], d.pos["S1"]) - 3
    a1 = max(d.pos["S2"], d.pos["D"][1]) + 3
    a0, a1 = max(1, a0), min(f.n, a1)
    xs = np.arange(a0, a1 + 1)
    color = []
    for x in xs:
        c = "#cccccc"
        for k in "ABCD":
            if d.pos[k][0] <= x <= d.pos[k][1]:
                c = COL[k]
        if x == d.pos["S1"]:
            c = COL["E"]
        if x == d.pos["S2"]:
            c = COL["F"]
        color.append(c)
    ax.bar(xs, v[xs - 1], color=color, width=0.8)
    lim = np.concatenate([[0], np.cumsum(f.group_sizes)])
    for b in lim:
        if a0 - 1 <= b <= a1:
            ax.axvline(b + 0.5, color="#888", lw=0.6, ls=":")
    ax.set_title(titulo, fontsize=10, loc="left")
    ax.set_xlabel("cuerda (orden registrado); líneas punteadas = límites de grupo", fontsize=8)
    ax.set_ylabel("valor", fontsize=8)
    ax.tick_params(labelsize=7)


def main():
    SAL.mkdir(parents=True, exist_ok=True)
    x16 = json.load(open(RAIZ / "exploratorio" / "x16_resultados" / "resumen.json", encoding="utf-8"))["candidatos"]
    x17 = json.load(open(RAIZ / "exploratorio" / "x17_resultados" / "resumen.json", encoding="utf-8"))["candidatos"]
    v3 = json.load(open(RAIZ / "resultados_v3" / "resumen.json", encoding="utf-8"))
    pmap = {x["ficha"]: x["p"] for x in v3["v3_forma"]["top5"]}
    r = modelo_rojas()
    _, dr = puntaje(r.values, r.group_sizes, W=[1.0], detalle=True)
    t = OBJETIVO / OBJETIVO.sum()
    for fid in FICHAS:
        q, ri = fid.split("#")
        f = cargar_ficha(q, int(ri))
        s, d = puntaje(f.values, f.group_sizes, W=[1.0], detalle=True)
        x = np.array(d.sumas)
        fig = plt.figure(figsize=(10, 7.5))
        g = fig.add_gridspec(3, 1, height_ratios=[1.1, 1, 1], hspace=0.6)
        ax = fig.add_subplot(g[0])
        w = 0.38
        idx = np.arange(6)
        ax.bar(idx - w / 2, t, w, color="#999", label="Huánuco (QU1001, Rojas)")
        ax.bar(idx + w / 2, x / x.sum(), w, color=[COL[k] for k in ETQ], label=q)
        for i in idx:
            ax.text(i - w / 2, t[i], f"{OBJETIVO[i]:.0f}", ha="center", va="bottom", fontsize=7)
            ax.text(i + w / 2, x[i] / x.sum(), f"{x[i]:.0f}", ha="center", va="bottom", fontsize=7)
        ax.set_xticks(idx, ["A\nestatal", "B\nestatal", "C\nlocal", "D\nlocal", "E\ntotal", "F\ntotal"], fontsize=8)
        ax.set_ylabel("proporción del total", fontsize=8)
        ax.legend(fontsize=8, frameon=False)
        p = pmap.get(fid)
        rot = x17[fid]
        ax.set_title(f"{q}: forma {d.forma:.3f}" + (f" · p (grupos) {p:.3f}" if p else "")
                     + f" · modelo real {x16[fid]['rango']}.º de 180"
                     + f" · cuerdas rotas {rot['rotas_o_cortadas']} de {rot['cuerdas_bloques']}",
                     fontsize=10, loc="left")
        tramo(fig.add_subplot(g[1]), r, dr, "Huánuco (QU1001): bloques A-D y totales E, F")
        tramo(fig.add_subplot(g[2]), f, d, f"{q}: el mismo patrón en sus cuerdas {d.pos['HA'][0]}-{d.pos['S2']}")
        fig.savefig(SAL / f"{q}.png", dpi=150, bbox_inches="tight")
        plt.close(fig)
        print("ok", q)


if __name__ == "__main__":
    main()
