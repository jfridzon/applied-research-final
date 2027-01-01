# Resultados

## Resumen
- Tarea: M5, análisis final, y M7, emociones y estrellas contra texto.
- **H1 se cumple, pero es muy poco.** Las quejas de anuncios pasaron de 32 de 27,251 (0.12%) a 52 de 11,172 (0.47%) de las reseñas de 1 y 2 estrellas. Es 4.0 veces lo de antes, y siguen siendo menos de 1 de cada 200.
- **H2 se cumple.** De las que hablan de anuncios en ChatGPT, celebraban que no hay 299 de 368 (81.25%) y ahora 75 de 158 (47.47%).
- **RQ1:** si no se quitan las repetidas de agosto, el resultado de después sube de 0.47% a 2.63%. Cambia la conclusión.
- **Emociones (M7):** suenan enojadas 45 de 83 (54.22%) de las quejas de anuncios y 108 de 339 (31.86%) de las otras quejas. Además, 33 de las 130 quejas de anuncios venían con 4 o 5 estrellas.
- De dónde sale: los códigos de Claude y ChatGPT (kappa de `ads` 0.94), con Gemini en las 331 reseñas donde no coincidieron.
- Cómo lo revisé: otro código, escrito aparte, da los mismos números en H1, H2, RQ1, las quejas al azar, las emociones y el kappa. H1 y H2 aguantan todas las pruebas de abajo.
- Qué NO pude confirmar: que los anuncios lo causaron, porque no hay grupo de control. Ninguna persona comprobó a los AIs. Hay 32 quejas de antes del 9 de febrero, cuando oficialmente no había anuncios: unas hablan del aviso de enero y en otras no se sabe qué vieron.
- Decisión que necesito de Jaime: ninguna.

Lo saca `analisis/analisis.py`. Asociación no es causa.

## H1: quejas de anuncios entre las reseñas de 1 y 2 estrellas

| | Antes | Después |
|---|---|---|
| **Sin repetidas** | 32 de 27,251 (0.12%) | 52 de 11,172 (0.47%) |
| Con repetidas (RQ1) | 32 de 27,259 (0.12%) | 376 de 14,318 (2.63%) |

- Sin repetidas: χ²(1, N = 38,423) = 44.0, p < .001, phi = 0.034. Diferencia: +0.35 puntos (intervalo de 95%: +0.22 a +0.48).
- Con repetidas: χ²(1, N = 41,577) = 608.0, p < .001, phi = 0.121. Diferencia: +2.51 puntos (intervalo de 95%: +2.24 a +2.77).
- Las repetidas suman 324 quejas, todas de agosto de 2026. Se clasificaron por frase: son 10 frases, y Claude y Gemini dijeron que las 10 son quejas.

## H2: de las que hablan de anuncios en ChatGPT, cuántas celebran que no hay

| Antes | Después |
|---|---|
| 299 de 368 (81.25%) | 75 de 158 (47.47%) |

- χ²(1, N = 526) = 61.4, p < .001, phi = 0.342. Diferencia: -33.78 puntos (intervalo de 95%: -42.53 a -25.03).

## Qué dice la gente cuando menciona anuncios

| Código | Antes | Después |
|---|---|---|
| praises_none | 299 de 491 (60.90%) | 75 de 214 (35.05%) |
| complains | 54 de 491 (11.00%) | 76 de 214 (35.51%) |
| would_accept | 15 de 491 (3.05%) | 7 de 214 (3.27%) |
| something_else | 100 de 491 (20.37%) | 42 de 214 (19.63%) |
| not_mentioned | 19 de 491 (3.87%) | 8 de 214 (3.74%) |
| cant_tell | 4 de 491 (0.81%) | 6 de 214 (2.80%) |

Son las 705 que encontraron las palabras clave, con cualquier número de estrellas. El gráfico solo usa las que sí hablan de anuncios, sin `not_mentioned` ni `cant_tell`.

## Los que pagan (exploratoria)

Todas las quejas de anuncios, con cualquier número de estrellas.

| ¿Paga? | Antes | Después |
|---|---|---|
| Sí | 2 | 11 |
| No | 2 | 3 |
| No lo dice | 50 | 62 |

Dicen que pagan 13. Son menos de 20, así que solo se describe.

## Acuerdo entre los 2 AIs

| Código | Coinciden | Kappa | Diferencias | Los 3 distintos |
|---|---|---|---|---|
| ads | 95.8% | 0.94 | 46 | 2 |
| pays | 97.3% | 0.82 | 30 | 0 |
| complaint | 91.7% | 0.89 | 92 | 17 |
| emotion | 81.4% | 0.73 | 206 | 25 |
| action | 97.0% | 0.90 | 33 | 1 |

Son 407 diferencias en 331 reseñas. Gemini le dio la razón a Claude en 216 y a ChatGPT en 146. En las demás los 3 dijeron algo distinto y quedó `cant_tell`. Están en `desacuerdos.csv`.

