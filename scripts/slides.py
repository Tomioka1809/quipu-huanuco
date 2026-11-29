"""Genera las láminas del pitch: slides/index.html (navegable con las flechas) y slides/pitch.pdf.

Uso: python scripts/slides.py [--pdf]   (con PYTHONPATH=src)
Lee los resultados guardados; no recalcula nada. Las láminas solo contienen resúmenes (sumas de los candidatos),
no el corpus.
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import subprocess
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha, modelo_rojas
from quipu_huanuco.firma_v3 import OBJETIVO, puntaje

RAIZ = Path(__file__).resolve().parents[1]
EX = RAIZ / "exploratorio"
SAL = RAIZ / "slides"
BCOL = ["#2a6f97", "#61a5c2", "#bc4749", "#e5989b", "#6a994e", "#a7c957"]
ETQ = ["A", "B", "C", "D", "E", "F"]


def rj(p):
    p = Path(p)
    if not p.exists():
        return None
    b = p.read_bytes()
    try:
        return json.loads(b.decode("utf-8"))
    except UnicodeDecodeError:          # algunos JSON se escribieron con la codificación de Windows
        return json.loads(b.decode("cp1252"))


def pct(x, dec=False):
    if x is None:
        return "—"
    if dec and 100 * x < 10 and round(100 * x) != 100 * x:
        return f"{100 * x:.1f} %"
    return f"{round(100 * x)} %"


def seis_barras(sumas, w=520, h=230, titulo="", comparar=True):
    """Barras de las seis categorías (gris = Huánuco) en SVG."""
    t = OBJETIVO / OBJETIVO.sum()
    x = np.array(sumas, float)
    x = x / x.sum()
    mx = max(t.max(), x.max())
    bw, gap = 30, 22
    s = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{titulo}">']
    for j in range(6):
        x0 = 24 + j * (2 * bw + gap)
        h1, h2 = 160 * t[j] / mx, 160 * x[j] / mx
        if comparar:
            s.append(f'<rect x="{x0}" y="{190 - h1}" width="{bw}" height="{h1}" fill="#b9b4aa"/>')
            s.append(f'<text x="{x0 + bw / 2}" y="{184 - h1}" class="lbl">{int(OBJETIVO[j])}</text>')
            s.append(f'<rect x="{x0 + bw + 2}" y="{190 - h2}" width="{bw}" height="{h2}" fill="{BCOL[j]}"/>')
            s.append(f'<text x="{x0 + 1.5 * bw + 2}" y="{184 - h2}" class="lbl">{int(round(sumas[j]))}</text>')
            s.append(f'<text x="{x0 + bw}" y="212" class="ax">{ETQ[j]}</text>')
        else:
            s.append(f'<rect x="{x0}" y="{190 - h1}" width="{2 * bw}" height="{h1}" fill="{BCOL[j]}"/>')
            s.append(f'<text x="{x0 + bw}" y="{182 - h1}" class="lbl big">{int(OBJETIVO[j])}</text>')
            s.append(f'<text x="{x0 + bw}" y="212" class="ax">{ETQ[j]}</text>')
    return "".join(s) + "</svg>"


def quipu_svg(f, pos=None, lo=1, hi=None, w=1100, h=210, oscuro=False):
    hi = hi or f.n
    grupo = np.repeat(np.arange(len(f.group_sizes)), f.group_sizes)
    cortes = sum(grupo[i - 1] != grupo[i - 2] for i in range(lo + 1, hi + 1))
    gap = 14
    paso = max(12.0, (w - 30 - cortes * gap) / (hi - lo + 1))       # que el dibujo ocupe el ancho pedido
    xs, x = {}, 20
    for i in range(lo, hi + 1):
        if i > lo and grupo[i - 1] != grupo[i - 2]:
            x += gap
        xs[i] = x
        x += paso
    W = x + 10
    vals = f.values[lo - 1:hi]
    vmax = np.nanmax(vals) if np.isfinite(vals).any() else 1
    cord = "#d9cbb0" if oscuro else "#6b5640"
    s = [f'<svg viewBox="0 0 {W:.0f} {h}" width="{W:.0f}" height="{h}" role="img" aria-label="quipu">',
         f'<line x1="6" y1="22" x2="{W - 6}" y2="22" stroke="{cord}" stroke-width="6" stroke-linecap="round"/>']
    if pos:
        rang = dict(A=pos["A"], B=pos["B"], C=pos["C"], D=pos["D"], E=(pos["S1"], pos["S1"]), F=(pos["S2"], pos["S2"]))
        for j, k in enumerate(ETQ):
            a, b = rang[k]
            if a in xs and b in xs:
                s.append(f'<rect x="{xs[a] - 9}" y="28" width="{xs[b] - xs[a] + 18}" height="{h - 40}" rx="6" '
                         f'fill="{BCOL[j]}" opacity="{0.28 if oscuro else 0.18}"/>')
                s.append(f'<text x="{(xs[a] + xs[b]) / 2}" y="{h - 4}" class="ax" fill="{BCOL[j]}">{k}</text>')
    for i in range(lo, hi + 1):
        v = f.values[i - 1]
        L = 16 if not np.isfinite(v) else 26 + (h - 80) * np.log1p(v) / np.log1p(vmax)
        c = "#efe7d6" if oscuro else "#8a6a48"
        s.append(f'<line x1="{xs[i]}" y1="22" x2="{xs[i]}" y2="{22 + L:.0f}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>')
        s.append(f'<circle cx="{xs[i]}" cy="{22 + L * 0.55:.0f}" r="3.2" fill="{"#c9a64a" if oscuro else "#4b2d1a"}"/>')
    return "".join(s) + "</svg>"


def barras_recuperacion(series, etiquetas, w=600, h=250, titulo=""):
    """series: [(nombre, color, [valores 0-1])]; etiquetas: categorías del eje x."""
    n, k = len(etiquetas), len(series)
    base, alto = h - 34, h - 64
    gw = (w - 60) / n
    bw = min(26, (gw - 16) / k)
    s = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{titulo}">']
    for y in (0.5, 1.0):
        yy = base - alto * y
        s.append(f'<line x1="40" y1="{yy}" x2="{w - 10}" y2="{yy}" stroke="#e3ded3"/>'
                 f'<text x="34" y="{yy + 4}" class="ax" text-anchor="end">{int(y * 100)} %</text>')
    for i, et in enumerate(etiquetas):
        x0 = 50 + i * gw
        for j, (nom, col, vals) in enumerate(series):
            v = vals[i]
            if v is None:
                continue
            hh = alto * v
            xx = x0 + j * (bw + 3)
            s.append(f'<rect x="{xx}" y="{base - hh}" width="{bw}" height="{hh}" fill="{col}" rx="2"/>')
            s.append(f'<text x="{xx + bw / 2}" y="{base - hh - 5}" class="lbl sm">{round(100 * v)}</text>')
        s.append(f'<text x="{x0 + k * (bw + 3) / 2}" y="{base + 20}" class="ax">{et}</text>')
    s.append("</svg>")
    ley = "".join(f'<span class="ley"><i style="background:{c}"></i>{nom}</span>' for nom, c, _ in series)
    return "".join(s) + f'<div class="leyenda">{ley}</div>'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", action="store_true")
    a = ap.parse_args()
    SAL.mkdir(exist_ok=True)
    v3 = rj(RAIZ / "resultados_v3" / "resumen.json")
    x13, x14 = rj(EX / "x13_resultados" / "resumen.json"), rj(EX / "x14_resultados_w1" / "resumen.json")
    a3 = rj(EX / "a345_resultados" / "a3.json")
    x16, x17 = rj(EX / "x16_resultados" / "resumen.json")["candidatos"], rj(EX / "x17_resultados" / "resumen.json")["candidatos"]
    x18, x22 = rj(EX / "x18_resultados" / "resumen.json")["candidatos"], rj(EX / "x22_resultados" / "resumen.json")
    x23v, x23c = rj(EX / "x23_resultados" / "validacion.json"), rj(EX / "x23_resultados" / "corpus.json")
    e5g, e6b = rj(EX / "e5_resultados" / "resumen_grupos.json"), rj(EX / "e6b_resultados" / "resumen.json")

    top = v3["v3_forma"]["top5"]
    r = modelo_rojas()
    _, dr = puntaje(r.values, r.group_sizes, W=[1.0], detalle=True)

    # Potencia
    sig = ["0.00", "0.10", "0.20", "0.30"]
    rec_v3 = [x14["recuperacion"][f"rojas@{s}"]["v3"] for s in sig]
    rec_emb = [x13["recuperacion"][f"rojas@{s}"]["embudo"]["recuperacion"] for s in sig]
    rec_e6 = [x13["recuperacion"][f"rojas@{s}"]["e6"]["recuperacion"] for s in sig]
    mur_v3 = [x14["recuperacion"][f"murra@{s}"]["v3"] for s in sig]
    mur_emb = [x13["recuperacion"][f"murra@{s}"]["embudo"]["recuperacion"] for s in sig]
    series_ex = [("v3-forma (seis categorías)", "#b0802a", rec_v3), ("Embudo (sumas de mitades)", "#6b4a2f", rec_emb),
                 ("Alineamiento de secuencias", "#9aa3b5", rec_e6)]
    if x23v:
        series_ex.insert(0, ("Integrado (las dos lentes)", "#b5463c",
                             [x23v["recuperacion"][f"exacto_rojas@{s}"]["x23"] for s in sig]))
    graf_rojas = barras_recuperacion(series_ex, ["0 %", "10 %", "20 %", "30 %"], w=640, h=330, titulo="Recuperación, perfil de Rojas")
    s_mur = [("v3-forma", "#b0802a", mur_v3), ("Embudo", "#6b4a2f", mur_emb)]
    s_a3 = [("v3-forma", "#b0802a", [a3["recuperacion"][k]["v3"] for k in ("0.00", "0.10", "0.20")]),
            ("Embudo", "#6b4a2f", [a3["recuperacion"][k]["embudo"] for k in ("0.00", "0.10", "0.20")])]
    if x23v:
        s_mur.insert(0, ("Integrado", "#b5463c", [x23v["recuperacion"][f"exacto_murra@{s}"]["x23"] for s in sig]))
        s_a3.insert(0, ("Integrado", "#b5463c", [x23v["recuperacion"][f"alterado@{k}"]["x23"] for k in ("0.00", "0.10", "0.20")]))
    graf_murra = barras_recuperacion(s_mur, ["0 %", "10 %", "20 %", "30 %"], w=470, h=190)
    graf_a3 = barras_recuperacion(s_a3, ["0 %", "10 %", "20 %"], w=470, h=190)
    fp_txt = (f"Falsas alarmas en los 60 quipus sin nada plantado: v3 {pct(x14['falsos_positivos']['v3'], True)}, "
              f"embudo {pct(x13['falsos_positivos']['embudo']['recuperacion'], True)}"
              + (f", integrado {pct(x23v['falsos_positivos']['x23'], True)}" if x23v else "")
              + f", alineamiento {pct(x13['falsos_positivos']['e6']['recuperacion'], True)}")

    # Candidatos: top 5 del detector integrado (X23), con la evidencia de X24
    ev = {x["ficha"]: x for x in rj(EX / "x24_resultados" / "evidencia.json")}
    top = [x for x in rj(EX / "x24_resultados" / "evidencia.json") if x.get("puesto") and x["puesto"] <= 5]
    top.sort(key=lambda x: x["puesto"])
    x27 = {x["ficha"]: x for x in csv.DictReader(open(EX / "x27_resultados" / "orden.csv", encoding="utf-8"))}
    for x in top:
        x["p_integrado"] = float(x27[x["ficha"]]["p_10000"]) if x["ficha"] in x27 else x["p_integrado"]
    f6 = sorted((x for x in x27.values() if x["ficha"] not in {t["ficha"] for t in top}), key=lambda x: float(x["p_10000"]))[0]
    sexto = dict(ficha=f6["ficha"], p_integrado=float(f6["p_10000"]))
    LENTE = {"v3-forma": "Seis categorías"}

    def lente(x):
        if x["ficha"] == "QU0501#1":
            return "Las dos"
        return LENTE.get(x["lente"], "Embudo")

    def parecido(x):
        if x.get("lente") == "v3-forma":
            return " / ".join(str(v) for v in x["sumas_v3"])
        return f'mitades {x["sumas_embudo"]}, totales {x["totales_embudo"].replace(".0", "")}'

    filas = []
    for x in top:
        esp = x.get("rango_modelo_real")
        au = x.get("auditoria") or {}
        filas.append(
            f'<tr class="{"nuc" if x["ficha"] == "QU0501#1" else ""}"><td>{x["puesto"]}</td>'
            f'<td><b>{x["ficha"][:-2]}</b><br><span class="mut">{x["procedencia"] or "sin procedencia"}</span></td>'
            f'<td>{lente(x)}</td><td>{x["p_integrado"]:.3f}</td><td>{parecido(x)}</td>'
            f'<td>{"—" if esp is None else f"{esp}.º de 180"}</td><td>{au.get("rotas", "—")} de {au.get("cuerdas", "—")}</td></tr>')
    tabla_top = "".join(filas)

    # Candidato de cerca: QU0501 (el que reúne más señales)
    f501 = cargar_ficha("QU0501", 1)
    _, d501 = puntaje(f501.values, f501.group_sizes, W=[1.0], detalle=True)
    cerca = quipu_svg(f501, d501.pos, lo=d501.pos["A"][0] - 2, hi=d501.pos["S2"] + 2, w=1150, h=190)
    barras501 = seis_barras(d501.sumas, titulo="QU0501 frente a Huánuco")
    rec_int = [x23v["recuperacion"][k]["x23"] for k in x23v["recuperacion"]]

    # Pregunta 3
    from math import comb

    def p_bin(k, n):
        return sum(comb(n, i) * 0.05 ** i * 0.95 ** (n - i) for i in range(k, n + 1))

    kv, nv = v3["v3_forma"]["p_le_005"], v3["con_candidato"]
    mejor = e5g["por_variante"][e5g["variante_global"]]
    filas_p3 = [("Firma v3-forma", f"{kv} de {nv}", v3["v3_forma"]["esperado_005"], f"{p_bin(kv, nv):.2f}"),
                ("Embudo, nulo de grupos", mejor["X"], round(mejor["esperado"], 1), f'{e5g["p_global"]:.2f}'),
                ("Alineamiento, nulo de grupos", e6b["exceso"]["rojas"]["p_le_005"], e6b["exceso"]["rojas"]["esperado"],
                 f'{e6b["exceso"]["rojas"]["p"]:.2f}')]
    if x23c:
        filas_p3.insert(1, ("Detector integrado", f'{x23c["p_le_005"]} de {x23c["con_candidato"]}', x23c["esperado"],
                            f'{p_bin(x23c["p_le_005"], x23c["con_candidato"]):.2f}'))
    tabla_p3 = "".join(f"<tr><td>{a_}</td><td>{b_}</td><td>{c_}</td><td>{d_}</td></tr>" for a_, b_, c_, d_ in filas_p3)

    html = PLANTILLA
    rep = {
        "__QUIPU_TITULO__": quipu_svg(r, dr.pos, w=1150, h=240, oscuro=True),
        "__SEIS__": seis_barras(dr.sumas, w=560, h=230, comparar=False, titulo="Seis categorías de Huánuco"),
        "__G_ROJAS__": graf_rojas, "__G_MURRA__": graf_murra, "__G_A3__": graf_a3, "__FP__": fp_txt,
        "__TOP__": tabla_top, "__CERCA__": cerca, "__BARRAS501__": barras501, "__P3__": tabla_p3,
        "__RECMIN__": f"{round(100 * min(rec_int))}-{round(100 * max(rec_int))} %",
        "__FPX23__": pct(x23v["falsos_positivos"]["x23"], True),
        "__K23__": f'{x23c["p_le_005"]}',
        "__ESP23__": f'{x23c["esperado"]}',
        "__SEXTO__": f'{sexto["ficha"][:-2]} (p = {sexto["p_integrado"]:.3f})',
        "__X22__": f'{x22["control_QU1001"]["p"]:.4f}',
        "__CHIPS__": "".join(f'<span class="cand {"nuc" if x["ficha"] == "QU0501#1" else ""}">{x["ficha"][:-2]}'
                             f'<small>{"el más sólido" if x["ficha"] == "QU0501#1" else lente(x).lower()}</small></span>' for x in top),
        "__LECTURA_POT__": "Cada lente ve mejor un tipo de parecido; el detector integrado mira con las dos y no pierde contra ninguna.",
    }
    for k, v in rep.items():
        html = html.replace(k, str(v))
    (SAL / "index.html").write_text(html, encoding="utf-8")
    print(SAL / "index.html")
    if a.pdf:
        chrome = next((p for p in (shutil.which("chrome"), r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                                   r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe") if p and Path(p).exists()), None)
        if chrome:
            subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                            f"--print-to-pdf={SAL / 'pitch.pdf'}", (SAL / "index.html").as_uri()], check=True,
                           capture_output=True, timeout=120)
            print(SAL / "pitch.pdf")


PLANTILLA = r"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Quipus tipo Huánuco · pitch</title>
<style>
@page{size:1280px 720px;margin:0}
:root{--ink:#1d2235;--night:#1b2238;--text:#22252e;--mut:#5e6472;--line:#e3ded3;--gold:#c9a64a;--red:#b5463c;--brown:#6b4a2f}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#2b2f3a}
body{font-family:"Segoe UI",Calibri,Arial,sans-serif;color:var(--text)}
.slide{width:1280px;height:720px;position:relative;overflow:hidden;background:#fff;margin:24px auto;padding:56px 64px;page-break-after:always;break-after:page}
@media print{html,body{background:#fff}.slide{margin:0}}
.dark{background:var(--night);color:#f4efe4}
h1{font-family:Cambria,Georgia,serif;font-size:52px;line-height:1.1;font-weight:700}
h2{font-family:Cambria,Georgia,serif;font-size:38px;line-height:1.15;margin-bottom:22px}
p,li,td,th{font-size:19px;line-height:1.45}
.mut{color:var(--mut)}.dark .mut{color:#b9b4a6}
.kicker{font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:var(--gold);font-weight:700;margin-bottom:14px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.kpi b{display:block;font-family:Cambria,Georgia,serif;font-size:64px;line-height:1;color:var(--red)}
.kpi span{display:block;margin-top:10px;font-size:18px;color:var(--mut)}
.card{background:#f6f4ef;border-radius:14px;padding:18px 22px}
.dark .card{background:#262e48}
.big{font-size:24px;line-height:1.4}
table{border-collapse:collapse;width:100%}td,th{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{font-size:15px;color:var(--mut);font-weight:600}
tr.nuc td{background:#fbf3df}
.paso{display:grid;grid-template-columns:52px 1fr;gap:14px;margin:12px 0;align-items:start}
.paso i{font-style:normal;width:44px;height:44px;border-radius:50%;background:var(--gold);color:#fff;font-weight:700;font-size:20px;display:grid;place-items:center}
svg text{font-family:"Segoe UI",Calibri,Arial,sans-serif}
.lbl{font-size:12px;text-anchor:middle;fill:#3b3f4a}.lbl.big{font-size:15px;font-weight:700}.lbl.sm{font-size:11px}
.ax{font-size:13px;text-anchor:middle;fill:#5e6472;font-weight:600}
.dark .ax{fill:#d9d2c2}
.leyenda{margin-top:6px}.ley{font-size:14px;color:var(--mut);margin-right:16px;white-space:nowrap}.ley i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.foot{position:absolute;left:64px;bottom:22px;font-size:13px;color:var(--mut)}
.dark .foot{color:#9f9a8d}
.quote{font-family:Cambria,Georgia,serif;font-style:italic;font-size:22px;line-height:1.4}
.cand{display:inline-block;border-radius:12px;padding:10px 18px;margin:0 10px 0 0;font-size:22px;font-weight:700;background:#f6f4ef;color:#5e6472}
.cand.nuc{background:#b5463c;color:#fff}.cand small{display:block;font-size:13px;font-weight:400;opacity:.85}
.tag{display:inline-block;border:1px solid var(--gold);color:var(--brown);border-radius:999px;padding:3px 12px;font-size:15px;margin:4px 6px 0 0}
.dark .tag{color:#f4efe4}
ul.limpia{list-style:none}ul.limpia li{margin:10px 0;padding-left:28px;position:relative}ul.limpia li:before{content:"";position:absolute;left:4px;top:11px;width:10px;height:10px;border-radius:50%;background:var(--gold)}
</style></head><body>

<section class="slide dark">
  <div class="kicker">Hackatón Global del Quipu 2026 · Pregunta 2 (y 1 y 3)</div>
  <h1>¿Qué quipus del corpus<br>se parecen al de Huánuco?</h1>
  <p class="big mut" style="margin-top:18px;max-width:900px">Buscamos el patrón de seis categorías tributarias de 1549 en 398 quipus, con un método que primero probamos con quipus plantados.</p>
  <div style="position:absolute;left:64px;right:64px;bottom:56px">__QUIPU_TITULO__</div>
  <div class="foot">QU1001, reconstrucción de Alejo Rojas · bloques A-F resaltados</div>
</section>

<section class="slide">
  <div class="kicker">La respuesta en una lámina</div>
  <h2>Cinco candidatos; QU0501 es el que reúne más señales</h2>
  <div class="grid3" style="margin-top:26px">
    <div class="kpi card"><b>__RECMIN__</b><span>de los quipus tipo Huánuco que plantamos los detecta el detector integrado (tres escenarios)</span></div>
    <div class="kpi card"><b>__FPX23__</b><span>de falsas alarmas en quipus reales sin nada plantado</span></div>
    <div class="kpi card"><b>__K23__</b><span>quipus distinguibles del azar, cuando por azar se esperaban __ESP23__: el género es raro en este corpus</span></div>
  </div>
  <div style="margin-top:30px">__CHIPS__</div>
  <p class="big" style="margin-top:26px">Pregunta 3: <b>ningún método encuentra más quipus tipo Huánuco que los que da el azar</b>. Como el método casi no se los pierde, el negativo es informativo.</p>
</section>

<section class="slide">
  <div class="kicker">El modelo</div>
  <h2>Un khipukamayuq leyó este quipu ante los visitadores en 1549</h2>
  <div class="grid2">
    <div>
      <p>Los chupaychu de Huánuco: <b>4.000 casas</b>, cuatro waranqa. El quipu listaba en 26 cuerdas a cuántas personas daban a cada servicio del Inka.</p>
      <p style="margin-top:14px">Rojas lo reconstruye en dos mitades de tres categorías: <b>estatal</b> 800 + 700 (total 500) y <b>local</b> 800 + 580 (total 500).</p>
      <p class="quote" style="margin-top:22px">"Si identifican el patrón de las seis categorías tributarias, ya tienen resuelto medio problema."</p>
      <p class="mut" style="margin-top:6px">Alejo Rojas, charla del modelo (27-nov)</p>
      <p style="margin-top:14px">Rojas lo llama <b>un quipu de planificación estatal</b>: reparte servicios laborales entre el Inka y lo local.</p>
    </div>
    <div class="card" style="text-align:center">__SEIS__
      <p class="mut" style="font-size:15px">A y B estatales, C y D locales, E y F totales</p></div>
  </div>
  <div class="foot">Fuente: visita de Mori y Malpartida (1549), trad. de Murra; QU1001 de la organización</div>
</section>

<section class="slide">
  <div class="kicker">Coherencia etnohistórica</div>
  <h2>Cada regla del método sale de la fuente</h2>
  <table>
    <tr><th style="width:52%">Lo que dice la etnohistoria</th><th>Lo que mide el método</th></tr>
    <tr><td>El tributo se organizaba por unidades decimales de casas: otra comunidad tendría otros números</td><td>Comparamos el <b>reparto</b> entre las seis categorías, sin escala</td></tr>
    <tr><td>Las mitades registran cosas distintas (Inka frente a lo local)</td><td>Descartamos mitades que son copia una de otra, como los quipus pareados de Inkawasi</td></tr>
    <tr><td>Cada quipu registraba un evento concreto</td><td>Buscamos un tipo de evento, no una plantilla; esperamos pocos casos</td></tr>
    <tr><td>"Tu blanco es mi marrón": cada khipukamayuq tenía sus convenciones de color</td><td>No puntuamos el color absoluto; probamos el color <b>relativo</b> (qué bloques lo comparten)</td></tr>
    <tr><td>Otra visita de 1549 (Canta): el censo repite un bloque por pueblo; Huánuco registra sus categorías una vez</td><td>Marcamos los bloques que se repiten en el mismo quipu como "formato de tabla"</td></tr>
    <tr><td>En Canta el tributo se asigna en pares iguales (maíz 500 y trigo 500)</td><td>E y F se comparan como dos cuotas casi iguales, no como sumas</td></tr>
    <tr><td>"Vacío no es cero" (guía del modelo)</td><td>Un candidato con una cuerda sin valor no entra</td></tr>
  </table>
</section>

<section class="slide">
  <div class="kicker">Método</div>
  <h2>Cómo buscamos, con la regla escrita antes de mirar</h2>
  <div class="grid2">
    <div>
      <div class="paso"><i>1</i><p><b>Candidatos:</b> dos grupos seguidos (A | B y C | D) y dos cuerdas a continuación (E, F).</p></div>
      <div class="paso"><i>2</i><p><b>Sin copias:</b> fuera las mitades que repiten la misma cuenta.</p></div>
      <div class="paso"><i>3</i><p><b>Dos lentes:</b> el reparto de las seis categorías (800 / 700 / 800 / 580 / 500 / 500) y la forma de dos mitades que suman parecido.</p></div>
      <div class="paso"><i>4</i><p><b>¿Azar?</b> Desordenamos los grupos del propio quipu 1000 veces, repetimos la búsqueda con las dos lentes y corregimos por haber mirado dos veces.</p></div>
      <div class="paso"><i>5</i><p><b>Top 5:</b> los cinco de menor p.</p></div>
    </div>
    <div class="card">
      <p><b>Antes de abrir el corpus</b></p>
      <p class="mut" style="margin-top:6px">Cada regla y cada prueba quedaron guardadas en git con fecha. Los cambios posteriores están declarados.</p>
      <p style="margin-top:16px"><b>Controles</b></p>
      <p class="mut" style="margin-top:6px">El modelo se reconoce a sí mismo (Rojas 1.00; Murra 0.97). Las mitades copiadas y las cuerdas sin valor quedan fuera.</p>
      <p style="margin-top:16px"><b>Dos lecturas del modelo</b></p>
      <p class="mut" style="margin-top:6px">La reconstrucción de Rojas y la traducción de Murra del documento de 1549.</p>
    </div>
  </div>
</section>

<section class="slide">
  <div class="kicker">¿El método funciona?</div>
  <h2>Plantamos quipus tipo Huánuco: el método los encuentra</h2>
  <div class="grid2" style="grid-template-columns:660px 1fr;gap:24px">
    <div><p class="mut" style="font-size:16px">Perfil exacto de Rojas, según el ruido agregado a cada cuerda</p>__G_ROJAS__</div>
    <div>
      <p class="mut" style="font-size:16px">Lectura de Murra</p>__G_MURRA__
      <p class="mut" style="font-size:16px;margin-top:8px">Mismo género, reparto alterado (×0.6 a ×1.4)</p>__G_A3__
    </div>
  </div>
  <p style="font-size:17px;margin-top:4px">__FP__. __LECTURA_POT__</p>
</section>

<section class="slide">
  <div class="kicker">Pregunta 2</div>
  <h2>Los cinco candidatos y su evidencia</h2>
  <table>
    <tr><th>#</th><th>Quipu</th><th>Lente</th><th>p</th><th>Lo que se parece (A / B / C / D / E / F)</th><th>Específico</th><th>Cuerdas rotas</th></tr>
    __TOP__
  </table>
  <p style="margin-top:14px">p con 10 000 permutaciones: el orden es el mismo en 10 de 10 semillas. QU0501 es el único que eligen las dos lentes y otro equipo (una propuesta pública), con un parecido específico. 6.º: __SEXTO__, específico y con la escala del modelo. Ninguno sobrevive a la corrección por comparaciones múltiples: son candidatos para un arqueólogo.</p>
  <p class="mut" style="font-size:16px;margin-top:6px">Huánuco: 800 / 700 / 800 / 580 / 500 / 500. "Específico": puesto del orden real de Huánuco entre sus 180 reordenamientos (1.º = calza mejor con el real).</p>
</section>

<section class="slide">
  <div class="kicker">Un candidato de cerca</div>
  <h2>QU0501 (Inkawasi): el candidato con más señales</h2>
  <div class="grid2" style="grid-template-columns:1fr 1fr;gap:20px">
    <div class="card" style="text-align:center">__BARRAS501__<p class="mut" style="font-size:15px">gris = Huánuco · color = QU0501</p></div>
    <div>
      <ul class="limpia">
        <li>Lo eligen las dos lentes: el reparto de seis categorías y las mitades que suman igual (219 y 219).</li>
        <li>Calza con el orden real de Huánuco mejor que con sus 179 reordenamientos.</li>
        <li>Otro equipo, con otro método (una propuesta pública), lo pone 2.º.</li>
        <li>Viene de Inkawasi, un centro administrativo inca.</li>
        <li>Límite: 6 de 23 cuerdas rotas; sus sumas son mínimos.</li>
        <li>Advertencia: su bloque de grupos se repite tres veces; puede ser una tabla de cuentas.</li>
      </ul>
    </div>
  </div>
  <div style="margin-top:8px">__CERCA__</div>
</section>

<section class="slide dark">
  <div class="kicker">Pregunta 3</div>
  <h2>¿Regularidad o coincidencia?</h2>
  <div class="grid2" style="grid-template-columns:1.1fr 1fr">
    <div class="card"><table style="color:#f4efe4">
      <tr><th style="color:#b9b4a6">Método</th><th style="color:#b9b4a6">Observado</th><th style="color:#b9b4a6">Esperado por azar</th><th style="color:#b9b4a6">p</th></tr>
      __P3__</table></div>
    <div>
      <p class="big">Ningún método encuentra más quipus tipo Huánuco que el azar.</p>
      <p class="big" style="margin-top:16px">Pero el método detecta casi todos los que plantamos: <b>si el género fuera común aquí, lo habríamos visto.</b></p>
      <p class="mut" style="margin-top:10px">Si el catalogador agrupó distinto, una búsqueda sin grupos (rama experimental) detecta el 67 % de esos casos sin falsas alarmas, y tampoco encuentra exceso.</p>
      <p class="mut" style="margin-top:16px">Coherente con la etnohistoria: cada quipu registraba un evento, y gran parte del corpus son cuentas de almacén y contextos funerarios.</p>
    </div>
  </div>
  <p class="mut" style="margin-top:22px">Color relativo: la lógica de color de Huánuco es distintiva (p = __X22__), pero ningún candidato la reproduce: el parecido es numérico.</p>
</section>

<section class="slide">
  <div class="kicker">Transparencia y siguiente paso</div>
  <h2>Lo que entregamos y lo que haría un arqueólogo</h2>
  <div class="grid2">
    <div>
      <ul class="limpia">
        <li>Repo con cada regla pre-registrada, más de 20 experimentos rotulados y una bitácora con nuestros errores.</li>
        <li>Demo en vivo: el modelo, los candidatos y un explorador de 112 quipus.</li>
        <li>Uso de IA declarado módulo por módulo.</li>
        <li>Límites: el modelo es una reconstrucción; el ranking depende del estado físico de las cuerdas.</li>
      </ul>
    </div>
    <div class="card">
      <p><b>Siguiente paso</b></p>
      <p style="margin-top:8px">Cada transcripción colonial de <i>Textos andinos</i> (Pärssinen y Kiviharju) puede ser un modelo nuevo para el mismo método.</p>
      <p style="margin-top:12px">Revisar en el archivo de Inkawasi el contexto de QU0501: ¿registro único o tabla de cuentas?</p>
      <div style="margin-top:16px"><span class="tag">pre-registro</span><span class="tag">quipus plantados</span><span class="tag">nulo de grupos</span><span class="tag">color relativo</span></div>
    </div>
  </div>
  <p class="big" style="margin-top:40px"><b>Un candidato fuerte para revisar con un arqueólogo: QU0501.</b> Y un método validado que cualquiera puede repetir con otro modelo documental.</p>
  <div class="foot">github.com/Tomioka1809/quipu-huanuco</div>
</section>

<script>
document.addEventListener("keydown",e=>{const s=[...document.querySelectorAll(".slide")];const y=window.scrollY;
 let i=s.findIndex(x=>x.offsetTop+10>=y);if(e.key==="ArrowRight"||e.key==="PageDown"||e.key===" "){e.preventDefault();(s[Math.min(i+1,s.length-1)]).scrollIntoView();}
 if(e.key==="ArrowLeft"||e.key==="PageUp"){e.preventDefault();(s[Math.max(i-1,0)]).scrollIntoView();}});
</script>
</body></html>"""


if __name__ == "__main__":
    main()
