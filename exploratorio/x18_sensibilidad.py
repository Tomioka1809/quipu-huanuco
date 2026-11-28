"""X18: sensibilidad por candidato (pesos × umbral) y 5.º contra 6.º. Pre-registro: README, Ronda 4."""
import csv
import json
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "x18_resultados"
WS, ALFAS = ["w0.6", "w0.7", "w0.8", "w1.0"], [0.05, 0.10]


def main():
    SAL.mkdir(exist_ok=True)
    f = list(csv.DictReader(open(RAIZ / "resultados_v3" / "fichas.csv", encoding="utf-8")))
    cuenta, tops = Counter(), {}
    for w in WS:
        for a in ALFAS:
            c = [x for x in f if float(x[f"p_{w}"]) <= a and float(x[f"S_{w}"]) > 0]
            c.sort(key=lambda x: (-float(x[f"S_{w}"]), float(x[f"p_{w}"])))
            t = [x["ficha"] for x in c[:5]]
            tops[f"{w}@{a:.2f}"] = t
            cuenta.update(t)
    x16 = json.load(open(RAIZ / "exploratorio" / "x16_resultados" / "resumen.json", encoding="utf-8"))["candidatos"]
    x17 = json.load(open(RAIZ / "exploratorio" / "x17_resultados" / "resumen.json", encoding="utf-8"))["candidatos"]
    x15 = {x["ficha"]: x for x in csv.DictReader(open(RAIZ / "exploratorio" / "x15_resultados" / "consenso.csv", encoding="utf-8"))}
    v3 = {x["ficha"]: x for x in f}

    def ficha(k):
        x = v3[k]
        return dict(forma=float(x["S_w1.0"]), p=float(x["p_w1.0"]), apariciones_de_8=cuenta.get(k, 0),
                    consenso_k=int(x15[k]["k"]) if k in x15 else "< 3 (fuera del top 25)",
                    rango_modelo_real=x16[k]["rango"], especifico=x16[k]["especifico"],
                    cuerdas_rotas=f'{x17[k]["rotas_o_cortadas"]} de {x17[k]["cuerdas_bloques"]}')

    res = dict(configuraciones=tops, apariciones=dict(cuenta.most_common()),
               quinto_vs_sexto={"QU0411#1": ficha("QU0411#1"), "QU0155#1": ficha("QU0155#1")},
               candidatos={k: ficha(k) for k in ["QU0100#1", "QU0054#1", "QU0501#1", "QU0271#1", "QU0411#1",
                                                 "QU0155#1", "QU0244#1"]})
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
