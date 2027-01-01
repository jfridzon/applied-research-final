"""Comparar ChatGPT con Claude, la app (tarea M6). Hecho sin ver lo de H9.

Uso:  python analisis/otra-app-verificacion.py <chatgpt_reviews.csv> <csv de generative-ai-reviews-50k>
Necesita: pandas. Los links de las 2 bases estan en TAREAS.md (H9) y data/README.md.

Lee clasificacion/final.csv (ChatGPT) y clasificacion/app-claude.csv (las 24 de Claude que mencionan anuncios).
Crea analisis/otra-app-numeros.md.
"""
import re, sys
from collections import Counter
from math import comb, sqrt
from pathlib import Path
import pandas as pd

# las mismas palabras de piloto.py
ADS = r"\bads\b|\badverts?\b|\badvertisements?\b|\badvertising\b|\bsponsored\b|\bad\b|\bno adds?\b"
INICIO, CORTE, FIN = map(pd.Timestamp, ("2025-05-13", "2026-02-09", "2026-04-01"))

def preparar(x):
    """Mismas fechas, 10 palabras o mas, y fuera las frases repetidas 20 veces en un mes"""
    x = x.dropna(subset=["texto"]).copy(); x["fecha"] = pd.to_datetime(x.fecha)
    x = x[(x.fecha >= INICIO) & (x.fecha < FIN) & (x.texto.str.split().str.len() >= 10)].reset_index(drop=True)
    f = x.texto.str.lower().map(lambda t: {p.strip() for p in re.split(r"(?<=[.!?])\s+", t) if len(p.split()) >= 5})
    veces = pd.Series(0, index=x.index)
    for ix in x.groupby(x.fecha.dt.strftime("%Y-%m")).groups.values():
        k = Counter(p for s in f[ix] for p in s)
        veces[ix] = f[ix].map(lambda s: max((k[p] for p in s), default=0))
    x["menciona"] = x.texto.str.lower().str.contains(ADS)
    x["baja"], x["despues"] = x.estrellas <= 2, x.fecha >= CORTE
    return x[veces < 20], int((veces >= 20).sum())

gpt = pd.read_csv(sys.argv[1], usecols=["reviewId", "content", "score", "at"]).drop_duplicates("reviewId")
gpt, rep_g = preparar(gpt.rename(columns={"content": "texto", "score": "estrellas", "at": "fecha"}))
base = pd.read_csv(sys.argv[2]).rename(columns={"Review_Text": "texto", "Star_Rating": "estrellas", "Review_Date": "fecha"})
cla, rep_c = preparar(base[base.App == "Claude"]); per, _ = preparar(base[base.App == "Perplexity"])

# quejas de anuncios: ChatGPT con final.csv, Claude con lo que dijo cada AI
C = Path("analisis/clasificacion")
d = pd.read_csv(C / "final.csv").merge(pd.read_csv("data/clave.csv"), on="id").merge(pd.read_csv("data/para-clasificar.csv"), on="id")
d["fecha"] = pd.to_datetime(d.fecha)
d = d[(d.id <= 551) | (d.id >= 952)]
d = d[(d.fecha >= INICIO) & (d.fecha < FIN) & (d.score <= 2) & (d.texto.str.split().str.len() >= 10) & (d.ads == "complains")]
q_gpt = d.assign(despues=d.fecha >= CORTE)
leidas = pd.read_csv(C / "app-claude.csv")
cla["limpio"] = cla.texto.map(lambda t: " ".join(t.split()))
m = cla[cla.menciona].merge(leidas, left_on="limpio", right_on="texto", how="left", suffixes=("", "_l"))
if len(m) != len(leidas) or m.claude.isna().any(): sys.exit("MAL: no coinciden las resenas de Claude leidas")

def wilson(a, n, z=1.96):
    p = a / n; c = p + z * z / (2 * n); r = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)); k = 1 + z * z / n
    return (c - r) / k, (c + r) / k
def cambio(a, n, b, m):
    """Despues menos antes, con intervalo de Newcombe, que aguanta los ceros"""
    p, q = a / n, b / m; (l1, u1), (l2, u2) = wilson(a, n), wilson(b, m)
    return q - p, q - p - sqrt((q - l2) ** 2 + (u1 - p) ** 2), q - p + sqrt((u2 - q) ** 2 + (p - l1) ** 2)
def resta(x, y):
    """Cambio de ChatGPT menos cambio de Claude"""
    e = x[0] - y[0]
    return e, e - sqrt((x[0] - x[1]) ** 2 + (y[2] - y[0]) ** 2), e + sqrt((x[2] - x[0]) ** 2 + (y[0] - y[1]) ** 2)
def fisher(a, n, b, m):
    t, N = a + b, n + m
    p = lambda k: comb(n, k) * comb(m, t - k) / comb(N, t)
    return sum(p(k) for k in range(max(0, t - m), min(t, n) + 1) if p(k) <= p(a) * (1 + 1e-9))
pct = lambda a, n: f"{a} de {n:,} ({100 * a / n:.2f}%)"
pts = lambda c: f"{100 * c[0]:+.2f} ({100 * c[1]:+.2f} a {100 * c[2]:+.2f})"
pv = lambda p: "p < .001" if p < .001 else f"p = {p:.3f}".replace("0.", ".")
POL = (pd.Timestamp("2026-02-28"), pd.Timestamp("2026-03-19"))

