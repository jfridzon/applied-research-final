## Resumen
- Tarea: revisar si la data sirve para el tema de los anuncios.
- Qué encontré: sirve, pero hay que quitar una ola de reseñas repetidas en agosto de 2026.
- El dato más importante: con las repetidas, 2.70% de las quejas mencionan anuncios. Sin ellas, 0.55%. Sale de `analisis/piloto-resultados.json`.
- Qué NO pude confirmar: quién escribió las repetidas, ni si el problema viene de Google Play o del dataset.
- Decisión de Jaime: quitarlas del análisis principal y reportar los 2 resultados.

# Qué trae

| | |
|---|---|
| Filas originales | 1,278,681 |
| Reseñas únicas | 1,267,368 |
| Fechas | 25 de julio de 2023 a 23 de diciembre de 2026 |
| Periodo que usamos | desde enero de 2025: 954,666 |
| Con 5 palabras o más | 263,314 |
| **Las que usamos, sin repetidas** | **260,002** (188,965 antes de los anuncios y 71,037 después) |

Cada reseña trae texto, estrellas, fecha y versión de la app. **No trae país, idioma ni plan.**

# Qué salió en la primera revisión

"Bajas" son las de 1 y 2 estrellas. "Mencionan" es que tienen palabras como *ads* o *advertisement*.

| | Antes | Después | Después, con repetidas |
|---|---|---|---|
| Promedio de estrellas | 4.23 | 4.19 | 4.06 |
| Reseñas bajas | 27,251 | 11,172 | 14,318 |
| Bajas que mencionan anuncios | 72 (0.26%) | 62 (0.55%) | 386 (2.70%) |

- Antes contra después: χ²(1) = 19.3, p < .001, phi = .02. Es significativo pero muy pequeño.
- De todas las que mencionan anuncios, las de 1 y 2 estrellas pasaron de 72 de 376 a 62 de 175. χ²(1) = 17.2, p < .001, phi = .18.
- Si además se quitan las del 28 de febrero al 18 de marzo, casi no cambia: 0.26% y 0.56%.

# Problemas de la data

1. **La ola de agosto de 2026.** 3,146 de 3,302 reseñas del mes tienen una frase que se repite en 20 o más reseñas. Todas son de 1 estrella y 324 mencionan anuncios. Sin ellas quedan 156 reseñas ese mes, muy pocas para sacar conclusiones de agosto.
2. **Las palabras clave se equivocan.** También atrapan a quien usó ChatGPT para hacer un anuncio, a quien dice "false advertising" y a quien celebra que no hay anuncios. Por eso hay que leerlas.
3. **No es todo Google Play.** El dataset parece guardar solo una parte de las reseñas de cada día, y faltan días en marzo, julio y agosto de 2026.
4. **No hay país.** Los anuncios llegaron a cada país en un momento distinto. En el grupo "después" hay gente que todavía no los había visto.
5. **Otra polémica casi al mismo tiempo.** El 28 de febrero, tras el acuerdo de OpenAI con el Departamento de Defensa, [las desinstalaciones en Estados Unidos subieron 295% en 1 día](https://techcrunch.com/2026/03/02/chatgpt-uninstalls-surged-by-295-after-dod-deal/).
6. **Los anuncios se avisaron antes.** [OpenAI lo dijo el 16 de enero](https://openai.com/index/our-approach-to-advertising-and-expanding-access/), así que algunas quejas de "antes" ya son por eso.
7. **La mayoría de las reseñas dice 1 a 3 palabras**, como "good". Por eso usamos las de 5 o más.

# Cómo se detectan las repetidas

Se separa cada reseña en frases. Si una frase de 5 palabras o más aparece en 20 o más reseñas del mismo mes, esas reseñas se marcan. La regla es igual para todos los meses y todas las estrellas, para no escoger lo que nos conviene. Fuera de agosto solo marcó 166, en abril y junio de 2025.

# ¿Se puede comparar con otra app?

El otro dataset que vimos ([Mendeley](https://data.mendeley.com/datasets/dnkdxxdpzk/1), 7 apps de AI) termina en noviembre de 2025, antes de los anuncios. No sirve de grupo de control. Haría falta uno con reseñas de 2026.
