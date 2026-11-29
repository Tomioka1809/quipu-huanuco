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

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas, usar_sin_nudos_cero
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
    usar_sin_nudos_cero()   # lectura oficial (Ronda 13): una cuerda sin nudos vale 0
    v3 = rj(RAIZ / "resultados_v3" / "resumen.json")
    x13, x14 = rj(EX / "x13_resultados" / "resumen.json"), rj(EX / "x14_resultados_w1" / "resumen.json")
    a3 = rj(EX / "a345_resultados" / "a3.json")
    x16, x17 = rj(EX / "x16_resultados" / "resumen.json")["candidatos"], rj(EX / "x17_resultados" / "resumen.json")["candidatos"]
    x18, x22 = rj(EX / "x18_resultados" / "resumen.json")["candidatos"], rj(EX / "x22_resultados" / "resumen.json")
    x23v = rj(EX / "x30_resultados" / "validacion.json")                     # lectura oficial (X30)
    x29, x31 = rj(EX / "x29_resultados" / "resumen.json"), rj(EX / "x31_resultados" / "resumen.json")
    x23c = dict(p_le_005=x31["p_le_005_10000"], con_candidato=x29["con_candidato"], esperado=x29["esperado"])
    e5g, e6b = rj(EX / "e5_resultados" / "resumen_grupos.json"), rj(EX / "e6b_resultados" / "resumen.json")

    top = v3["v3_forma"]["top5"]
    r = modelo_rojas()
    _, dr = puntaje(r.values, r.group_sizes, W=[1.0], detalle=True)

    # ¿Funciona? Detector integrado en tres escenarios (X23)
    sig = ["0.00", "0.10", "0.20", "0.30"]
    rec = x23v["recuperacion"]
    series = [("Perfil de Rojas", "#b5463c", [rec[f"exacto_rojas@{k}"]["x23"] for k in sig]),
              ("Lectura de Murra", "#c9a64a", [rec[f"exacto_murra@{k}"]["x23"] for k in sig]),
              ("Mismo tipo, reparto distinto", "#6b4a2f", [rec.get(f"alterado@{k}", {}).get("x23") for k in sig])]
    graf = barras_recuperacion(series, ["sin error", "10 % de error", "20 % de error", "30 % de error"],
                               w=760, h=320, titulo="Quipus escondidos que el método encuentra")
    vals = [v for _, _, vs in series for v in vs if v is not None]
    fp = x23v["falsos_positivos"]["x23"]

    # Candidatos: lista oficial (sin nudos = 0), p de 10 000 permutaciones (X31), evidencia de X30
    ev = {x["ficha"]: x for x in rj(EX / "x30_resultados" / "oficial.json")}
    x27 = {x["ficha"]: x for x in csv.DictReader(open(EX / "x27_resultados" / "orden.csv", encoding="utf-8"))}
    # Lista oficial (regla de adopción de X37): X31 sin los candidatos con > 50 % de cuerdas rotas (QU0049, QU0491)
    x31o = {x["ficha"]: float(x["p_10000"]) for x in csv.DictReader(open(EX / "x31_resultados" / "orden.csv", encoding="utf-8"))}
    resp = rj(EX / "x37_resultados" / "evidencia_respaldo.json")["QU0198"]
    ev["QU0198#1"] = dict(ficha="QU0198#1", lente="v3-forma", sumas_v3=resp["sumas"], rango_modelo_real=resp["especifico"],
                          magnitud_p=resp["magnitud_p"], p_corridas=resp["corridas_p"], formato_tabla=resp["tabla"],
                          auditoria=dict(rotas=resp["rotas"], cuerdas=resp["de"]))
    OFICIAL = ["QU0118#1", "QU0155#1", "QU0485#1", "QU0432#1", "QU0198#1"]
    top = [ev[f] for f in OFICIAL]
    for i, x in enumerate(top, 1):
        x["puesto"], x["p"] = i, x31o[x["ficha"]]
    FUERTE = "QU0118#1"
    MUSEO = {"QU0118#1": "Museo Etnológico de Berlín · \"Marquez\"", "QU0155#1": "Museo Etnológico de Berlín · Ica",
             "QU0485#1": "Inkawasi, Cañete", "QU0432#1": "Museo Etnológico de Berlín · Pisco",
             "QU0198#1": "Museo Etnológico de Berlín · sin sitio"}
    CORTO = {"QU0118#1": "más evidencia", "QU0155#1": "Ica", "QU0485#1": "Inkawasi", "QU0432#1": "Pisco",
             "QU0198#1": "sin sitio"}

    def pruebas(x):
        lista = [(x.get("rango_modelo_real") or 999) <= 9]                 # específico: 5 % de los 180 órdenes
        if x.get("lente") == "v3-forma":
            lista.append((x.get("magnitud_p") or 1) <= 0.05)
        lista += [(x.get("p_corridas") or 1) <= 0.05, not x.get("formato_tabla")]
        return sum(lista), len(lista)

    def parecido(x):
        if x.get("lente") == "v3-forma":
            return " / ".join(str(v) for v in x["sumas_v3"])
        return f'secciones de {x["sumas_embudo"].split(" / ")[0]} y {x["sumas_embudo"].split(" / ")[1]}'

    filas = []
    for x in top:
        k, n = pruebas(x)
        au = x.get("auditoria") or {}
        esp = x.get("rango_modelo_real")
        filas.append(
            f'<tr class="{"nuc" if x["ficha"] == FUERTE else ""}"><td>{x["puesto"]}</td>'
            f'<td><b>{x["ficha"][:-2]}</b><br><span class="mut">{MUSEO[x["ficha"]]}</span></td>'
            f'<td>{parecido(x)}</td><td>1 en {round(1 / x["p"])}</td>'
            f'<td>{"—" if esp is None or x.get("lente") != "v3-forma" else ("sí" if esp <= 9 else "no")}</td>'
            f'<td><b>{k} de {n}</b></td><td>{au.get("rotas", "—")} de {au.get("cuerdas", "—")}</td></tr>')
    tabla_top = "".join(filas)
    p244 = float(x27["QU0244#1"]["p_10000"])      # lectura anterior (X27)

    # Candidato de cerca: QU0118
    f501 = cargar_ficha("QU0118", 1)
    _, d501 = puntaje(f501.values, f501.group_sizes, W=[1.0], detalle=True)
    cerca = quipu_svg(f501, d501.pos, lo=max(1, d501.pos["A"][0] - 2), hi=min(len(f501.values), d501.pos["S2"] + 2),
                      w=1150, h=190)
    barras501 = seis_barras(d501.sumas, titulo="QU0118 frente a Huánuco")
    k501, n501 = pruebas(ev[FUERTE])

    html = PLANTILLA
    rep = {
        "__QUIPU_TITULO__": quipu_svg(r, dr.pos, w=1150, h=240, oscuro=True),
        "__SEIS__": seis_barras(dr.sumas, w=560, h=230, comparar=False, titulo="Seis categorías de Huánuco"),
        "__GRAF__": graf, "__RECMIN__": f"{round(100 * min(vals))}-{round(100 * max(vals))} %",
        "__FP__": pct(fp, True), "__FP_N__": f"{round(fp * 60)} de cada 60",
        "__K23__": f'{x23c["p_le_005"]} de {x23c["con_candidato"]}', "__ESP23__": f'{round(x23c["esperado"])}',
        "__TOP__": tabla_top, "__CERCA__": cerca, "__BARRAS501__": barras501,
        "__K501__": f"{k501} de {n501}", "__P501__": f'1 en {round(1 / float(ev[FUERTE]["p_integrado"]))}',
        "__P244__": f"{p244:.2f}",
        "__X22__": f'{x22["control_QU1001"]["p"]:.4f}',
        "__CTRL_MURRA__": f'{puntaje(modelo_murra().values, modelo_murra().group_sizes, W=[1.0])[0]:.2f}',
        "__CHIPS__": "".join(f'<span class="cand {"nuc" if x["ficha"] == FUERTE else ""}">{x["ficha"][:-2]}'
                             f'<small>{CORTO[x["ficha"]]}</small></span>' for x in top),
    }
    for k, v in rep.items():
        html = html.replace(k, str(v))
    (SAL / "index.html").write_text(html, encoding="utf-8")
    print(SAL / "index.html")
    if a.pdf:
        chrome = next((p for p in (shutil.which("chrome"), shutil.which("chromium"),
                                   str(Path.home() / ".cache/ms-playwright/chromium-1243/chrome-linux64/chrome"),
                                   r"C:\Program Files\Google\Chrome\Application\chrome.exe",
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
  <div class="kicker">Hackatón Global del Quipu 2026 · Pregunta 2</div>
  <h1>¿Qué quipus arqueológicos registran<br>lo mismo que el de Huánuco?</h1>
  <p class="big mut" style="margin-top:18px;max-width:950px">Buscamos en 398 quipus el tipo de registro que un khipukamayuq leyó ante los visitadores en 1549, y proponemos cinco candidatos para revisión arqueológica. Una cuerda sin nudos vale 0.</p>
  <div style="position:absolute;left:64px;right:64px;bottom:56px">__QUIPU_TITULO__</div>
  <div class="foot">QU1001, reconstrucción de Alejo Rojas · las seis categorías resaltadas</div>
</section>

<section class="slide">
  <div class="kicker">La respuesta en una lámina</div>
  <h2>Cinco quipus candidatos; QU0118 es el que reúne más evidencia</h2>
  <div class="grid3" style="margin-top:26px">
    <div class="kpi card"><b>__RECMIN__</b><span>de los quipus tipo Huánuco que escondimos dentro de quipus reales los encuentra el método</span></div>
    <div class="kpi card"><b>__FP__</b><span>de falsas alarmas: __FP_N__ quipus sin nada escondido</span></div>
    <div class="kpi card"><b>__K23__</b><span>quipus con un parecido difícil de atribuir al azar; el azar daría unos __ESP23__. Este tipo de registro es raro en el corpus</span></div>
  </div>
  <div style="margin-top:30px">__CHIPS__</div>
  <p class="big" style="margin-top:26px">Son <b>candidatos para un arqueólogo, no hallazgos</b>: damos para cada uno la evidencia a favor y en contra.</p>
</section>

<section class="slide">
  <div class="kicker">El documento</div>
  <h2>Un khipukamayuq leyó este quipu ante los visitadores en 1549</h2>
  <div class="grid2">
    <div>
      <p>Visita de Mori y Malpartida a los chupaychu de Huánuco: <b>4.000 casas</b>, cuatro waranqa. El quipu decía cuántas personas daba el grupo a cada servicio.</p>
      <p style="margin-top:14px">Rojas lo reconstruye en dos secciones: servicios <b>al Inka</b> (800 + 700) y servicios <b>locales</b> (800 + 580), cada una cerrada por una cuerda de <b>500</b>.</p>
      <p class="quote" style="margin-top:22px">"Si identifican el patrón de las seis categorías tributarias, ya tienen resuelto medio problema."</p>
      <p class="mut" style="margin-top:6px">Alejo Rojas, charla del modelo (27-nov)</p>
      <p style="margin-top:14px">Rojas lo llama <b>un quipu de planificación estatal</b>: reparte el trabajo entre el Inka y la comunidad.</p>
    </div>
    <div class="card" style="text-align:center">__SEIS__
      <p class="mut" style="font-size:15px">A y B: al Inka · C y D: locales · E y F: cierres de 500</p></div>
  </div>
  <div class="foot">Fuente: visita de 1549 (trad. de Murra); QU1001, reconstrucción de Alejo Rojas</div>
</section>

<section class="slide">
  <div class="kicker">Qué buscamos</div>
  <h2>Un tipo de documento se reconoce por su organización, no por sus números</h2>
  <div class="grid2">
    <div class="card">
      <p><b>Lo que buscamos</b> (lo que comparten las dos lecturas del documento, la de Rojas y la de Murra)</p>
      <ul class="limpia" style="margin-top:8px">
        <li>Dos secciones de categorías, una junto a la otra</li>
        <li>Cada sección va de mayor a menor</li>
        <li>Dos cuerdas de cierre casi iguales al final</li>
        <li>Un reparto parecido entre las seis categorías</li>
        <li>Las dos secciones registran cosas distintas: no son copia una de otra</li>
      </ul>
    </div>
    <div class="card">
      <p><b>Lo que dejamos fuera, y por qué</b></p>
      <ul class="limpia" style="margin-top:8px">
        <li><b>Los números exactos:</b> cambian entre las dos lecturas, y otra comunidad, con otro número de casas, tendría otros</li>
        <li><b>El color absoluto:</b> cada khipukamayuq tenía sus convenciones ("tu blanco es mi marrón")</li>
        <li><b>La escala:</b> mil casas o cuatro mil dan el mismo reparto</li>
        <li><b>Nada:</b> una cuerda sin nudos vale 0, como confirmó el especialista; solo 96 cuerdas con nudos ilegibles quedan fuera</li>
      </ul>
    </div>
  </div>
  <p class="big" style="margin-top:26px">Como dos boletas de tiendas distintas: los montos cambian, el formato es el mismo.</p>
</section>

<section class="slide">
  <div class="kicker">Otros documentos de 1549</div>
  <h2>La visita de Canta y Guaura muestra cómo se ven otros géneros</h2>
  <div class="grid2" style="gap:30px">
    <div>
      <p><b>Un censo repite el mismo bloque por pueblo</b>, y cada bloque cierra con su suma exacta:</p>
      <table style="margin-top:8px">
        <tr><th>Pueblo</th><th>Casados · mancebos · viudas · viejos</th><th>Suma</th></tr>
        <tr><td>Vitan</td><td>60 · 20 · 10 · 12</td><td>CII = 102</td></tr>
        <tr><td>Mayacatama</td><td>25 · 20 · 15 · 10 (principales)</td><td>LXX = 70</td></tr>
      </table>
      <p style="margin-top:14px"><b>El tributo se asigna en pares iguales:</b> maíz D y trigo D (500 y 500), mantas C y anacos C (100 y 100), colchones VI y toldos VI.</p>
    </div>
    <div class="card">
      <p><b>Lo que esto cambia en el método</b></p>
      <ul class="limpia" style="margin-top:8px">
        <li>Huánuco registra sus categorías <b>una vez</b>. Si un bloque se repite en el mismo quipu, lo marcamos como posible tabla (un censo, una cuenta por unidad)</li>
        <li>Los cierres 500 y 500 se leen como <b>dos cuotas iguales</b>, no como sumas</li>
        <li>Las cifras "siguen formas utilizadas en los registros de khipus" (editores)</li>
      </ul>
    </div>
  </div>
  <div class="foot">Pärssinen y Kiviharju, <i>Textos andinos</i> II, doc. 36 (AGI, Patronato 95B, fols. 110-122)</div>
</section>

<section class="slide">
  <div class="kicker">Cómo lo buscamos</div>
  <h2>Cuatro pasos, con las reglas escritas antes de mirar</h2>
  <div class="grid2">
    <div>
      <div class="paso"><i>1</i><p><b>Encontrar la organización:</b> en cada quipu, dos grupos de cuerdas seguidos, cada uno partido en dos bloques, y dos cuerdas de cierre después.</p></div>
      <div class="paso"><i>2</i><p><b>Medir el parecido de dos maneras:</b> el reparto entre las seis categorías, y la forma (secciones que pesan parecido y van de mayor a menor).</p></div>
      <div class="paso"><i>3</i><p><b>¿Puede ser casualidad?</b> Reordenamos al azar los grupos de cuerdas del mismo quipu miles de veces. Si el parecido casi nunca aparece en el desorden, no es casualidad.</p></div>
      <div class="paso"><i>4</i><p><b>Elegir:</b> los cinco cuyo parecido es menos explicable por azar.</p></div>
    </div>
    <div class="card">
      <p><b>Controles</b></p>
      <p class="mut" style="margin-top:6px">El método reconoce el modelo con las dos lecturas del documento: Rojas 1.00 y Murra __CTRL_MURRA__ (1 = idéntico).</p>
      <p style="margin-top:16px"><b>Registro verificable</b></p>
      <p class="mut" style="margin-top:6px">Cada regla y cada prueba quedaron guardadas con fecha antes de correrlas. Los cambios están declarados en una bitácora.</p>
      <p style="margin-top:16px"><b>Datos</b></p>
      <p class="mut" style="margin-top:6px">Solo cuatro datos por cuerda: su número, su posición, su grupo y si está rota.</p>
    </div>
  </div>
</section>

<section class="slide">
  <div class="kicker">¿El método funciona?</div>
  <h2>Escondimos quipus tipo Huánuco en 60 quipus reales: el método los encuentra</h2>
  <div class="grid2" style="grid-template-columns:780px 1fr;gap:24px">
    <div>__GRAF__</div>
    <div>
      <p class="big">Sin error encuentra más de 9 de cada 10; con <b>30 %</b> de error en cada cuerda, de 8 a 9 de cada 10.</p>
      <p style="margin-top:16px">Funciona con la lectura de Rojas, con la de Murra y con comunidades que repartieron distinto (cada categoría ×0.6 a ×1.4).</p>
      <p style="margin-top:16px">En los mismos 60 quipus <b>sin nada escondido</b>, da falsa alarma en __FP_N__ (__FP__).</p>
    </div>
  </div>
</section>

<section class="slide">
  <div class="kicker">Pregunta 2</div>
  <h2>Los cinco candidatos y su evidencia</h2>
  <table>
    <tr><th>#</th><th>Quipu</th><th>Lo que se parece a Huánuco (A / B / C / D / E / F)</th><th>Probabilidad de azar</th><th>Específico</th><th>Pruebas que resiste</th><th>Cuerdas rotas</th></tr>
    __TOP__
  </table>
  <p style="font-size:16px;margin-top:12px"><b>Específico:</b> calza mejor con el orden real de Huánuco que con cualquier otro orden de las mismas sumas. <b>Pruebas:</b> específico, con la escala del modelo (solo si se eligió por el reparto), resiste otro tipo de desorden, y su bloque aparece una sola vez.</p>
  <p class="mut" style="font-size:15px;margin-top:6px">Huánuco: 800 / 700 / 800 / 580 / 500 / 500. El orden no cambia al repetir el cálculo con 10 000 reordenamientos.</p>
</section>

<section class="slide">
  <div class="kicker">Un candidato de cerca</div>
  <h2>QU0118 (Museo de Berlín): el candidato con más evidencia</h2>
  <div class="grid2" style="grid-template-columns:1fr 1fr;gap:20px">
    <div class="card" style="text-align:center">__BARRAS501__<p class="mut" style="font-size:15px">gris = Huánuco · color = QU0118</p></div>
    <div>
      <ul class="limpia">
        <li>Reparto parecido al de Huánuco: 246 / 425 / 338 / 243 / 50 / 80.</li>
        <li>Calza con el orden real de Huánuco mejor que con 173 de los otros 179 órdenes.</li>
        <li>Números del tamaño del modelo (total 1382). Probabilidad de azar: __P501__. Resiste __K501__ pruebas.</li>
        <li>Solo 1 de sus 18 cuerdas está rota, y su bloque aparece una sola vez.</li>
        <li>Límites: no resiste el desorden por corridas; los cierres (50 y 80) no son iguales; procedencia "Marquez", sin contexto de hallazgo.</li>
      </ul>
    </div>
  </div>
  <div style="margin-top:8px">__CERCA__</div>
</section>

<section class="slide dark">
  <div class="kicker">Qué significa el resultado</div>
  <h2>El tipo de registro de Huánuco es raro en este corpus</h2>
  <div class="grid2" style="grid-template-columns:1fr 1fr">
    <div>
      <p class="big">Encontramos __K23__ quipus con un parecido difícil de atribuir al azar. <b>El azar solo daría unos __ESP23__.</b></p>
      <p class="big" style="margin-top:16px">Como el método encuentra casi todos los que escondimos, <b>si este tipo de registro fuera común aquí, lo habríamos visto.</b></p>
    </div>
    <div class="card">
      <p><b>Coherente con la historia</b></p>
      <ul class="limpia" style="margin-top:8px">
        <li>Cada quipu registraba un evento: un plan de reparto de servicios de una unidad de casas se espera en pocos quipus</li>
        <li>Gran parte del corpus son cuentas de almacén (Inkawasi) y contextos funerarios</li>
        <li>Rojas esperaría estos planes en Leymebamba y Arica; ahí el mejor es QU0241 (Leymebamba, p = 0.040 con la lectura de ceros)</li>
        <li>La lógica de color de Huánuco es distintiva (p = __X22__), pero ningún candidato la repite</li>
      </ul>
    </div>
  </div>
</section>

<section class="slide">
  <div class="kicker">Para el arqueólogo</div>
  <h2>Lo que entregamos y lo que habría que revisar</h2>
  <div class="grid2">
    <div>
      <ul class="limpia">
        <li><b>QU0118</b> (Museo de Berlín): averiguar qué lugar es su procedencia "Marquez".</li>
        <li><b>QU0155 y QU0485:</b> candidatos con las dos lecturas de las cuerdas sin nudos; en QU0485 la mitad de esas cuerdas están rotas.</li>
        <li><b>QU0432</b> (Pisco): el parecido más específico del corpus, con números muy chicos.</li>
        <li>Descartamos los candidatos montados sobre cuerdas rotas (QU0049 y QU0491).</li>
        <li><b>QU0501</b> (Inkawasi): el mejor con la lectura anterior; ¿registro único o tabla de cuentas?</li>
      </ul>
    </div>
    <div class="card">
      <p><b>Siguiente paso</b></p>
      <p style="margin-top:8px">Una firma de la <b>variante local</b> (las seis categorías que Rojas espera en la costa): ya encuentra el 82-100 % de los casos escondidos con 0-2 % de falsas alarmas; falta aplicarla al corpus.</p>
      <p style="margin-top:8px">Cada transcripción colonial de <i>Textos andinos</i> puede ser un modelo nuevo, probado con el mismo método: por ejemplo, el censo y el tributo de Canta (1549).</p>
      <p style="margin-top:12px">Repo con cada regla pre-registrada, la ficha de evidencia de cada candidato y una bitácora con nuestros errores. Uso de IA declarado.</p>
    </div>
  </div>
  <p class="big" style="margin-top:34px"><b>Cinco candidatos con su evidencia, y un método probado que cualquiera puede repetir con otro documento.</b></p>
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
