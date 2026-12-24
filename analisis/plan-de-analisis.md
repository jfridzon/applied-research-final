# Plan de análisis

Se decide antes de ver los resultados de la clasificación, para no acomodar las pruebas a lo que salga. Si el profesor pide cambios, Jaime los anota en `DECISIONES.md`.

## Preparar

1. Unir los CSV de `clasificacion/` con `data/clave.csv` por `id`.
2. En las 100 que clasificaron 2 personas, resolver las diferencias entre los 2 y anotar cuántas fueron.
3. "Antes" es hasta el 8 de febrero de 2026. "Después", desde el 9.

## Pruebas

| Pregunta | Qué se compara | Prueba |
|---|---|---|
| **H1** | Quejas reales de anuncios (`complains`) entre **todas** las reseñas de 1 y 2 estrellas: 27,251 antes y 11,172 después | Chi-square 2x2 |
| **H2** | `praises_none` entre las que hablan de anuncios en ChatGPT (sin `something_else`) | Chi-square 2x2 |
| **RQ1** | H1 con y sin las reseñas repetidas | Los 2 porcentajes, lado a lado |
| **Objetivo 3** | Cuántas quejas dicen que pagan | Conteo. Si son menos de 20, solo se describe |
| **De qué se quejan** | `complaint` en las 400 al azar, antes y después | Chi-square, uniendo categorías con pocos casos |

Con cada prueba van los conteos, el porcentaje, p y phi. Con tanta data casi todo sale significativo, así que lo que importa es el tamaño.

**Cuidado con H1:** las 951 no son una muestra pareja. Las que mencionan anuncios están todas y las otras 400 son una muestra. Nunca se calcula un porcentaje sobre las 951 juntas.

## Revisar que aguante

- Sin las reseñas del 28 de febrero al 18 de marzo.
- Con "antes" hasta el 15 de enero, porque el 16 se avisó que venían los anuncios.
- Buscar en las 400 al azar si alguna habla de anuncios sin usar nuestras palabras clave.
- Con el límite de frases repetidas en 10 y en 50, en vez de 20.

## Gráficos para el reporte

1. **El principal:** el porcentaje de quejas sobre anuncios antes, después y después con las repetidas.
2. Estrellas por mes, con agosto marcado. Ya hay una versión en `graficos/estrellas-por-mes.png`.
3. Qué dice la gente cuando menciona anuncios, antes y después.
4. De qué se queja la gente de verdad.
