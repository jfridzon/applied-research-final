# ChatGPT contra Claude: mis números

## Resumen
- Tarea: M6, comprobar la comparación con otra app. **Falta la mitad:** compararlo con H9, que todavía no está.
- Qué hice: saqué los números con mi propio código, sin ver nada de Henry.
- **En los mismos días, las quejas de anuncios subieron en ChatGPT y casi no existen en Claude.** ChatGPT pasó de 18 de 12,287 (0.15%) a 7 de 1,177 (0.59%) de las reseñas bajas. Claude pasó de 0 de 1,291 a 0 o 2 de 1,259, según qué AI las lea.
- **No es concluyente.** ChatGPT subió 0.45 puntos más que Claude (95%: +0.01 a +1.14) con los códigos de Claude, y 0.29 más (95%: -0.24 a +1.00) con los de Gemini.
- De dónde sale: `otra-app-numeros.md`, que lo escribe `otra-app-verificacion.py`.
- Cómo lo revisé: 2 AIs leyeron las 24 reseñas de Claude que mencionan anuncios y coincidieron en 20.
- Qué NO pude confirmar: que la diferencia sea por los anuncios. Son 7 semanas de "después", pocas quejas y usuarios distintos.
- Decisión que necesito de Jaime: ninguna por ahora.

## Cómo se hizo

- **Bases:** la nuestra para ChatGPT y [generative-ai-reviews-50k](https://huggingface.co/datasets/jahnavik186/generative-ai-reviews-50k) para Claude.
- **Igual para las 2:** del 13 de mayo de 2025 al 31 de marzo de 2026, 10 palabras o más, las palabras clave de `piloto.py` y la regla de las repetidas. En estas fechas no se quitó ninguna.
- **Qué se cuenta:** quejas de anuncios entre las reseñas de 1 y 2 estrellas, como en H1. ChatGPT sale de `clasificacion/final.csv` y Claude, de `clasificacion/app-claude.csv`.
- **Prueba:** Fisher, porque hay casillas con menos de 5 casos.

## Qué se puede decir

- En ChatGPT el aumento se ve también en esta ventana más corta (Fisher, p = .005).
- Después del 9 de febrero, ChatGPT tiene más quejas que Claude según los códigos de Claude (p = .006), pero no está claro con los de Gemini (p = .099).
- En la app de Claude, 6 reseñas celebran que no hay anuncios.

## Qué no se puede decir

- **Que los anuncios lo causaron.** Claude no es un grupo de control: sus usuarios son otros y nadie los repartió al azar.
- **Que la diferencia está comprobada.** Sin el 28 de febrero al 18 de marzo, los 2 intervalos incluyen el cero.
- **Que subieron las menciones.** Contando solo palabras clave, el cambio no es claro en ninguna de las 2 apps.

## Lo que Henry y Jaime tienen que saber

1. **2 reseñas deciden el resultado.** La 18 y la 22 de `app-claude.csv`: Gemini dijo `complains` y Claude no. La 18 habla de avisos para pagar el plan. En la 22, "ads" parece ser "adds". Conviene que las lea un tercer AI.
2. **Claude clasificó reseñas de su propia app.** Además, vio las fechas y las estrellas de esas reseñas antes de clasificarlas. Gemini no vio nada de eso. Por eso van los 2 resultados.
3. **Nuestra base no trae todas las reseñas.** Del 9 al 31 de marzo tiene 1,524 de ChatGPT y la otra tiene 10,000. Casi todas las nuestras (1,483) están también en la otra. Las menciones de anuncios son 0.20% y 0.45%, una diferencia que puede ser casualidad (p = .199). Va en los límites del reporte.
4. **Perplexity** baja de 226 de 3,059 (7.39%) a 5 de 514 (0.97%) en menciones. Es solo con palabras clave, sin leerlas.

## Lo que falta

Cuando esté H9, comparar número por número y revisar que su conclusión no diga más que esto.