def bloque(titulo, filtro):
    n = lambda x: [int((filtro(x) & x.baja & (x.despues == k)).sum()) for k in (False, True)]
    c = lambda x: [int((filtro(x) & (x.despues == k)).sum()) for k in (False, True)]
    N_g, N_c = n(gpt), n(cla)
    casos = {"ChatGPT, mencionan anuncios": (c(gpt[gpt.menciona & gpt.baja]), N_g), "Claude, mencionan anuncios": (c(cla[cla.menciona & cla.baja]), N_c),
             "**ChatGPT, se quejan de anuncios**": (c(q_gpt), N_g),
             "**Claude, se quejan (según Claude)**": (c(m[m.baja & (m.claude == "complains")]), N_c),
             "**Claude, se quejan (según Gemini)**": (c(m[m.baja & (m.gemini == "complains")]), N_c)}
    r = [f"## {titulo}", "", "| Reseñas de 1 y 2 estrellas | Antes | Después | Cambio en puntos (95%) | Fisher |", "|---|---|---|---|---|"]
    ch = []
    for k, (q, t) in casos.items():
        ch.append(cambio(q[0], t[0], q[1], t[1]))
        r.append(f"| {k} | {pct(q[0], t[0])} | {pct(q[1], t[1])} | {pts(ch[-1])} | {pv(fisher(q[0], t[0], q[1], t[1]))} |")
    v = list(casos.values())
    r += ["", "| Cambio de ChatGPT menos cambio de Claude | Puntos (95%) |", "|---|---|", f"| Mencionan anuncios | {pts(resta(ch[0], ch[1]))} |",
          f"| Se quejan, según Claude | {pts(resta(ch[2], ch[3]))} |", f"| Se quejan, según Gemini | {pts(resta(ch[2], ch[4]))} |", "",
          f"Solo después, quejas en ChatGPT contra Claude: {pv(fisher(v[2][0][1], N_g[1], v[3][0][1], N_c[1]))} según Claude y {pv(fisher(v[2][0][1], N_g[1], v[4][0][1], N_c[1]))} según Gemini (Fisher).", ""]
    return r

R = ["# Números de ChatGPT contra Claude (M6)", "", "Los saca `analisis/otra-app-verificacion.py`. La explicación está en `otra-app-verificacion.md`.", "",
     "| App | Antes | Después | Repetidas que se quitaron |", "|---|---|---|---|"]
for k, x, rep in (("ChatGPT", gpt, rep_g), ("Claude", cla, rep_c)): R.append(f"| {k} | {int((~x.despues).sum()):,} | {int(x.despues.sum()):,} | {rep} |")
R += ["", *bloque("Todo el periodo: 13 de mayo de 2025 a 31 de marzo de 2026", lambda x: pd.Series(True, index=x.index)),
      *bloque("Sin el 28 de febrero al 18 de marzo", lambda x: ~((x.fecha >= POL[0]) & (x.fecha < POL[1])))]
R += ["## Qué dicen las que mencionan anuncios en la app de Claude", "", "Con cualquier número de estrellas.", "", "| Código | Claude, antes | Claude, después | Gemini, antes | Gemini, después |", "|---|---|---|---|---|"]
for v in ("praises_none", "complains", "would_accept", "something_else", "not_mentioned"):
    R.append(f"| {v} | " + " | ".join(str(int(((m[a] == v) & (m.despues == k)).sum())) for a in ("claude", "gemini") for k in (False, True)) + " |")
R += ["", f"Los 2 AIs coinciden en {int((m.claude == m.gemini).sum())} de {len(m)}.", "", "## Las 2 bases de ChatGPT en los mismos días", ""]
otra = base[base.App == "ChatGPT"]; ini = pd.to_datetime(otra.fecha).min()
g = gpt[gpt.fecha >= ini]; comun = len(set(otra.texto.str.strip()) & set(g.texto.str.strip()))
om = otra.texto.str.lower().str.contains(ADS)
R += [f"Del {ini.date()} al 2026-03-31, con 10 palabras o más:", "", "| Base | Reseñas | Mencionan anuncios | Estrellas |", "|---|---|---|---|",
      f"| La nuestra | {len(g):,} | {pct(int(g.menciona.sum()), len(g))} | {g.estrellas.mean():.2f} |", f"| generative-ai-reviews-50k | {len(otra):,} | {pct(int(om.sum()), len(otra))} | {otra.estrellas.mean():.2f} |", "",
      f"{comun:,} textos de la nuestra están también en la otra. Diferencia en menciones: {pv(fisher(int(g.menciona.sum()), len(g), int(om.sum()), len(otra)))} (Fisher).", "",
      "## Perplexity, solo con palabras clave", "", "| | Antes (desde el 4 de octubre de 2025) | Después |", "|---|---|---|",
      "| Bajas que mencionan anuncios | " + " | ".join(pct(int((per.baja & per.menciona & (per.despues == k)).sum()), int((per.baja & (per.despues == k)).sum())) for k in (False, True)) + " |"]
Path("analisis/otra-app-numeros.md").write_text("\n".join(R) + "\n", encoding="utf-8")
print("\n".join(R))
