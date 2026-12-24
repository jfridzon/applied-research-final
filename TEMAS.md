# Temas posibles

**Por ahora vamos con el 1.** Los demás quedan aquí por si el grupo prefiere cambiar. Lo que se ha avanzado está en `PROYECTO.md`.

Todos usan data que ya existe. "Comprobado" significa que se abrió la página de la data. Solo se ha descargado y analizado la data del 1.

## 1. ¿Qué pasó con la opinión sobre ChatGPT cuando le pusieron anuncios? (recomendado)

- **Contexto:** los anuncios empezaron en Estados Unidos el 9 de febrero de 2026, solo en los planes Free y Go, y después llegaron a más países.
- **Data (comprobado):** [1.27 millones de reseñas de ChatGPT en Google Play](https://www.kaggle.com/datasets/ashishkumarak/chatgpt-reviews-daily-updated), de julio de 2023 a hoy, con estrellas, texto y fecha.
- **Análisis:** quejas y estrellas antes y después, chi-square, sentiment, y de qué se queja la gente.
- **Decisión:** cómo meter anuncios en un producto de AI sin perder confianza.
- **En una entrevista:** "Medí cómo reaccionaron los usuarios cuando ChatGPT empezó a mostrar anuncios".
- **Riesgos:** no dice el país de cada reseña, muchas solo dicen "good", y el 28 de febrero hubo otra polémica (el acuerdo de OpenAI con el Departamento de Defensa). Hay menos reseñas en marzo, julio y agosto de 2026.

## 2. ¿Qué hace que alguien le ponga 1 estrella a un AI?

- **Pregunta:** ¿pesan más los límites del plan gratis, el precio, los errores o los anuncios? ¿Cambia según la app?
- **Data (comprobado):** [70,000 reseñas en inglés, 10,000 de cada una](https://data.mendeley.com/datasets/dnkdxxdpzk/1): ChatGPT, Gemini, Copilot, Perplexity, Claude, DeepSeek y Grok.
- **Análisis:** clasificar quejas, chi-square por app y regresión logística (1 estrella o no).
- **Decisión:** qué arreglar primero para no perder usuarios.
- **En una entrevista:** "Comparé por qué la gente se frustra con 7 apps de AI".
- **Riesgos:** ya hay estudios parecidos, así que es menos original. Es la opción más segura.

## 3. ¿Qué pasa cuando un banco te atiende con un chatbot?

- **Pregunta:** cuando alguien se queja de que no logró hablar con una persona, ¿de qué bancos y productos viene, y cómo termina la queja?
- **Data (comprobado):** [quejas al CFPB con el texto del cliente](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/), de 2011 a agosto de 2026. Es data oficial del gobierno de Estados Unidos.
- **Análisis:** buscar quejas que mencionen chatbots o atención automática, tendencia por año, chi-square por banco y producto.
- **Decisión:** cuándo un banco debe pasar al cliente a una persona.
- **En una entrevista:** muy bueno para finanzas, consultoría y banca.
- **Riesgos:** no sabemos cuántas quejas mencionan chatbots, hay que contarlas primero. Los archivos son grandes. Las quejas no representan a todos los clientes.

## 4. ¿Decir "hecho con AI" le cuesta ventas a un producto?

- **Contexto:** Steam obliga a los juegos a decir si usaron AI generativa.
- **Data (comprobado):** [juegos de 2024 y 2025 que lo dicen, comparados con juegos parecidos que no](https://data.mendeley.com/datasets/zd77888mxw/1).
- **Análisis:** comparar opiniones y número de reseñas entre los 2 grupos, por precio y género.
- **Decisión:** si a una marca le conviene avisar que usa AI, y cómo.
- **En una entrevista:** sirve para cualquier empresa que esté usando AI en sus productos.
- **Riesgos:** ya se ha estudiado. Habría que buscar un ángulo propio, como en qué tipo de juego no importa. La data no trae ventas, solo reseñas.

## 5. ¿Qué tan honestas son las ofertas de trabajo para gente que empieza?

- **Pregunta:** ¿las empresas esconden el sueldo más en puestos junior que en los senior? ¿Qué piden?
- **Data (comprobado):** [ofertas de trabajo diarias desde noviembre de 2026](https://huggingface.co/datasets/Reaver1000/job-market-daily). Un análisis del autor sobre 35,259 ofertas dice que muestran sueldo 2.2% de las junior y 20.1% de las senior.
- **Análisis:** chi-square de sueldo por nivel, sector y país. Qué frases usan para no decirlo.
- **Decisión:** cómo debería anunciarse una empresa para atraer estudiantes (employer branding).
- **En una entrevista:** le interesa a cualquiera que contrate.
- **Riesgos:** muchas ofertas son de Alemania y Reino Unido, y hay pocas junior. El dato principal ya lo publicó el autor.

## 6. ¿A quién le puedes vender AI y a quién no?

- **Pregunta:** ¿qué tipos de persona confían en la AI, cuáles no, y qué los separa?
- **Data (comprobado):** [encuesta de Pew a adultos de Estados Unidos sobre AI](https://www.pewresearch.org/science/datasets/) (Wave 152, 5,410 personas). Hay que crear una cuenta gratis para descargarla.
- **Análisis:** chi-square, segmentación y regresión logística.
- **Decisión:** a qué segmento dirigirse y con qué mensaje.
- **En una entrevista:** segmentación con una muestra que sí representa al país.
- **Riesgos:** es de agosto de 2024, y las opiniones sobre AI cambian rápido. Es una encuesta hecha por otros.

## 7. ¿Qué le molesta a la gente de los anuncios hechos con AI?

- **Pregunta:** ¿se quejan de cómo se ve, de que quita trabajos, o de la marca?
- **Data (comprobado):** [9,423 comentarios de YouTube en anuncios de comida y bebida hechos con AI](https://data.mendeley.com/datasets/hkrdj6pjxg/1).
- **Análisis:** clasificar los motivos, sentiment y chi-square de motivo por anuncio.
- **Decisión:** cuándo una marca puede usar AI en su publicidad.
- **En una entrevista:** muy bueno para marketing y publicidad.
- **Riesgos:** los comentarios pueden estar en otro idioma (las columnas están en indonesio). Ya existe un estudio parecido sobre Coca-Cola.

## Comparación rápida

| Tema | Original | Data lista | AI | Sirve para entrevistas |
|---|---|---|---|---|
| 1. Anuncios en ChatGPT | Alto | Alto | Sí | Alto |
| 2. Quejas de 7 AIs | Bajo | Alto | Sí | Medio |
| 3. Chatbots de bancos | Alto | Medio | Sí | Alto |
| 4. "Hecho con AI" | Medio | Alto | Sí | Medio |
| 5. Ofertas junior | Medio | Medio | No | Alto |
| 6. A quién venderle AI | Medio | Alto | Sí | Medio |
| 7. Anuncios con AI | Medio | Bajo | Sí | Alto |

La comparación es una opinión inicial, no un resultado.