El kappa dice cuánto coinciden 2 AIs. No dice si tienen razón: ninguna persona los comprobó.

## De qué se quejan (reseñas bajas al azar)

386 reseñas: 197 antes y 189 después. Se quitaron 14 con `cant_tell`.

| Queja | Antes | Después | Diferencia |
|---|---|---|---|
| Price or limits | 20 de 197 (10.15%) | 26 de 189 (13.76%) | +3.60 puntos (intervalo de 95%: -2.87 a +10.08) |
| Wrong answers | 28 de 197 (14.21%) | 45 de 189 (23.81%) | +9.60 puntos (intervalo de 95%: +1.81 a +17.38) |
| App doesn't work | 58 de 197 (29.44%) | 45 de 189 (23.81%) | -5.63 puntos (intervalo de 95%: -14.43 a +3.16) |
| Images | 33 de 197 (16.75%) | 14 de 189 (7.41%) | -9.34 puntos (intervalo de 95%: -15.76 a -2.93) |
| Privacy or trust | 4 de 197 (2.03%) | 12 de 189 (6.35%) | +4.32 puntos (intervalo de 95%: +0.32 a +8.31) |
| Other | 35 de 197 (17.77%) | 31 de 189 (16.40%) | -1.36 puntos (intervalo de 95%: -8.87 a +6.14) |
| None | 19 de 197 (9.64%) | 16 de 189 (8.47%) | -1.18 puntos (intervalo de 95%: -6.90 a +4.54) |

- χ²(6, N = 386) = 18.4, p = .005, V de Cramer = 0.218
- Se unieron con Other para la prueba: ninguna.

## Emociones: quejas de anuncios contra las otras quejas (M7)

Las 2 columnas son reseñas de 1 y 2 estrellas. Quejas de anuncios: las 84 de H1. Otras quejas: las 351 de las 400 al azar que se quejan de otra cosa. Se quitaron 1 y 12 con `cant_tell`.

| Emoción | Quejas de anuncios | Otras quejas |
|---|---|---|
| angry | 45 de 83 (54.22%) | 108 de 339 (31.86%) |
| disappointed | 29 de 83 (34.94%) | 184 de 339 (54.28%) |
| cheated | 6 de 83 (7.23%) | 6 de 339 (1.77%) |
| worried | 1 de 83 (1.20%) | 14 de 339 (4.13%) |
| happy | 0 de 83 (0.00%) | 2 de 339 (0.59%) |
| none | 2 de 83 (2.41%) | 25 de 339 (7.37%) |

- χ²(3, N = 422) = 17.1, p < .001, V de Cramer = 0.201. Para la prueba se juntaron `cheated`, `worried`, `happy`, porque se esperaban menos de 5 casos.
- **Las quejas de anuncios suenan más enojadas:** 45 de 83 (54.22%) contra 108 de 339 (31.86%). Diferencia: +22.36 puntos (intervalo de 95%: +10.55 a +34.17).
- En las otras quejas lo más común es `disappointed`.

| Prueba | Enojo en quejas de anuncios | Enojo en otras quejas | Chi-square de todas las emociones |
|---|---|---|---|
| Resultado principal | 45 de 83 (54.22%) | 108 de 339 (31.86%) | χ²(3, N = 422) = 17.1, p < .001, V de Cramer = 0.201 |
| Solo los códigos de Claude | 48 de 80 (60.00%) | 132 de 352 (37.50%) | χ²(3, N = 432) = 15.3, p = .002, V de Cramer = 0.188 |
| Solo los códigos de ChatGPT | 39 de 81 (48.15%) | 60 de 351 (17.09%) | χ²(2, N = 432) = 37.9, p < .001, V de Cramer = 0.296 |
| Solo las de 1 estrella | 42 de 73 (57.53%) | 97 de 287 (33.80%) | χ²(2, N = 360) = 14.2, p < .001, V de Cramer = 0.199 |
| Solo después del 9 de febrero | 29 de 51 (56.86%) | 62 de 167 (37.13%) | χ²(2, N = 218) = 6.3, p = .042, V de Cramer = 0.170 |

`emotion` es el código donde los 2 AIs menos coincidieron (kappa 0.73). Comparar los 2 grupos no dice por qué la gente está enojada.

## Cuando las estrellas y el texto no dicen lo mismo (M7)

| Lo que dice el texto | 1 o 2 estrellas | 3 estrellas | 4 o 5 estrellas |
|---|---|---|---|
| Se queja de anuncios | 84 de 130 (64.62%) | 13 de 130 (10.00%) | 33 de 130 (25.38%) |
| Celebra que no hay anuncios | 7 de 374 (1.87%) | 8 de 374 (2.14%) | 359 de 374 (95.99%) |
| Suena molesto (las 705 con palabras de anuncios) | 141 de 194 (72.68%) | 23 de 194 (11.86%) | 30 de 194 (15.46%) |
| Suena contento (las 705 con palabras de anuncios) | 6 de 457 (1.31%) | 9 de 457 (1.97%) | 442 de 457 (96.72%) |

