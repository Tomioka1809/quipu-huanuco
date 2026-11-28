"""Genera demo/index.html: dibujo de quipus (modelo y candidatos) y resultados.

Uso: uv run python scripts/demo.py
El HTML contiene valores del corpus. Por eso demo/ está en .gitignore (las bases prohíben redistribuir
el dataset) y la demo se genera localmente para mostrarla en vivo.
"""

from __future__ import annotations

import csv
import html
import json
import shutil
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "demo" / "index.html"

COLORES = {"W": "#f4f1e8", "AB": "#c39060", "MB": "#8b5a33", "KB": "#4b2d1a", "BL": "#4a78b5",
           "GG": "#6f7d5c", "NB": "#a07850", "LB": "#d4b48a", "RL": "#b5463c", "PR": "#7a4a8a",
           "B": "#f4f1e8", "MC": "#c39060", "MO": "#4b2d1a", "0G": "#8c8c8c", "YB": "#c9a64a",
           "DB": "#5a3d28", "BG": "#9a8f6a", "GR": "#888888", "R": "#b5463c", "G": "#5f8a4f",
           "LG": "#a8b89a", "BS": "#7a5c3c", "SR": "#c56a4a", "HB": "#6a4a30", "FR": "#a05040"}


def color_de(c: str | None) -> tuple[str, str | None]:
    if not c:
        return "#cccccc", None
    partes = c.split("|")[0].replace("-", ":").split(":")
    a = COLORES.get(partes[0], "#999999")
    b = COLORES.get(partes[1], "#999999") if len(partes) > 1 else None
    return a, b


def dibujar(f, marcas: dict | None = None, ventana: tuple[int, int] | None = None, titulo: str = "") -> str:
    """SVG de un quipu. marcas: {"A": (a0, a1), "B": (b0, b1), "S": [s1, s2]} (1-indexado, inclusivo)."""
    n = f.n
    lo, hi = ventana or (1, n)
    sizes = f.group_sizes
    grupo = np.repeat(np.arange(len(sizes)), sizes)
    paso, gap, x = 22, 14, 30
    xs = {}
    for i in range(lo, hi + 1):
        if i > lo and grupo[i - 1] != grupo[i - 2]:
            x += gap
        xs[i] = x
        x += paso
    W = x + 20
    H = 250
    vals = f.values
    vmax = np.nanmax(vals[lo - 1:hi]) if np.isfinite(vals[lo - 1:hi]).any() else 1
    out = [f'<svg viewBox="0 0 {W} {H}" width="{min(W, 1400)}" role="img" aria-label="{html.escape(titulo)}">']
    out.append(f'<line x1="10" y1="40" x2="{W - 10}" y2="40" stroke="var(--cordon)" stroke-width="5" stroke-linecap="round"/>')
    if marcas:
        for k, cls in (("A", "ma"), ("B", "mb")):
            if k in marcas:
                a0, a1 = marcas[k]
                if a0 in xs and a1 in xs:
                    out.append(f'<rect class="{cls}" x="{xs[a0] - 9}" y="48" width="{xs[a1] - xs[a0] + 18}" height="170" rx="6"/>')
                    out.append(f'<text class="etq" x="{xs[a0] - 6}" y="232">{"Mitad A" if k == "A" else "Mitad B"}</text>')
        for s in marcas.get("S", []):
            if s in xs:
                out.append(f'<rect class="ms" x="{xs[s] - 9}" y="48" width="18" height="170" rx="6"/>')
        if marcas.get("S") and marcas["S"][0] in xs:
            out.append(f'<text class="etq" x="{xs[marcas["S"][0]] - 6}" y="232">Totales</text>')
    for i in range(lo, hi + 1):
        v, c = vals[i - 1], f.colors[i - 1]
        largo = 40 + (110 * (np.log1p(v) / np.log1p(vmax)) if np.isfinite(v) else 20)
        a, b = color_de(c)
        xi = xs[i]
        out.append(f'<line x1="{xi}" y1="40" x2="{xi}" y2="{40 + largo:.0f}" stroke="#00000055" stroke-width="8" stroke-linecap="round"/>')
        out.append(f'<line x1="{xi}" y1="40" x2="{xi}" y2="{40 + largo:.0f}" stroke="{a}" stroke-width="6" '
                   f'stroke-linecap="round" class="cuerda"><title>#{i} · {"sin valor" if not np.isfinite(v) else int(v)} · {html.escape(c or "?")}</title></line>')
        if b:
            out.append(f'<line x1="{xi}" y1="44" x2="{xi}" y2="{40 + largo:.0f}" stroke="{b}" stroke-width="6" stroke-dasharray="4 4"/>')
        etiqueta = "·" if not np.isfinite(v) else str(int(v))
        out.append(f'<text class="val" x="{xi}" y="{40 + largo + 14:.0f}" text-anchor="middle">{etiqueta}</text>')
        out.append(f'<text class="num" x="{xi}" y="30" text-anchor="middle">{i}</text>')
    out.append("</svg>")
    return "\n".join(out)


