# Cómo clasificar cada reseña

Es el instrumento del estudio. Se clasifica en inglés porque así va en el reporte.

## Pasos para clasificar a mano (Mark y Nessim)

1. Copia `data/para-clasificar.csv` a `analisis/clasificacion/tu-nombre.csv` y deja solo los números que te tocan en `TAREAS.md`.
2. Agrega estas columnas: `ads`, `pays`, `complaint`, `emotion`, `action`, `notes`.
3. Lee la reseña y pon 1 valor en cada columna, menos en `notes`, que es opcional.
4. Al terminar, corre `analisis/revisar_clasificacion.py` para ver si falta algo.
5. **No abras `data/clave.csv`.** Si sabes la fecha o las estrellas, ya no eres neutral.

**Qué puede hacer tu AI:** explicarte las reglas, traducir, mostrarte las reseñas de 20 en 20 y guardar tus respuestas. **El código lo decides tú.** El plan le dice al profesor que se hace a mano, así que tiene que ser verdad.

## Clasificación con AI

Un AI clasifica las 951 con las mismas reglas y se compara con lo hecho a mano. En el reporte se dice que lo hizo un AI. Sus códigos solo se usan en las 300 que nadie leyó (id 652 a 951).

1. Lee cada reseña y decide por lo que significa. **No uses un script con palabras clave**, que es justo el error que queremos corregir.
2. Ve en bloques de 25 y guarda después de cada bloque.
3. Usa las mismas columnas y agrega `quote`: de 2 a 8 palabras copiadas exactamente de la reseña, las que más pesaron en `ads` o en `complaint`.
4. No abras `data/clave.csv` ni los archivos de `clasificacion/` de otras personas.
5. Haz la segunda vuelta en un chat nuevo, sin ver la primera. Si no son iguales, no las arregles: esa diferencia es un resultado.
6. Corre `python analisis/revisar_clasificacion.py analisis/clasificacion/ai_1.csv 1-951`, y lo mismo con `ai_2.csv`. Corrige hasta que diga BIEN.
7. Anota el modelo exacto en `USO-DE-AI.md`.

## Valores

| Columna | Valores |
|---|---|
| `ads` | `complains` · `praises_none` · `would_accept` · `something_else` · `not_mentioned` |
| `pays` | `yes` · `no` · `not_said` |
| `complaint` | `ads` · `price_limits` · `wrong_answers` · `app_broken` · `images` · `privacy_trust` · `other` · `none` |
| `emotion` | `angry` · `disappointed` · `cheated` · `worried` · `happy` · `none` |
| `action` | `leaves` · `changes_app` · `asks_change` · `none` |

Si no se entiende la reseña, pon `cant_tell` en todas.

## Casos que confunden

Los ejemplos son inventados.

| La reseña dice algo como... | `ads` | Por qué |
|---|---|---|
| "Pago todos los meses y ahora me salen anuncios" | `complains`, y `pays` = `yes` | Es el caso que más nos interesa |
| "Buenísima, sin anuncios" | `praises_none` | Celebra que no hay |
| "Déjenme ver un anuncio para tener más fotos" | `would_accept` | Los aceptaría a cambio de algo |
| "Me hizo un anuncio horrible para mi negocio" | `something_else` | Usó ChatGPT para hacer un anuncio |
| "Vi la propaganda en YouTube y es mentira" | `something_else` | El anuncio es de ChatGPT, no está dentro de ChatGPT |
| "Si algún día ponen anuncios, me voy" | `complains` | Le molesta la idea. Anótalo en `notes` |
| "Tiene pocos anuncios, me gusta" | `something_else` | Ni se queja ni dice que no hay. Anótalo en `notes` |

## La versión en inglés, como va en el plan

| Code | Options | How to decide |
|---|---|---|
| 1. What it says about ads | A. Complains about ads in ChatGPT | The person saw ads in ChatGPT, or knows about them, and doesn't like it. Example: the app was better before it had ads. |
|  | B. Praises that there are no ads | Not having ads is a reason why they like it. Example: great app and no ads. |
|  | C. Would accept ads for something | They would watch ads to get more free use. Example: let me watch an ad to make another picture. |
|  | D. Ads about something else | They used ChatGPT to make an ad, saw an ad for ChatGPT in another app, or say "false advertising". |
|  | E. Doesn't mention ads | Use it for the 400 random reviews when it applies. |
| 2. Does the person pay? | Yes / No / Doesn't say | Only yes or no if the review says it. Don't guess. |
| 3. Main complaint | Ads / Price or limits / Wrong answers / App doesn't work / Images / Privacy or trust / Other / None | Choose only 1, the one that takes up most of the review. If 2 are equal, choose the first one mentioned. |
| 4. Emotion | Angry / Disappointed / Feels cheated / Worried / Happy / None | Use the words, capital letters and emojis. If it could be sarcasm, mark it in the notes. |
| 5. What they'll do | Leaves or uninstalls / Changes to another AI / Asks for a change / Nothing | Only if the review says it. |