- **33 de 130 (25.38%) de las quejas de anuncios vienen con 4 o 5 estrellas.** Quien solo mira las reseñas bajas no las ve. H1 tampoco las cuenta, porque el plan solo usa las de 1 y 2 estrellas. Antes del 9 de febrero eran 19 de 54 (35.19%) y después, 14 de 76 (18.42%).
- Al revés también pasa: 33 de 400 (8.25%) de las reseñas bajas al azar suenan contentas.
- Las filas no se suman, porque una reseña puede estar en 2. Las 705 no son una muestra de todas las reseñas, así que estos porcentajes solo hablan de las que mencionan anuncios.

## Sentimiento neto sobre los anuncios

Como en clase: positivas menos negativas, entre el total. Positiva es celebrar que no hay anuncios, negativa es quejarse y neutral es aceptarlos.

| | Antes | Después |
|---|---|---|
| Sentimiento neto | +67 (n = 368) | -1 (n = 158) |

- Cambio: -67 puntos (intervalo de 95%: -84 a -50). Usa las mismas reseñas que H2, así que es otra forma de ver lo mismo y no una prueba nueva.

## Revisar que aguante

### H1

| Prueba | Antes | Después | Chi-square |
|---|---|---|---|
| Resultado principal | 32 de 27,251 (0.12%) | 52 de 11,172 (0.47%) | χ²(1, N = 38,423) = 44.0, p < .001, phi = 0.034 |
| Sin 28 de febrero a 18 de marzo | 32 de 27,251 (0.12%) | 52 de 10,861 (0.48%) | χ²(1, N = 38,112) = 46.1, p < .001, phi = 0.035 |
| "Antes" hasta el 15 de enero | 27 de 26,309 (0.10%) | 52 de 11,172 (0.47%) | χ²(1, N = 37,481) = 49.1, p < .001, phi = 0.036 |
| Solo las 551 del plan | 29 de 27,251 (0.11%) | 47 de 11,172 (0.42%) | χ²(1, N = 38,423) = 39.6, p < .001, phi = 0.032 |
| Frase repetida 10 veces | 32 de 27,237 (0.12%) | 52 de 11,105 (0.47%) | χ²(1, N = 38,342) = 44.4, p < .001, phi = 0.034 |
| Frase repetida 50 veces | 32 de 27,259 (0.12%) | 142 de 12,064 (1.18%) | χ²(1, N = 39,323) = 213.2, p < .001, phi = 0.074 |
| Solo los códigos de Claude | 31 de 27,251 (0.11%) | 49 de 11,172 (0.44%) | χ²(1, N = 38,423) = 40.2, p < .001, phi = 0.032 |
| Solo los códigos de ChatGPT | 29 de 27,251 (0.11%) | 52 de 11,172 (0.47%) | χ²(1, N = 38,423) = 48.6, p < .001, phi = 0.036 |

### H2

| Prueba | Antes | Después | Chi-square |
|---|---|---|---|
| Resultado principal | 299 de 368 (81.25%) | 75 de 158 (47.47%) | χ²(1, N = 526) = 61.4, p < .001, phi = 0.342 |
| Solo los códigos de Claude | 300 de 369 (81.30%) | 75 de 154 (48.70%) | χ²(1, N = 523) = 56.9, p < .001, phi = 0.330 |
| Solo los códigos de ChatGPT | 297 de 364 (81.59%) | 75 de 156 (48.08%) | χ²(1, N = 520) = 60.2, p < .001, phi = 0.340 |
| Solo las 551 del plan | 231 de 290 (79.66%) | 58 de 136 (42.65%) | χ²(1, N = 426) = 58.1, p < .001, phi = 0.369 |

### Lo que las palabras clave no encontraron

En las 400 al azar, 1 habla de anuncios sin usar nuestras palabras clave: la 587 (`would_accept`).

No se entendieron 21 de las 1,105 en `ads`.

### La muestra

- **Población:** la gente que reseña ChatGPT en Android. **Marco:** la base de Kaggle, que no trae todas las reseñas. Quien escribe lo decide solo, así que esto no representa a todos los usuarios.
- **Las 705 con palabras de anuncios** son todas las que encontramos, no una muestra. Por eso H1 puede usar como total todas las reseñas bajas.
- **Las 400 al azar** están repartidas igual: 200 de antes y 200 de después, para que los 2 periodos pesen lo mismo. Con 200 por grupo, cada porcentaje tiene un margen de hasta 6.9 puntos.
- Tener más reseñas no arregla una base mala. Con más de un millón, el resultado salía mal hasta quitar las repetidas de agosto.

### Casos esperados en cada prueba

La regla de la clase: ninguna celda por debajo de 1 y no más del 20% por debajo de 5.

| Prueba | La celda más pequeña esperaba |
|---|---|
| H1 sin repetidas | 24.4 |
| H1 con repetidas | 140.5 |
| H2 | 45.7 |
| De qué se quejan | 7.8 |
| Emociones | 5.3 |