def ventana_de(f, x: dict) -> tuple[int, int]:
    a0 = int(x["det_HA"].split("-")[0])
    fin = int(float(x["det_S2"])) if x.get("det_S2") else int(x["det_HB"].split("-")[1])
    return max(1, a0 - 3), min(f.n, fin + 3)


def marcas_de(x: dict) -> dict:
    m = {"A": tuple(map(int, x["det_HA"].split("-"))), "B": tuple(map(int, x["det_HB"].split("-")))}
    if x.get("det_S1"):
        m["S"] = [int(float(x["det_S1"])), int(float(x["det_S2"]))]
    return m


def tabla(filas: list[list], cab: list[str]) -> str:
    h = "".join(f"<th>{html.escape(c)}</th>" for c in cab)
    b = "".join("<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in f) + "</tr>" for f in filas)
    return f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"


def tarjeta(x: dict, extra: str = "") -> str:
    f = cargar_ficha(x["quipu_id"], int(x["record_index"]))
    datos = (f"<b>{html.escape(x['ficha'])}</b> · {html.escape(x.get('procedencia') or 'procedencia desconocida')} · "
             f"{html.escape(x.get('museo', ''))}<br>variante {x['variante_min']} · p (cuerdas) = {float(x['p_ficha']):.4f}"
             f" · A = {x['det_A']} · B = {x['det_B']} · d = {float(x['det_d']):.3f}"
             + (f" · totales {x['det_valS1']} / {x['det_valS2']}" if x.get("det_S1") else "") + extra)
    return f'<div class="card"><p>{datos}</p>{dibujar(f, marcas_de(x), ventana_de(f, x), x["ficha"])}</div>'


def main():
    SALIDA.parent.mkdir(exist_ok=True)
    v1 = json.loads((RAIZ / "resultados" / "corpus.json").read_text())
    v2 = json.loads((RAIZ / "resultados_v2" / "corpus.json").read_text())
    base = {x["ficha"]: x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv"))}
    top = list(csv.DictReader(open(RAIZ / "resultados_v2" / "top.csv")))
    # Preferir la corrida corregida de E1 (la original tiene p por ficha sesgados por redondeo).
    e1p = RAIZ / "exploratorio" / "e1_resultados_corregido"
    if not (e1p / "resumen.json").exists():
        e1p = RAIZ / "exploratorio" / "e1_resultados"
    e1 = json.loads((e1p / "resumen.json").read_text()) if (e1p / "resumen.json").exists() else None
    e1f = {r["ficha"]: r for r in csv.DictReader(open(e1p / "fichas.csv"))} if e1 else {}
    e2 = list(csv.DictReader(open(RAIZ / "exploratorio" / "e2_resultados" / "candidatos.csv")))
    e2d = {r["ficha"]: r for r in e2}
    # Lista exploratoria: E4b (mitades no paralelas, nulo de grupos de E5). E4 quedó invalidada por un bug.
    e4b = list(csv.DictReader(open(RAIZ / "exploratorio" / "e4b_resultados" / "lista.csv")))
    e5g = json.loads((RAIZ / "exploratorio" / "e5_resultados" / "resumen_grupos.json").read_text())
    e5c = json.loads((RAIZ / "exploratorio" / "e5_resultados" / "resumen_cuerdas.json").read_text())
    e1c = RAIZ / "exploratorio" / "e1_resultados_corregido" / "resumen.json"
    if e1c.exists():
        e1 = json.loads(e1c.read_text())

    rojas, murra = modelo_rojas(), modelo_murra()
    sec_modelo = (dibujar(rojas, {"A": (1, 6), "B": (7, 21), "S": [25, 26]}, titulo="QU1001 Rojas")
                  + "<p class='nota'>Lectura de Murra (texto de 1549): mitad A = cuerdas 1-8, B = 9-21.</p>"
                  + dibujar(murra, {"A": (1, 8), "B": (9, 21), "S": [25, 26]}, titulo="QU1001 Murra"))
    filas_v2 = [[k, v["X"], v["esperado"], v["p"]] for k, v in v2["por_variante"].items()]
    filas_e1 = [[k, v["X"], v["esperado"], v["p"]] for k, v in e1["por_variante"].items()] if e1 else []
    top_html = "".join(
        tarjeta(dict(x, **{"museo": base[x["ficha"]]["museo"]}),
                f" · mitades: {e2d.get(x['ficha'], {}).get('clase', '?')}"
                + (f" · p (grupos) = {float(e1f[x['ficha']]['p_ficha_grupos']):.4f}" if x["ficha"] in e1f else ""))
        for x in top[:6])
    def tarjeta_e4b(r):
        x = dict(base[r["ficha"]])
        x.update({k: v for k, v in r.items() if v not in (None, "")})
        return tarjeta(x, f" · razón de largo {r['razon_largo']} · similitud {r['similitud']}"
                       f" · p (grupos, E5) = {float(r['p_ficha_grupos']):.4f}")
    filas_e5 = [[k, e5c["por_variante"][k]["X"], e5c["por_variante"][k]["esperado"], e5c["por_variante"][k]["p"],
                 e5g["por_variante"][k]["esperado"], e5g["por_variante"][k]["p"]] for k in e5c["por_variante"]]

    # --- Ronda 2 y embudo ---
    ex = RAIZ / "exploratorio"
    rj = lambda p: json.loads((ex / p).read_text())
    x8, x2, x1, x9 = rj("x8_resultados/resumen.json"), rj("x2_resultados/resumen.json"), \
        rj("x1_resultados/resumen.json"), rj("x9_resultados/resumen.json")
    x11, e3b = rj("x11_resultados/resumen.json"), rj("e3b_resultados/resumen.json")
    e6, e6b = rj("e6_resultados/resumen.json"), rj("e6b_resultados/resumen.json")
    x13 = rj("x13_resultados/resumen.json")
    x10 = {r["ficha"]: r for r in csv.DictReader(open(ex / "x10_resultados" / "distancias.csv")) if r["fuente"] == "E4b"}
    x6 = (ex / "x6_verificar_completo.txt").read_text().strip().splitlines()[-1]
    e4b.sort(key=lambda r: float(r["p_ficha_grupos"]))
    n_le05 = sum(float(r["p_ficha_grupos"]) <= 0.05 for r in e4b)
    pasos = [("Fichas evaluables", v2["fichas_evaluables"]), ("Tienen la forma (v2)", len(v2["fichas_que_pasan_alguna"])
             if isinstance(v2["fichas_que_pasan_alguna"], list) else v2["fichas_que_pasan_alguna"]),
             ("Mitades no paralelas", len(e4b)), ("p ≤ 0.05 (nulo de grupos)", n_le05), ("Top 5", 5)]
    embudo_html = "".join(
        f'<div class="paso"><div class="barra" style="width:{max(6, 100 * n / pasos[0][1]):.1f}%">{n}</div>'
        f'<span>{html.escape(t)}</span></div>' for t, n in pasos)
    top5_html = "".join(tarjeta_e4b(r) for r in e4b[:5])
    sexto_html = tarjeta_e4b(e4b[5])
    q231 = next(r for r in e4b if r["ficha"] == "QU0231#1")
    d231 = x10["QU0231#1"]
    pos231 = e3b["c_embudo"]["puestos"]["QU0231#1"]
    filas_231 = [
        ["Embudo (forma + mitades distintas)", f"p con nulo de grupos = {float(q231['p_ficha_grupos']):.4f} (puesto 5 de 50)"],
        ["Valores (X10)", f"A / B = {d231['A']} / {d231['B']} frente a Rojas 2000 / 1880 (distancia {d231['d_Rojas']}) "
                          f"y Murra 2030 / 1720 ({d231['d_Murra']})"],
        ["Vecinos globales (E3b)", f"puesto {pos231} de {e3b['fichas']} entre los más parecidos a QU1001"],
        ["Alineamiento de secuencias (E6)", f"puesto {e6['c_embudo']['puestos']['QU0231#1']} de {e6['fichas']} "
                                            "(Smith-Waterman con valor, posición y color)"],
        ["Composición", f"razón de largo de mitades {q231['razon_largo']} (Huánuco 2.5), similitud {q231['similitud']}"],
    ]

    x12 = rj("x12_resultados/resumen.json")
    COL = {"D": "#c9a64a", "T": "#4a78b5", "O": "#b5463c", "P": "#6a9a5b"}
    NOM = {"D": "sumas parecidas", "T": "totales parecidos", "O": "orden decreciente", "P": "mitades distintas"}
    escala = max(sum(max(0, v) for v in r["shapley"].values()) for k, r in x12.items() if not k.startswith("_"))
    def barra_shap(fid):
        r = x12[fid]
        seg = "".join(f'<span title="{NOM[j]}: {v:.2f}" style="display:inline-block;height:1.3rem;'
                      f'width:{100 * max(0, v) / escala:.1f}%;background:{COL[j]}"></span>'
                      for j, v in r["shapley"].items())
        return (f'<div class="paso"><b style="min-width:7rem">{fid.split("#")[0]}</b>'
                f'<div style="flex:1;background:var(--line);border-radius:4px;overflow:hidden">{seg}</div>'
                f'<span style="width:19rem;flex:none">p = {r["p_todos"]} · principal: {r["criterio_principal"]}</span></div>')
    shap_html = ("<div class='embudo'>" + "".join(barra_shap(f) for f in
                 ["QU0485#1", "QU0392#1", "QU0431#1", "QU0501#1", "QU0231#1"]) +
                 "<p class='nota'>Contraste (no están en el top 5):</p>" +
                 "".join(barra_shap(f) for f in ["QU0089#1", "QU0244#1"]) + "</div>" +
                 "<p>" + " ".join(f'<span style="display:inline-block;width:.9rem;height:.9rem;background:{COL[j]};'
                                  f'vertical-align:middle"></span> {NOM[j]}' for j in COL) + "</p>")
    filas_shap = [[NOM[j], x12["_media_top5"][NOM[j]]] for j in COL]
    ss = x9["sin_sitio"]
    filas_r2 = [
        ["X8", "¿Fórmula de almacén de Inkawasi?",
         f"Incahuasi {x8['tasa_formula']['Incahuasi']['tasa']:.0%} frente a {x8['tasa_formula']['resto']['tasa']:.1%} del resto; "
         f"números fijos {', '.join(str(int(v)) for v in x8['F'])}; candidatos marcados: {len(x8['candidatos_marcados'])}",
         "No: QU0485 y QU0501 se quedan"],
        ["X2", "¿Los totales son cuerdas suma?",
         f"suma directa {x2['suma_directa']}/{x2['n_candidatos']}; corrida {x2['totales_suma_corrida_obs']} frente a "
         f"{x2['totales_suma_corrida_nulo_media']} (p = {x2['p']})", "No son sumas, como en Huánuco"],
        ["X1′", "¿Catalogador o completitud?",
         f"catalogador p = {x1['bloque_catalogador']['p']}; completitud p < 1e-6; tamaño p < 1e-6",
         "Sin sesgo de catalogador; la completitud limita qué se puede encontrar"],
        ["X9", "¿Depende de un sitio?",
         "sin cada sitio: v2 p = " + ", ".join(sorted({str(v['v2_cuerdas']['p_global']) for v in ss.values()})) +
         "; E5 grupos p " + f"{min(v['e5_grupos']['p_global'] for v in ss.values())}–"
         f"{max(v['e5_grupos']['p_global'] for v in ss.values())}", "No depende de un sitio"],
        ["X10", "¿Valores del modelo?", "ninguno a ≤ 5 %; QU0231, QU0094 y QU0502 a ≤ 15 %", "QU0231 del orden del modelo"],
        ["X11", "¿El modelo es seriado en color?",
         f"modelo: bandas {x11['modelo_rojas_grupos_fisicos']['frac_banda']}, seriación "
         f"{x11['modelo_rojas_grupos_fisicos']['frac_seriado']}", "Criterio de Hyland no aplica"],
        ["E3b", "¿Vecinos de QU1001 coinciden con la firma?",
         f"vecindario real p = {e3b['a_vecindario']['p']}; coincidencia top 30 p = {e3b['b_coincidencia_top30']['e4b']['p']}",
         "No corrobora; excepción QU0231"],
        ["E6", "¿Un alineamiento de secuencias (bioinformática) elige los mismos?",
         f"top 30: {e6['b_top30']['e4b']['k']} del embudo frente a {e6['b_top30']['e4b']['esperado']} "
         f"(p = {e6['b_top30']['e4b']['p']}); control QU1001 p = {e6['control_rojas_como_ficha']['p']:.3f}",
         "Corrobora: método independiente coincide"],
        ["E6b", "¿Exceso global del alineamiento con nulo de grupos?",
         f"{e6b['exceso']['rojas']['p_le_005']} frente a {e6b['exceso']['rojas']['esperado']} "
         f"(p = {e6b['exceso']['rojas']['p']}); coincidencia p = {e6b['top30_e4b']['p']}",
         "Sin exceso global; la coincidencia se mantiene"],
        ["X13", "¿Los encontraríamos si existieran? (inyección y recuperación)",
         "embudo: " + ", ".join(f"σ {k.split('@')[1]} → {v['embudo']['recuperacion']:.0%}"
                                for k, v in x13["recuperacion"].items() if k.startswith("rojas"))
         + f"; falsos positivos {x13['falsos_positivos']['embudo']['recuperacion']:.1%}",
         "Negativo informativo: si existieran, los veríamos"],
        ["X12", "¿Por qué los 5? (Shapley)", "principal: sumas parecidas en 4 de 5; orden en QU0392",
         "Los elige el balance de sumas"],
        ["X6", "¿Se reproduce todo?", x6, "Reproducible"],
    ]

    page = f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Quipus tipo Huánuco</title>
<style>
:root{{--bg:#fbfaf7;--fg:#222;--muted:#666;--cordon:#6b5640;--line:#e3ded3;--ma:rgba(74,120,181,.12);--mb:rgba(181,70,60,.12);--ms:rgba(201,166,74,.25)}}
@media (prefers-color-scheme:dark){{:root{{--bg:#16140f;--fg:#ece8df;--muted:#a59e90;--cordon:#b09a7c;--line:#3a352c;--ma:rgba(110,160,230,.18);--mb:rgba(230,110,100,.18);--ms:rgba(230,200,110,.22)}}}}
body{{font-family:system-ui,sans-serif;background:var(--bg);color:var(--fg);max-width:1200px;margin:2rem auto;padding:0 1rem;line-height:1.5}}
h1{{margin-bottom:.2rem}} h2{{margin-top:2.2rem;border-bottom:1px solid var(--line);padding-bottom:.3rem}}
.nota{{color:var(--muted);font-size:.9rem}} .card{{border:1px solid var(--line);border-radius:10px;padding:.6rem 1rem;margin:1rem 0;overflow-x:auto}}
table{{border-collapse:collapse;font-size:.9rem;margin:.5rem 0}} td,th{{border:1px solid var(--line);padding:.25rem .6rem;text-align:left}}
svg text{{fill:var(--fg)}} .val{{font-size:10px}} .num{{font-size:9px;fill:var(--muted)!important}} .etq{{font-size:11px;font-weight:600}}
.ma{{fill:var(--ma)}} .mb{{fill:var(--mb)}} .ms{{fill:var(--ms)}} .cuerda{{filter:drop-shadow(0 0 .5px #0006)}}
.big{{font-size:1.25rem;font-weight:600}}
.embudo{{margin:1rem 0}} .paso{{display:flex;align-items:center;gap:.8rem;margin:.3rem 0}}
.barra{{background:#c9a64a;color:#222;font-weight:700;padding:.25rem .6rem;border-radius:6px;text-align:right;min-width:2.5rem}}
details{{margin:1rem 0}} summary{{cursor:pointer;color:var(--muted)}}
</style></head><body>
<h1>Quipus tipo Huánuco</h1>
<p class="nota">Hackatón Global del Quipu 2026 · Pregunta 2 · Firma v1 y v2 congeladas antes de evaluar el corpus. Pasa el cursor sobre una cuerda para ver su valor y color.</p>

<h2>1. El modelo</h2>
<p>Dos mitades de tres categorías: estatal 800 + 700 + 500 = 2000; local 800 + 580 + 500 = 1880. La firma no copia los valores; busca la <b>forma</b>: dos grupos registrados consecutivos con sumas parecidas, cada uno decreciente, seguidos de dos totales casi iguales.</p>
{sec_modelo}

<h2>2. Firma v1 (estricta): {v1['fichas_que_pasan']} de {v1['fichas_evaluables']}</h2>
<p class="big">Ningún quipu del corpus reproduce la estructura estricta (esperado por azar: {v1['esperado_nulo']:.2f}).</p>
<p class="nota">Causa principal: solo 85 de 398 fichas tienen dos grupos sueltos de una cuerda contiguos (los "totales" del CSV ilustrativo).</p>

<h2>3. Firma v2: grilla de 9 variantes, búsqueda corregida</h2>
<p>Nulo de <b>cuerdas</b> (10 000 permutaciones), min-p de Westfall-Young: <b>p global = {v2['p_global_corregido']:.4f}</b> (mejor variante {v2['variante_global']}).</p>
{tabla(filas_v2, ["Variante", "Fichas que pasan", "Esperado por azar", "p"])}
{"<p>Nulo de <b>grupos enteros</b> (E1, exploratorio, " + str(e1['n_perm']) + " permutaciones): p global = " + f"{e1['p_global']:.4f}" + "</p>" + tabla(filas_e1, ["Variante", "Fichas que pasan", "Esperado (grupos)", "p"]) if e1 else ""}
<p class="nota">Al conservar el contenido de cada grupo, el esperado sube mucho: parte del exceso se debe a grupos paralelos (registros repetidos, como los quipus pareados de Inkawasi), no al arreglo tipo Huánuco.</p>

<h2>4. Top 6 de la v2 congelada (por p) · transparencia</h2>
<p class="nota">No es la respuesta: 4 de estos 6 son mitades paralelas (copias). La respuesta está en la sección 6.</p>
{top_html}

<h2>5. ¿Y si exigimos mitades no paralelas, como en Huánuco? (E5, exploratorio)</h2>
<p>La restricción "mitades no paralelas" se aplica también dentro del nulo. Con el nulo de cuerdas el exceso sigue (p global = {e5c['p_global']:.4f}); <b>con el nulo de grupos desaparece (p global = {e5g['p_global']:.2f})</b>.</p>
{tabla(filas_e5, ["Variante", "Pasan (no paralelas)", "Esperado (cuerdas)", "p (cuerdas)", "Esperado (grupos)", "p (grupos)"])}
<p class="big">Conclusión: el arreglo tipo Huánuco, más allá de la composición de los grupos, no se distingue del azar en este corpus.</p>

<h2>6. Respuesta a la pregunta 2: el embudo</h2>
<p>Un quipu <b>representa</b> el género Huánuco si (1) tiene la forma, (2) sus mitades tienen contenido distinto (no son copias)
y (3) esa forma no aparece por casualidad. <b>p</b> = de 1000 veces que desordenamos los grupos del propio quipu, qué fracción queda
igual o más parecida a Huánuco.</p>
<div class="embudo">{embudo_html}</div>
<p class="nota">El paso "mitades no paralelas" se agregó después de ver que la v2 recuperaba sobre todo copias (declarado en la bitácora).
Ninguno sobrevive a la corrección por comparaciones múltiples (BH): son candidatos para un arqueólogo, no hallazgos confirmados.</p>
{top5_html}
<details><summary>6.º, fuera por una permutación de diferencia</summary>{sexto_html}</details>

<h2>7. QU0231 (Leymebamba): el candidato más sólido</h2>
<p>Es el único con cuatro señales independientes.</p>
{tabla(filas_231, ["Señal", "Valor"])}

<h2>7b. ¿Por qué se eligieron estos 5? (valores de Shapley sobre la regla)</h2>
<p>SHAP explica modelos entrenados; nuestra selección es una <b>regla</b>, así que aplicamos su matemática (valores de Shapley exactos)
directamente sobre la regla, sin modelo sustituto. Cada barra reparte la evidencia contra el azar (−log10 p) entre los 4 criterios:
cuanto más larga una franja, más ese criterio hace improbable por azar a ese quipu.</p>
{shap_html}
{tabla(filas_shap, ["Criterio", "Shapley medio en el top 5"])}
<p class="big">Los 5 fueron elegidos sobre todo porque sus dos mitades suman casi lo mismo, algo que el azar rara vez produce
con sus mismos grupos. "Mitades distintas" casi no aporta evidencia: es el filtro que define el género (excluye copias).</p>

<h2>8. Pruebas de robustez (ronda 2, pre-registradas)</h2>
{tabla(filas_r2, ["ID", "Pregunta", "Resultado", "Veredicto"])}

<h2>9. Flujo completo del análisis</h2>
<p class="nota">Diagrama con los hiperparámetros de la firma, los valores del modelo y los resultados. <a href="flujo.html">Abrir en pantalla completa</a>.</p>
<iframe src="flujo.html" title="Flujo del análisis" style="width:100%;height:1500px;border:1px solid var(--line);border-radius:10px"></iframe>

<h2>10. Conclusión</h2>
<ul class="big">
<li>La forma estricta de Huánuco <b>no aparece</b> en el corpus (0 de 398).</li>
<li>La forma flexible aparece más que por azar, pero el exceso se explica por <b>grupos paralelos</b> (copias, doble control).</li>
<li>Con mitades distintas y un nulo que conserva los grupos, el exceso desaparece (p global {e5g['p_global']:.2f}).</li>
<li>El método tiene potencia: al plantar quipus tipo Huánuco con hasta 20 % de diferencia, los detecta en el 92-100 % de los casos (X13). <b>Si existieran, los habríamos visto.</b></li>
<li>Un segundo método independiente (alineamiento de secuencias, E6) coincide con el embudo más que por azar.</li>
<li>Los 5 del embudo son los mejores candidatos con evidencia; <b>QU0231</b> es el más sólido (cuatro señales).</li>
</ul>
</body></html>"""
    SALIDA.write_text(page)
    shutil.copyfile(RAIZ / "diagramas" / "flujo.html", SALIDA.parent / "flujo.html")
    print(SALIDA)


if __name__ == "__main__":
    main()
