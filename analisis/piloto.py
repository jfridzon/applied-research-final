"""Primera revision de las resenas de ChatGPT en Google Play.

Uso:  python analisis/piloto.py data/raw/chatgpt_reviews.csv
Necesita: pandas. El CSV sale del link que esta en data/README.md.

Crea:
  analisis/piloto-resultados.json   todos los numeros que usa el plan
  analisis/por-mes.csv              tabla por mes
  data/para-clasificar.csv          resenas para clasificar a mano (sin fecha ni estrellas)
  data/clave.csv                    fecha, estrellas y grupo de cada una (no abrir antes de clasificar)
"""
import json, re, sys
from collections import Counter
from math import erfc, sqrt
import pandas as pd

RAW = sys.argv[1] if len(sys.argv) > 1 else "data/raw/chatgpt_reviews.csv"
OUT = sys.argv[2] if len(sys.argv) > 2 else "."
INICIO, ANUNCIOS, FIN = "2025-01-01", "2026-02-09", "2026-12-24"
MIN_PALABRAS = 5      # menos que esto casi siempre es solo "good" o "nice app"
FRASE_MIN = 5         # palabras que debe tener una frase para contar como repetida
REPETIDA = 20         # veces que la misma frase tiene que salir en un mes
ADS = r"\bads\b|\badverts?\b|\badvertisements?\b|\badvertising\b|\bsponsored\b"

d = pd.read_csv(RAW, usecols=["reviewId", "content", "score", "at", "appVersion"])
n_raw = len(d)
d = d.drop_duplicates("reviewId").dropna(subset=["content"])
d["at"] = pd.to_datetime(d["at"])
n_unique, rango = len(d), [str(d["at"].min().date()), str(d["at"].max().date())]
d = d[(d["at"] >= INICIO) & (d["at"] < FIN)].copy()
d["mes"] = d["at"].dt.strftime("%Y-%m")
d["palabras"] = d["content"].str.split().str.len()

# 1. Resenas repetidas: misma regla para todos los meses y todas las estrellas
def frases(t):
    partes = re.split(r"(?<=[.!?])\s+", t.lower())
    return {p.strip() for p in partes if len(p.split()) >= FRASE_MIN}

d["repetida"] = False
for mes, g in d[d.palabras >= FRASE_MIN].groupby("mes"):
    f = g["content"].map(frases)
    c = Counter(x for s in f for x in s)
    malas = {x for x, k in c.items() if k >= REPETIDA}
    d.loc[g.index, "repetida"] = f.map(lambda s: bool(s & malas))

d["ads"] = d["content"].str.lower().str.contains(ADS)
d["despues"] = d["at"] >= ANUNCIOS
d["baja"] = d["score"] <= 2

def chi2(a, n1, b, n2):
    """2x2 sin correccion, 1 grado de libertad"""
    c, e, N = n1 - a, n2 - b, n1 + n2
    x = N * (a * e - b * c) ** 2 / ((a + b) * (c + e) * n1 * n2)
    return {"chi2": round(x, 1), "p": erfc(sqrt(x / 2)), "phi": round(sqrt(x / N), 3)}

def comparar(x):
    g = {k: x[x.despues == v] for k, v in (("antes", False), ("despues", True))}
    r = {k: {"resenas": len(v), "estrellas": round(v.score.mean(), 2),
             "bajas": int(v.baja.sum()), "ads": int(v.ads.sum()),
             "bajas_con_ads": int((v.baja & v.ads).sum()),
             "pct_bajas_con_ads": round(100 * (v.baja & v.ads).sum() / v.baja.sum(), 2)}
         for k, v in g.items()}
    a, b = r["antes"], r["despues"]
    r["chi_ads_en_bajas"] = chi2(a["bajas_con_ads"], a["bajas"], b["bajas_con_ads"], b["bajas"])
    r["chi_bajas_en_ads"] = chi2(a["bajas_con_ads"], a["ads"], b["bajas_con_ads"], b["ads"])
    return r

u = d[d.palabras >= MIN_PALABRAS]
limpia = u[~u.repetida]
sin_marzo = limpia[~((limpia["at"] >= "2026-02-28") & (limpia["at"] < "2026-03-19"))]
ago = d[d.mes == "2026-08"]
res = {
    "filas_originales": n_raw, "resenas_unicas": n_unique, "rango": rango,
    "resenas_en_periodo": len(d), "con_5_palabras": len(u), "limpias": len(limpia),
    "repetidas_por_mes": d[d.repetida].mes.value_counts().sort_index().to_dict(),
    "agosto_2026": {"total": len(ago), "repetidas": int(ago.repetida.sum()),
                    "repetidas_1_estrella": int((ago.repetida & (ago.score == 1)).sum()),
                    "repetidas_con_ads": int((ago.repetida & ago.ads).sum()),
                    "estrellas_con": round(ago.score.mean(), 2),
                    "estrellas_sin": round(ago[~ago.repetida].score.mean(), 2),
                    "quedan": int((~ago.repetida).sum())},
    "sin_repetidas": comparar(limpia), "con_repetidas": comparar(u),
    "sin_repetidas_ni_polemica_marzo": comparar(sin_marzo),
}
json.dump(res, open(f"{OUT}/analisis/piloto-resultados.json", "w"), indent=2)

m = d.groupby("mes").agg(resenas=("score", "size"), estrellas_con_repetidas=("score", "mean"), repetidas=("repetida", "sum"))
m["estrellas_sin_repetidas"] = d[~d.repetida].groupby("mes").score.mean()
b = limpia[limpia.baja].groupby("mes")
m["bajas_utiles"] = b.size(); m["bajas_utiles_con_ads"] = b.ads.sum()
m.round(3).to_csv(f"{OUT}/analisis/por-mes.csv")

# 2. Muestra para clasificar a mano: todas las que mencionan anuncios + 200 y 200 bajas al azar
sin_ads = limpia[limpia.baja & ~limpia.ads]
s = pd.concat([limpia[limpia.ads].assign(grupo="menciona anuncios"),
               sin_ads[~sin_ads.despues].sample(200, random_state=2621).assign(grupo="baja al azar"),
               sin_ads[sin_ads.despues].sample(200, random_state=2621).assign(grupo="baja al azar")])
# orden al azar dentro de cada grupo: 1-551 mencionan anuncios, 552-951 bajas al azar
s = s.sample(frac=1, random_state=2621).sort_values("grupo", ascending=False, kind="stable").reset_index(drop=True)
s.insert(0, "id", range(1, len(s) + 1))
s["texto"] = (s["content"].str.replace(r"\S+@\S+", "[correo]", regex=True)
              .str.replace(r"https?://\S+|www\.\S+", "[link]", regex=True)
              .str.replace(r"(?<!\w)@\w+", "[usuario]", regex=True)
              .str.replace(r"\+?\d[\d\s().-]{8,}\d", "[numero]", regex=True)
              .str.replace(r"\s+", " ", regex=True))
s[["id", "texto"]].to_csv(f"{OUT}/data/para-clasificar.csv", index=False)
s.assign(fecha=s["at"].dt.date)[["id", "fecha", "score", "despues", "grupo"]].to_csv(f"{OUT}/data/clave.csv", index=False)
print(json.dumps(res, indent=1)); print(m.round(2).to_string()); print(s.grupo.value_counts())
