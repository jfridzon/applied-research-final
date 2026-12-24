"""Revisa que un archivo de clasificacion este completo y bien escrito.

Uso:  python analisis/revisar_clasificacion.py analisis/clasificacion/mark.csv 1-325 552-601

Los numeros son los id que deberia tener. Si el archivo tiene la columna `quote`
(la usa la clasificacion con AI), tambien revisa que esas palabras esten en la resena.
"""
import re, sys
import pandas as pd

VALORES = {
    "ads": "complains praises_none would_accept something_else not_mentioned",
    "pays": "yes no not_said",
    "complaint": "ads price_limits wrong_answers app_broken images privacy_trust other none",
    "emotion": "angry disappointed cheated worried happy none",
    "action": "leaves changes_app asks_change none",
}
f = pd.read_csv(sys.argv[1], dtype=str, keep_default_na=False)
faltan_col = [c for c in ["id", *VALORES] if c not in f]
if faltan_col:
    sys.exit(f"MAL: faltan columnas {faltan_col}")
f["id"] = f["id"].astype(int)
errores = []
esperados = set()
for r in sys.argv[2:]:
    a, b = map(int, r.split("-")); esperados |= set(range(a, b + 1))
if esperados:
    if x := sorted(esperados - set(f.id)): errores.append(f"faltan {len(x)} id: {x[:20]}")
    if x := sorted(set(f.id) - esperados): errores.append(f"sobran {len(x)} id: {x[:20]}")
if f.id.duplicated().any(): errores.append(f"id repetidos: {f.id[f.id.duplicated()].tolist()[:20]}")
for c, v in VALORES.items():
    x = f[~f[c].isin(v.split() + ["cant_tell"])]
    if len(x): errores.append(f"{c}: valores que no existen en id {x.id.tolist()[:20]}")
if "quote" in f:
    limpio = lambda t: re.sub(r"\s+", " ", t.lower()).strip()
    t = pd.read_csv("data/para-clasificar.csv").set_index("id").texto.map(limpio)
    x = [i for i, q in zip(f.id, f.quote) if not limpio(q) or limpio(q) not in t.get(i, "")]
    if x: errores.append(f"quote no esta en la resena en {len(x)} id: {x[:20]}")
print("MAL\n- " + "\n- ".join(errores) if errores else f"BIEN: {len(f)} resenas")
sys.exit(bool(errores))
