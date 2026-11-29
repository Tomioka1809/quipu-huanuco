"""Genera demo/v3.html: la demo en vivo de la solución integrada (firma v3-forma).

Uso: python scripts/demo_v3.py   (con PYTHONPATH=src)
El HTML contiene valores del corpus, por eso demo/ está en .gitignore (§8 de las bases): se genera localmente.
Secciones: modelo, método, potencia, top 5 con evidencia, 5.º contra 6.º, explorador de las 112 fichas con
candidato, pregunta 3, etnohistoria y transparencia.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas, usar_sin_nudos_cero
from quipu_huanuco.firma_v3 import OBJETIVO, puntaje

RAIZ = Path(__file__).resolve().parents[1]
EX = RAIZ / "exploratorio"
SALIDA = RAIZ / "demo" / "v3.html"
DESTACADO = "QU0244#1"
FUERTE = "QU0118#1"   # el candidato que más pruebas resiste con la lectura oficial


def leer_json(p: Path):
    if not p.exists():
        return None
    b = p.read_bytes()
    try:
        return json.loads(b.decode("utf-8"))
    except UnicodeDecodeError:          # algunos JSON se escribieron con la codificación de Windows
        return json.loads(b.decode("cp1252"))


def ficha_json(f, d, extra=None):
    vals = [None if not np.isfinite(v) else float(v) for v in f.values]
    out = dict(id=f.ficha_id, v=vals, c=[c or "" for c in f.colors], g=list(map(int, f.group_sizes)))
    if d is not None:
        out["pos"] = {k: (list(v) if isinstance(v, tuple) else v) for k, v in d.pos.items()}
        out["sumas"] = [float(x) for x in d.sumas]
        out["forma"] = round(d.forma, 4)
    if extra:
        out.update(extra)
    return out


def main():
    SALIDA.parent.mkdir(exist_ok=True)
    usar_sin_nudos_cero()   # lectura oficial (Ronda 13)
    v3 = leer_json(RAIZ / "resultados_v3" / "resumen.json")
    filas = list(csv.DictReader(open(RAIZ / "resultados_v3" / "fichas.csv", encoding="utf-8")))
    x15 = {r["ficha"]: r for r in csv.DictReader(open(EX / "x15_resultados" / "consenso.csv", encoding="utf-8"))}
    x16 = leer_json(EX / "x16_resultados" / "resumen.json")["candidatos"]
    x16r = {r["ficha"]: int(r["rango_real"]) for r in csv.DictReader(open(EX / "x16_resultados" / "rangos.csv", encoding="utf-8"))}
    x17 = leer_json(EX / "x17_resultados" / "resumen.json")
    x18 = leer_json(EX / "x18_resultados" / "resumen.json")
    x19 = leer_json(EX / "x19_resultados" / "resumen.json")
    x20 = leer_json(EX / "x20_resultados" / "resumen.json")
    x22 = leer_json(EX / "x22_resultados" / "resumen.json")
    x14 = leer_json(EX / "x14_resultados_w1" / "resumen.json")
    x14b = leer_json(EX / "x14_resultados" / "resumen.json")
    x13 = leer_json(EX / "x13_resultados" / "resumen.json")
    a3 = leer_json(EX / "a345_resultados" / "a3.json")
    x21 = leer_json(EX / "x21_resultados" / "resumen.json")
    e5g = leer_json(EX / "e5_resultados" / "resumen_grupos.json")
    e6b = leer_json(EX / "e6b_resultados" / "resumen.json")
    x19f = {r["ficha"]: float(r["p_esp"]) for r in csv.DictReader(open(EX / "x19_resultados" / "fichas.csv", encoding="utf-8"))}
    x23v = leer_json(EX / "x30_resultados" / "validacion.json")            # lectura oficial: sin nudos = 0
    x29, x31 = leer_json(EX / "x29_resultados" / "resumen.json"), leer_json(EX / "x31_resultados" / "resumen.json")
    x23c = dict(con_candidato=x29["con_candidato"], p_le_005=x31["p_le_005_10000"], esperado=x29["esperado"])
    p23 = {r["ficha"]: r for r in csv.DictReader(open(EX / "x29_resultados" / "corpus.csv", encoding="utf-8"))}
    for r_ in x31["fichas"]:
        p23[r_["ficha"]]["p"] = r_["p_10000"]
    x24 = {x["ficha"]: x for x in leer_json(EX / "x30_resultados" / "oficial.json")}
    # Lista oficial (regla de adopción de X37): X31 sin candidatos con > 50 % de cuerdas rotas (QU0049, QU0491)
    resp = leer_json(EX / "x37_resultados" / "evidencia_respaldo.json")["QU0198"]
    x24["QU0198#1"] = dict(ficha="QU0198#1", lente="v3-forma", rango_modelo_real=resp["especifico"],
                           auditoria=dict(rotas=resp["rotas"], cuerdas=resp["de"], nota=""),
                           p_integrado=float(p23["QU0198#1"]["p"]))
    x24.setdefault("QU0241#1", dict(ficha="QU0241#1", lente="v3-forma", p_integrado=float(p23["QU0241#1"]["p"])))
    TOP = ["QU0118#1", "QU0155#1", "QU0485#1", "QU0432#1", "QU0198#1"]
    SEXTO = "QU0241#1"   # siguiente por p sin cuerdas rotas de más (QU0332 queda fuera: 23 de 37)

    # Modelo
    r, m = modelo_rojas(), modelo_murra()
    _, dr = puntaje(r.values, r.group_sizes, W=[1.0], detalle=True)
    _, dm = puntaje(m.values, m.group_sizes, W=[1.0], detalle=True)
    modelo = [ficha_json(r, dr, dict(nombre="QU1001 · lectura de Rojas")),
              ficha_json(m, dm, dict(nombre="QU1001 · lectura de Murra (texto de 1549)"))]

    # Explorador: todas las fichas con candidato v3
    explorador = []
    meta = {x["ficha"]: x for x in filas}
    for fid, x23f in p23.items():
        if float(x23f["p"]) >= 1:
            continue
        x = meta.get(fid, {"ficha": fid, "procedencia": x23f.get("procedencia", "")})
        q, ri = fid.split("#")
        f = cargar_ficha(q, int(ri))
        _, d = puntaje(f.values, f.group_sizes, W=[1.0], detalle=True)
        if d is None:
            continue
        explorador.append(ficha_json(f, d, dict(
            proc=x.get("procedencia", ""), museo=x.get("museo", ""),
            rango=x24.get(fid, {}).get("rango_modelo_real"), consenso=None,
            p23=round(float(x23f["p"]), 4), lente=x23f.get("variante"))))
    explorador.sort(key=lambda e: (e["p23"] if e["p23"] is not None else 1, -e["forma"]))

    def evid(fid):
        x = x24[fid]
        au = x.get("auditoria") or {}
        return dict(rango=x.get("rango_modelo_real"), rotas=f'{au.get("rotas")} de {au.get("cuerdas")}' if au else None,
                    consenso=None,
                    color_p=x.get("color_relativo_p"), p23=x.get("p_integrado"),
                    lente=("seis categorías" if x.get("lente") == "v3-forma" else "embudo"),
                    embudo=(f'mitades {x["sumas_embudo"]}' if x.get("sumas_embudo") else None),
                    nota=(au.get("nota") or "")[:400])

    e4b = {r["ficha"]: r for r in csv.DictReader(open(EX / "e4b_resultados" / "lista.csv", encoding="utf-8"))}

    def con_embudo(item, fid):
        if x24[fid].get("lente") != "v3-forma" and x24[fid].get("mitades"):
            ha, hb = x24[fid]["mitades"].split(" | ")
            item = dict(item)
            item["emb"] = dict(HA=list(map(int, ha.split("-"))), HB=list(map(int, hb.split("-"))), S1=None, S2=None)
        return item

    top = [con_embudo(next(e for e in explorador if e["id"] == fid) | {"evid": evid(fid)}, fid) for fid in TOP]
    sexto = next(e for e in explorador if e["id"] == SEXTO) | {"evid": evid(SEXTO)}
    dest = None   # QU0244 era la mención de la lectura anterior (ver RESPUESTA.md)

    potencia = dict(x23=x23v,
        v3=x14["recuperacion"], fp_v3=x14["falsos_positivos"]["v3"], v3_redondez=x14b["recuperacion"],
        embudo={k: v["embudo"]["recuperacion"] for k, v in x13["recuperacion"].items()},
        e6={k: v["e6"]["recuperacion"] for k, v in x13["recuperacion"].items()},
        fp_embudo=x13["falsos_positivos"]["embudo"]["recuperacion"], fp_e6=x13["falsos_positivos"]["e6"]["recuperacion"],
        a3=a3, x19=x19["recuperacion"] if x19 else None)

    datos = dict(modelo=modelo, objetivo=OBJETIVO.tolist(), top=top, sexto=sexto, destacado=dest,
                 explorador=explorador, potencia=potencia,
                 corpus=dict(x23=dict(n=x23c["con_candidato"], k=x23c["p_le_005"], esp=x23c["esperado"]),
                             v3=dict(n=v3["con_candidato"], k=v3["v3_forma"]["p_le_005"], esp=v3["v3_forma"]["esperado_005"]),
                             embudo_p=e5g["p_global"], e6b=e6b["exceso"]["rojas"], x20=x20, x21=x21),
                 x22=dict(control=x22["control_QU1001"]["p"]) if x22 else None)
    html = PLANTILLA.replace("__DATOS__", json.dumps(datos, ensure_ascii=False))
    SALIDA.write_text(html, encoding="utf-8")
    print(SALIDA, f"{len(explorador)} fichas en el explorador")


PLANTILLA = r"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Quipus tipo Huánuco · v3</title>
<style>
:root{--bg:#fbfaf6;--fg:#1f1c17;--muted:#6b665c;--line:#e2ddd2;--card:#fff;--cordon:#6b5640;
--A:#2a6f97;--B:#61a5c2;--C:#bc4749;--D:#e5989b;--E:#6a994e;--F:#a7c957;--acc:#b0802a}
@media (prefers-color-scheme:dark){:root{--bg:#15130f;--fg:#ece7dc;--muted:#a39b8c;--line:#38332a;--card:#1d1a15;--cordon:#b49c7c}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,-apple-system,Segoe UI,sans-serif}
main{max-width:1180px;margin:0 auto;padding:24px 16px 80px}
h1{font-size:2rem;margin:.2rem 0}h2{margin-top:2.6rem;padding-bottom:.3rem;border-bottom:1px solid var(--line)}
.sub{color:var(--muted)}.nota{color:var(--muted);font-size:.9rem}
.hero{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:18px 0}
.kpi{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.kpi b{display:block;font-size:1.6rem}.kpi span{color:var(--muted);font-size:.88rem}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:14px 0}
.card h3{margin:.2rem 0 .4rem}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:.4rem 0}.chip{border:1px solid var(--line);border-radius:999px;padding:2px 10px;font-size:.85rem}
.chip.ok{border-color:#5a8a4a;color:#3f7a32}.chip.no{border-color:#b5463c;color:#a23c33}
@media (prefers-color-scheme:dark){.chip.ok{color:#8fc47f}.chip.no{color:#e58a80}}
table{border-collapse:collapse;font-size:.92rem;margin:.6rem 0;width:100%}td,th{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
th{color:var(--muted);font-weight:600}
.scroll{overflow-x:auto}svg text{fill:var(--fg)}
.leyenda span{display:inline-block;width:12px;height:12px;border-radius:3px;margin:0 4px 0 12px;vertical-align:middle}
select,input{font:inherit;padding:6px 8px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--fg)}
.flex{display:flex;gap:16px;flex-wrap:wrap;align-items:center}
.paso{display:grid;grid-template-columns:36px 1fr;gap:10px;margin:10px 0}.paso i{font-style:normal;background:var(--acc);color:#fff;border-radius:50%;width:30px;height:30px;display:grid;place-items:center;font-weight:700}
.big{font-size:1.15rem}
</style></head><body><main>
<p class="sub">Hackatón Global del Quipu 2026 · Pregunta 2 (y 1 y 3)</p>
<h1>¿Qué quipus del corpus se parecen al de Huánuco?</h1>
<p class="big">Buscamos en 398 quipus el género del modelo de 1549 con un <b>detector integrado</b> que mira con dos lentes:
el reparto de las seis categorías tributarias y la forma de dos mitades que suman parecido. Una cuerda sin nudos vale 0. Proponemos cinco candidatos;
<b>QU0118</b> (Ethnologisches Museum, Berlín) es el que más pruebas resiste. Y mostramos que, si hubiera muchos más, los habríamos visto.</p>
<div class="hero" id="hero"></div>

<h2>1. El modelo: dos mitades, seis categorías</h2>
<p>Un khipukamayuq chupaychu leyó este quipu ante los visitadores en 1549. Rojas lo reconstruye en dos mitades: la
<b>estatal</b> (800 + 700, total 500) y la <b>local</b> (800 + 580, total 500). Medimos el <b>reparto</b> entre las seis
categorías, no los números: una comunidad de otro tamaño tendría otros números con el mismo reparto.</p>
<div class="leyenda nota"><span style="background:var(--A)"></span>A estatal<span style="background:var(--B)"></span>B estatal<span style="background:var(--C)"></span>C local<span style="background:var(--D)"></span>D local<span style="background:var(--E)"></span>E total<span style="background:var(--F)"></span>F total</div>
<div id="modelo"></div>

<h2>2. Cómo buscamos</h2>
<div class="paso"><i>1</i><div><b>Candidatos.</b> En cada quipu, dos grupos consecutivos (cada uno partido en dos bloques) y dos cuerdas contiguas a continuación. Una cuerda sin nudos vale 0; solo quedan fuera 96 cuerdas con nudos ilegibles.</div></div>
<div class="paso"><i>2</i><div><b>Sin copias.</b> Si las dos mitades son la misma cuenta repetida (como los quipus pareados de Inkawasi), no cuentan: en Huánuco las mitades registran cosas distintas.</div></div>
<div class="paso"><i>3</i><div><b>Dos lentes.</b> (a) El reparto de las seis sumas frente al de Huánuco (1 = idéntico, sin escala). (b) El embudo: dos mitades con sumas parecidas, totales parecidos y orden decreciente.</div></div>
<div class="paso"><i>4</i><div><b>¿Azar?</b> Desordenamos los grupos del propio quipu 1000 veces (10 000 para fijar el orden), repetimos la búsqueda con las dos lentes y corregimos por haber mirado dos veces. p = fracción de desórdenes que se parecen igual o más.</div></div>
<div class="paso"><i>5</i><div><b>Top 5.</b> Los cinco de menor p. Regla escrita antes de mirar el corpus (pre-registro en git).</div></div>

<h2>3. ¿El método funciona? Plantamos quipus tipo Huánuco</h2>
<p>Insertamos bloques con la estructura del modelo, a escala y ruido al azar, en 60 quipus reales, y contamos cuántos detecta cada método.
Los falsos positivos se miden en los mismos 60 quipus sin bloque plantado.</p>
<div class="scroll" id="potencia"></div>
<div id="a3"></div>

<h2>4. Los cinco candidatos</h2>
<p class="nota">Barras: proporción de cada categoría (gris = Huánuco). Dibujo: las cuerdas del quipu (largo ∝ valor, color de catálogo), con los bloques encontrados resaltados. Pasa el cursor sobre una cuerda para ver su valor.</p>
<div id="top"></div>

<h2>5. El 5.º contra el 6.º</h2>
<div class="scroll" id="cinco_seis"></div>

<h2>6. Explorador: cualquier quipu con candidato</h2>
<div class="flex"><label>Quipu: <select id="sel"></select></label><span class="nota" id="selinfo"></span></div>
<div id="exp"></div>

<h2>7. Pregunta 3: ¿es una regularidad o coincidencia?</h2>
<div id="p3"></div>

<h2>8. Lo que dice la etnohistoria</h2>
<div class="card"><h3>Cada quipu registraba un evento</h3><p>Los quipus se hacían para ocasiones concretas. El "género" de Huánuco no es una plantilla de números, sino un <b>tipo de evento</b>: el reparto del tributo de una unidad decimal entre el Inka y lo local. Que aparezca poco en un corpus dominado por cuentas de almacén y contextos funerarios es coherente con eso.</p></div>
<div class="card"><h3>"Tu blanco es mi marrón"</h3><p>El khipukamayuq usaba convenciones de color locales: al encontrarse, dos especialistas traducían sus colores. Por eso no puntuamos el color absoluto. Probamos el color <b>relativo</b> (qué bloques comparten color): la lógica de color de Huánuco es distintiva <span id="x22"></span>, pero ningún candidato la reproduce. Su parecido es numérico.</p></div>

<h2>9. Transparencia</h2>
<ul>
<li>Cada regla se escribió y se guardó en git antes de mirar el corpus; los cambios posteriores están declarados (<code>firma_v3.md</code>).</li>
<li>Reproducir: <code>python exploratorio/x29_sin_nudos_cero.py</code>, <code>python exploratorio/x31_precision_ceros.py</code>, <code>python exploratorio/x30_oficial_ceros.py validar</code> y <code>python scripts/verificar.py --rapido</code>.</li>
<li>Uso de IA declarado por módulo en el README. Datos: Open Quipu (Medium y Large, commit 00f56d7), no redistribuidos.</li>
</ul>
</main>
<script>
const D = __DATOS__;
const COL = {W:"#f1ede2",AB:"#c39060",MB:"#8b5a33",KB:"#4b2d1a",BL:"#4a78b5",GG:"#6f7d5c",NB:"#a07850",LB:"#d4b48a",RL:"#b5463c",
 PR:"#7a4a8a",B:"#f1ede2",MC:"#c39060",YB:"#c9a64a",DB:"#5a3d28",BG:"#9a8f6a",GR:"#888",R:"#b5463c",G:"#5f8a4f",LG:"#a8b89a",
 YG:"#b8b06a",BB:"#2f4f7f",HB:"#6a4a30",FR:"#a05040",SR:"#c56a4a",BS:"#7a5c3c",MG:"#7d8c6a",RB:"#8a3a2a",DG:"#4a5a3a",PB:"#6a7aa0",KG:"#3a4a2a"};
const BL = ["A","B","C","D","E","F"], BCOL = BL.map(k=>`var(--${k})`);
const fmt = (x,d=3)=> x==null?"—":(+x).toFixed(d);
const pct = x => x==null?"—":Math.round(100*x)+" %";
function col(c){ if(!c) return ["#bbb",null]; const p=c.split("|")[0].replace(/-/g,":").split(":"); return [COL[p[0]]||"#999", p[1]?(COL[p[1]]||"#999"):null]; }

function quipuSVG(f, ventana){
  const n=f.v.length; let [lo,hi]=ventana||[1,n];
  const grupo=[]; f.g.forEach((s,i)=>{for(let k=0;k<s;k++) grupo.push(i)});
  const xs={}; let x=26; for(let i=lo;i<=hi;i++){ if(i>lo && grupo[i-1]!==grupo[i-2]) x+=12; xs[i]=x; x+=18; }
  const W=x+16, H=230; const vv=f.v.slice(lo-1,hi).filter(v=>v!=null); const vmax=Math.max(1,...vv);
  let s=`<svg viewBox="0 0 ${W} ${H}" width="${Math.min(W,1140)}" role="img" aria-label="${f.id}">`;
  s+=`<line x1="8" y1="34" x2="${W-8}" y2="34" stroke="var(--cordon)" stroke-width="5" stroke-linecap="round"/>`;
  bloquesDe(f).forEach(([k,[a,b],c])=>{ if(xs[a]!=null&&xs[b]!=null){
      s+=`<rect x="${xs[a]-8}" y="40" width="${xs[b]-xs[a]+16}" height="168" rx="5" fill="${c}" opacity=".18"/>`;
      s+=`<text x="${(xs[a]+xs[b])/2}" y="222" text-anchor="middle" font-size="11" font-weight="700" fill="${c}">${k}</text>`;}});
  for(let i=lo;i<=hi;i++){ const v=f.v[i-1]; const L= v==null?16: 30+120*Math.log1p(v)/Math.log1p(vmax); const [a,b]=col(f.c[i-1]); const xi=xs[i];
    s+=`<line x1="${xi}" y1="34" x2="${xi}" y2="${34+L}" stroke="#0005" stroke-width="7" stroke-linecap="round"/>`;
    s+=`<line x1="${xi}" y1="34" x2="${xi}" y2="${34+L}" stroke="${a}" stroke-width="5" stroke-linecap="round"><title>cuerda ${i} · ${v==null?"sin valor":v} · ${f.c[i-1]||"?"}</title></line>`;
    if(b) s+=`<line x1="${xi}" y1="38" x2="${xi}" y2="${34+L}" stroke="${b}" stroke-width="5" stroke-dasharray="3 3"/>`;
    s+=`<text x="${xi}" y="${34+L+12}" font-size="9" text-anchor="middle">${v==null?"·":v}</text>`;
    if((i-lo)%5===0) s+=`<text x="${xi}" y="24" font-size="9" text-anchor="middle" opacity=".6">${i}</text>`; }
  return s+"</svg>";
}
function bloquesDe(f){
  if(f.emb){ const E=f.emb; const out=[["mitad 1",E.HA,BCOL[0]],["mitad 2",E.HB,BCOL[2]]];
    if(E.S1) out.push(["E",[E.S1,E.S1],BCOL[4]],["F",[E.S2,E.S2],BCOL[5]]); return out; }
  if(!f.pos) return [];
  const P=f.pos; const rang={A:P.A,B:P.B,C:P.C,D:P.D,E:[P.S1,P.S1],F:[P.S2,P.S2]};
  return BL.map((k,j)=>[k,rang[k],BCOL[j]]);
}
function ventana(f){ const b=bloquesDe(f).map(x=>x[1]).flat(); return [Math.max(1,Math.min(...b)-3), Math.min(f.v.length, Math.max(...b)+3)]; }
function barras(f){
  const t=D.objetivo, T=t.reduce((a,b)=>a+b,0), x=f.sumas, X=x.reduce((a,b)=>a+b,0);
  const W=560,H=170,bw=34; let s=`<svg viewBox="0 0 ${W} ${H}" width="${W}" role="img" aria-label="perfil">`;
  const mx=Math.max(...t.map(v=>v/T),...x.map(v=>v/X));
  BL.forEach((k,j)=>{ const x0=20+j*90; const h1=120*(t[j]/T)/mx, h2=120*(x[j]/X)/mx;
    s+=`<rect x="${x0}" y="${140-h1}" width="${bw}" height="${h1}" fill="#9a9a9a"/><text x="${x0+bw/2}" y="${136-h1}" font-size="10" text-anchor="middle">${t[j]}</text>`;
    s+=`<rect x="${x0+bw+2}" y="${140-h2}" width="${bw}" height="${h2}" fill="${BCOL[j]}"/><text x="${x0+bw*1.5+2}" y="${136-h2}" font-size="10" text-anchor="middle">${Math.round(x[j])}</text>`;
    s+=`<text x="${x0+bw}" y="158" font-size="11" text-anchor="middle">${k}</text>`; });
  return s+"</svg>";
}
function chip(txt, ok){ return `<span class="chip ${ok===true?"ok":ok===false?"no":""}">${txt}</span>`; }
function tarjeta(f, titulo){
  const e=f.evid||{};
  let h=`<div class="card"><h3>${titulo||""} ${f.id.split("#")[0]} <span class="sub" style="font-weight:400">· ${f.proc||"sin procedencia"} · ${f.museo||""}</span></h3>`;
  h+=`<div class="chips">`;
  if(e.p23!=null||f.p23!=null) h+=chip("p integrado = "+fmt(e.p23!=null?e.p23:f.p23), (e.p23!=null?e.p23:f.p23)<=0.05);
  if(e.lente) h+=chip("lente: "+e.lente, null);
  h+=`${chip("forma "+fmt(f.forma), f.forma>=0.9)}`;
  if(e.embudo) h+=chip(e.embudo.replace(/\.0/g,""), null);
  if(e.rango!=null) h+=chip(`modelo real ${e.rango}.º de 180`, e.rango<=9);
  if(e.rotas) h+=chip(`cuerdas rotas ${e.rotas}`, e.rotas.startsWith("0 "));
  if(e.apariciones!=null) h+=chip(`en ${e.apariciones} de 8 configuraciones`, e.apariciones>=6);
  if(e.consenso!=null) h+= typeof e.consenso==="number" ? chip(`consenso ${e.consenso} de 5 métodos`, e.consenso>=3) : chip("consenso < 3 de 5 métodos", false);
  if(e.color_p!=null) h+=chip(`color relativo p = ${fmt(e.color_p)}`, e.color_p<=0.05);
  h+= f.emb ? `</div><p class="nota">Elegido por la lente del embudo: dos mitades con sumas casi iguales y totales casi iguales (en Huánuco, 2000 frente a 1880 con totales de 500 y 500). El dibujo resalta ese tramo.</p><div class="scroll">${quipuSVG(f, ventana(f))}</div>`
            : `</div><div class="flex">${barras(f)}</div><div class="scroll">${quipuSVG(f, ventana(f))}</div>`;
  if(e.nota) h+=`<p class="nota">Catálogo: ${e.nota.replace(/</g,"&lt;")}</p>`;
  return h+"</div>";
}

// Hero
const P=D.potencia;
document.getElementById("hero").innerHTML=[
  ["398","quipus evaluados con la firma v3"],
  ["78-100 %","de quipus tipo Huánuco plantados que detecta el detector integrado (tres escenarios)"],
  [(100*P.x23.falsos_positivos.x23).toFixed(1)+" %","de falsas alarmas"],
  ["QU0118","el candidato que más pruebas resiste"]].map(([a,b])=>`<div class="kpi"><b>${a}</b><span>${b}</span></div>`).join("");

// Modelo
document.getElementById("modelo").innerHTML=D.modelo.map(f=>`<div class="card"><h3>${f.nombre}</h3><div class="scroll">${quipuSVG(f)}</div></div>`).join("");

// Potencia
const sig=["0.00","0.10","0.20","0.30"];
function fila(nombre, obj, lect, key){ return `<tr><td>${nombre}</td>`+sig.map(s=>{const v=obj[`${lect}@${s}`]; const r= v==null?null:(typeof v==="object"?v[key]:v); return `<td>${pct(r)}</td>`}).join("")+"</tr>"; }
let tp=`<table><thead><tr><th>Método</th><th>ruido 0 %</th><th>10 %</th><th>20 %</th><th>30 %</th></tr></thead><tbody>`;
const I=k=>Object.fromEntries(sig.map(s=>[`${k}@${s}`, P.x23 && P.x23.recuperacion[`exacto_${k}@${s}`] ? P.x23.recuperacion[`exacto_${k}@${s}`].x23 : null]));
tp+=`<tr><th colspan="5">Lectura de Rojas</th></tr>`+fila("<b>Detector integrado, sin nudos = 0 (nuestra respuesta)</b>",I("rojas"),"rojas")+fila("Seis categorías (v3-forma, lectura anterior)",P.v3,"rojas","v3")+fila("Embudo (forma de sumas)",P.embudo,"rojas")+fila("Alineamiento de secuencias (E6)",P.e6,"rojas");
tp+=`<tr><th colspan="5">Lectura de Murra</th></tr>`+fila("<b>Detector integrado</b>",I("murra"),"murra")+fila("Seis categorías",P.v3,"murra","v3")+fila("Embudo",P.embudo,"murra")+fila("Alineamiento (E6)",P.e6,"murra");
tp+=`<tr><th colspan="5">Falsas alarmas (sin bloque plantado)</th></tr><tr><td>integrado (oficial) / seis categorías / embudo / E6 (lectura anterior)</td><td colspan="4">${P.x23?(100*P.x23.falsos_positivos.x23).toFixed(1):"—"} % / ${(100*P.fp_v3).toFixed(1)} % / ${(100*P.fp_embudo).toFixed(1)} % / ${pct(P.fp_e6)}</td></tr></tbody></table>`;
document.getElementById("potencia").innerHTML=tp;
if(P.a3){ const r=P.a3.recuperacion; document.getElementById("a3").innerHTML=`<div class="card"><h3>Prueba justa: bloques con proporciones alteradas (A3, del compañero)</h3><p>Si plantamos bloques del mismo <b>género</b> pero con el reparto alterado (cada categoría ×0.6 a ×1.4), ¿qué método los encuentra?</p><table><thead><tr><th>Método</th><th>ruido 0 %</th><th>10 %</th><th>20 %</th></tr></thead><tbody>${P.x23?`<tr><td><b>Detector integrado</b></td>${["0.00","0.10","0.20"].map(s=>`<td>${pct(P.x23.recuperacion["alterado@"+s].x23)}</td>`).join("")}</tr>`:""}<tr><td>Seis categorías</td>${["0.00","0.10","0.20"].map(s=>`<td>${pct(r[s].v3)}</td>`).join("")}</tr><tr><td>Embudo</td>${["0.00","0.10","0.20"].map(s=>`<td>${pct(r[s].embudo)}</td>`).join("")}</tr></tbody></table><p class="nota">Falsas alarmas: v3 ${pct(P.a3.falsos_positivos.v3)}, embudo ${pct(P.a3.falsos_positivos.embudo)}. Lectura pre-registrada: ${P.a3.lectura_preregistrada}.</p></div>`; }

// Top 5
document.getElementById("top").innerHTML=D.top.map((f,i)=>tarjeta(f, `${i+1}.`)).join("")+(D.destacado?`<details><summary>Mención aparte: QU0244 (Leymebamba), el más "contable"</summary>${tarjeta(D.destacado,"")}<p class="nota">No calza con el reparto de Huánuco, pero tiene totales 500 / 500 y cuerdas resumen que suman grupos anteriores (G6 = 2018 = cuerda 57), como notó el equipo una propuesta pública.</p></details>`:"");

// 5 vs 6
const c5=D.top[4], c6=D.sexto; const r56=(n,a,b)=>`<tr><td>${n}</td><td>${a}</td><td>${b}</td></tr>`;
document.getElementById("cinco_seis").innerHTML=`<table><thead><tr><th></th><th>5.º ${c5.id.split("#")[0]}</th><th>6.º ${c6.id.split("#")[0]}</th></tr></thead><tbody>`+
  r56("p integrado",fmt(c5.evid.p23),fmt(c6.evid.p23))+r56("Forma",fmt(c5.forma),fmt(c6.forma))+r56("Modelo real entre 180 reordenamientos",c5.evid.rango+".º",c6.evid.rango+".º")+
  r56("Cuerdas rotas en sus bloques",c5.evid.rotas,c6.evid.rotas)+
  `</tbody></table><p class="nota">El 6.º queda fuera por p, pero su parecido es el más específico de todos: el 5.º puesto es frágil y lo decimos así.</p>`;

// Explorador
const sel=document.getElementById("sel");
sel.innerHTML=D.explorador.map((f,i)=>`<option value="${i}">${f.id.split("#")[0]} · p integrado ${fmt(f.p23)} · forma ${fmt(f.forma)}${f.proc?" · "+f.proc:""}</option>`).join("");
function ver(i){ const f=D.explorador[i]; document.getElementById("selinfo").textContent=`${D.explorador.length} quipus con candidato de seis categorías (sin nudos = 0), ordenados por p integrado`;
  document.getElementById("exp").innerHTML=tarjeta(Object.assign({},f,{evid:{rango:f.rango,consenso:f.consenso,p23:f.p23,lente:f.lente==="v3-forma"?"seis categorías":(f.lente?"embudo":null)}}),""); }
sel.onchange=e=>ver(+e.target.value); ver(0);

// Pregunta 3
const C=D.corpus; let p3=`<div class="card"><table><thead><tr><th>Método</th><th>Quipus con p ≤ 0.05</th><th>Esperados por azar</th><th>Lectura</th></tr></thead><tbody>`+
 `<tr><td><b>Detector integrado</b></td><td>${C.x23.k} de ${C.x23.n}</td><td>${C.x23.esp}</td><td>sin exceso</td></tr>`+
 `<tr><td>v3-forma (lectura anterior)</td><td>${C.v3.k} de ${C.v3.n}</td><td>${C.v3.esp}</td><td>sin exceso</td></tr>`+
 `<tr><td>Embudo, nulo de grupos (E5)</td><td colspan="2">p global = ${fmt(C.embudo_p,2)}</td><td>sin exceso</td></tr>`+
 `<tr><td>Alineamiento, nulo de grupos (E6b)</td><td>${C.e6b.p_le_005}</td><td>${C.e6b.esperado}</td><td>sin exceso</td></tr>`;
if(C.x21 && C.x21.corpus) p3+=`<tr><td>Búsqueda sin grupos (X21, experimental)</td><td>${C.x21.corpus.p_le_005} de ${C.x21.corpus.con_candidato}</td><td>${C.x21.corpus.esperado}</td><td>ver rama</td></tr>`;
p3+=`</tbody></table><p class="big">Ningún método encuentra más quipus tipo Huánuco que los que da el azar. Como el método detecta casi todos los que plantamos, <b>el negativo es informativo</b>: si el género fuera común en este corpus y estuviera registrado con una agrupación como la del modelo, lo habríamos visto.</p></div>`;
document.getElementById("p3").innerHTML=p3;
if(D.x22) document.getElementById("x22").textContent=`(control con QU1001: p = ${fmt(D.x22.control,4)})`;
</script></body></html>"""


if __name__ == "__main__":
    main()
