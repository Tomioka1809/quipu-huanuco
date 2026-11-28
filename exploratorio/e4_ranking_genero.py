"""E4: lista exploratoria "género Huánuco" (definición en exploratorio/README.md)."""
import csv
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "exploratorio" / "e4_resultados"
SALIDA.mkdir(parents=True, exist_ok=True)
v2 = {x["ficha"]: x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv"))}
e1 = {x["ficha"]: x for x in csv.DictReader(open(RAIZ / "exploratorio" / "e1_resultados" / "fichas.csv"))}
e2 = {x["ficha"]: x for x in csv.DictReader(open(RAIZ / "exploratorio" / "e2_resultados" / "candidatos.csv"))}
niv = {"N1": 0, "N2": 1, "N3": 2}
filas = []
for fid, c in e2.items():
    if c["clase"] == "paralelo" or fid not in e1:
        continue
    pg = float(e1[fid]["p_ficha_grupos"])
    filas.append(dict(ficha=fid, procedencia=v2[fid]["procedencia"], museo=v2[fid]["museo"],
                      nivel=v2[fid]["nivel"], variante=v2[fid]["variante_min"],
                      p_ficha_cuerdas=float(v2[fid]["p_ficha"]), p_ficha_grupos=pg,
                      clase=c["clase"], razon_largo=c["razon_largo"], similitud=c["similitud"],
                      resiste_nulo_grupos=pg <= 0.05))
filas.sort(key=lambda r: (r["p_ficha_grupos"], r["p_ficha_cuerdas"], niv[r["nivel"]]))
with open(SALIDA / "ranking.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(filas[0]))
    w.writeheader()
    w.writerows(filas)
sel = [r for r in filas if r["resiste_nulo_grupos"]]
res = dict(no_paralelos=len(filas), resisten_nulo_grupos=len(sel), lista=sel[:10], sexto=filas[5] if len(filas) > 5 else None)
(SALIDA / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
print(json.dumps(res, indent=2, ensure_ascii=False))
