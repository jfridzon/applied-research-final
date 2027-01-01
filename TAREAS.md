# Tareas

Cada tarea dice qué se entrega y cómo saber que está terminada.

Al terminar: `- [x] tarea (Nombre: 1 línea de qué quedó y dónde)`

## Reunión

**Motzae Shabbat, alrededor de las 9 PM, en el library.** Para entonces cada uno tiene todo lo suyo subido. La reunión es para revisar, no para terminar tareas.

1. Mark cuenta los resultados en 5 minutos.
2. Revisamos el reporte y los slides juntos.
3. Decidimos quién presenta qué.
4. Practicamos con las preguntas de H8. Cada uno contesta también sobre lo que hicieron los demás.

**Orden para que nadie espere a nadie:**

| Primero, todo a la vez | Después | Al final |
|---|---|---|
| T1, H9, N4, M7 y H10 | M6 | H6 |

Si lo que necesitas está en un pull request abierto, usa esa rama. No esperes el merge.

## Todos

- [ ] **T0. Entender el proyecto.** Tu AI te explica [PROYECTO.md](PROYECTO.md). Si algo no te cuadra, se lo dices a Jaime por WhatsApp. No hace falta subir nada.

- [ ] **T1. Usar las clases.** El proyecto tiene que mostrar lo que aprendimos en el semestre. Todas las clases están en [clases/](clases/). Tu AI lee las que te tocan según la tabla de [research/metodos-de-clase.md](research/metodos-de-clase.md) y mejora tu propia entrega con eso: Nessim el reporte, Mark el análisis, Henry los slides. **La dirección del proyecto ya está decidida ahí y no cambia.**
  - Entrega: no es un archivo aparte. En el pull request de tu entrega, pon de 3 a 6 líneas: qué tomaste de qué clase y dónde quedó.

## Mark: data y análisis

- [x] **M1. Volver a correr el código.** (Mark: los números dan igual, también con la búsqueda ampliada. Está en `analisis/verificacion.md`) Sigue `data/README.md`, corre `analisis/piloto.py` y confirma que te da los mismos números de `data/revision.md`. Busca errores en el código, sobre todo en cómo se detectan las reseñas repetidas.
  - Mark ya lo corrió y los números le dieron igual. Falta subir el archivo.
  - Entrega: `analisis/verificacion.md`, con qué coincidió, qué no y qué cambiarías.
- [x] **M2. Clasificar las primeras 100 reseñas** (Mark: leyó a mano la 1 y Claude clasificó las otras 99. Está en `analisis/clasificacion/mark.csv`, y la columna `coder` dice quién hizo cada una) (id 1 a 100) con [research/esquema.md](research/esquema.md), sin hablar con Nessim ni ver su archivo.
  - Entrega: `analisis/clasificacion/mark.csv`
- [x] **M3. Medir cuánto coinciden Mark y Nessim** (Mark: 4 códigos pasan de .70 y `pays` da .66. Está en `analisis/kappa.md`, con 4 decisiones para Jaime) en esas 100, con Cohen's kappa para cada código. Si alguno da menos de .70, digan qué definición hay que arreglar. _Necesita M2 y N2._
  - Entrega: `analisis/kappa.md` y el código.
- [x] **M4. Clasificar con Claude** (Mark: las 1,105 están en `analisis/clasificacion/mark.csv` y el resumen en `m4-resumen.md`) de la 101 a la 1105, con las reglas nuevas de [research/esquema.md](research/esquema.md). No mires `nessim.csv`.
  - Entrega: se agregan a `analisis/clasificacion/mark.csv`, con el modelo en la columna `coder`
- [x] **M5. Análisis final** (Mark: H1 y H2 se cumplen y las repetidas cambian la conclusión. Está en `analisis/resultados.md`) según [analisis/plan-de-analisis.md](analisis/plan-de-analisis.md). Incluye el kappa entre los 2 AIs, el desempate con un tercer AI y las 324 repetidas de RQ1. _Necesita M4 y N3._
  - Entrega: código, `analisis/desacuerdos.csv` (lo que decidió el tercer AI), `analisis/resultados.md` y los gráficos en `analisis/graficos/`

- [ ] **M6. Comprobar la comparación con otra app.** Saca los números de H9 con tu propio código, sin mirar el de Henry, y revisa que la conclusión no diga más de lo que dan los datos. _Necesita H9._
  - Entrega: `analisis/otra-app-verificacion.md`
  - Mark: sus números ya están ahí. Falta compararlos con H9.

- [x] **M7. Emociones y sentimiento.** (Mark: las quejas de anuncios suenan más enojadas, y 33 de 130 venían con 4 o 5 estrellas. Está en `analisis/resultados.md`) Con `emotion` de `analisis/clasificacion/final.csv`: qué emoción muestran las quejas de anuncios comparadas con las otras quejas, y cuántas veces las estrellas y el texto no dicen lo mismo. Tabla cruzada y chi-square si hay casos suficientes. Si son pocos, solo se describe.
  - Entrega: se agrega a `analisis/resultados.md`, con 1 gráfico en `analisis/graficos/`

## Nessim: fuentes y reporte

- [x] **N1. Leer completos los artículos** de [research/fuentes.md](research/fuentes.md). Hasta ahora solo se usó el resumen de cada uno. Confirma que lo que decimos es cierto y busca 2 o 3 más, revisados por expertos, sobre anuncios en apps o en AI.
  - Entrega: `research/fuentes.md` actualizado, con la página de donde sale cada dato. (Nessim: seis textos completos comprobados y dos estudios adicionales; localizadores y limitaciones documentados.)
- [x] **N2. Clasificar las primeras 100 reseñas** (id 1 a 100), sin hablar con Mark ni ver su archivo. (Nessim: 100 reseñas codificadas de forma independiente con AI en `analisis/clasificacion/nessim.csv`, pendientes de aprobación metodológica de Jaime.)
  - Entrega: `analisis/clasificacion/nessim.csv`
- [x] **N5. Cancelada, no hay nada que entregar.** Nadie tiene que leer reseñas a mano. Donde los AIs no coincidan, decide un tercer AI en M5.
  - Entrega: `analisis/clasificacion/mano_nessim.csv`
- [x] **N3. Clasificar con ChatGPT** de la 101 a la 1105, con las reglas nuevas de [research/esquema.md](research/esquema.md). _Después de N5._
  - Entrega: se agregan a `analisis/clasificacion/nessim.csv`, con el modelo en una columna `coder`
  - Nessim: CSV de 1.105 reseñas y resumen de N3 en `analisis/clasificacion/n3-resumen.md`; validador oficial: `BIEN: 1105 resenas`. N5 queda separado, pendiente de revisión de Jaime.
- [ ] **N4. Borrador del reporte final** en inglés, siguiendo [ESTILO.md](ESTILO.md) y [el feedback del profesor](reporte/feedback-profesor.md). **Empieza ya** con introducción, fuentes, método, muestra, ética y límites. Resultados y recomendaciones, cuando esté M5.
  - Entrega: `reporte/reporte-borrador.md`, de 8 a 12 páginas, con un hueco `[M5]` donde falte un número. Nunca un número inventado.
  - Terminada cuando: cada punto de `feedback-profesor.md` tiene su párrafo, y dice qué cambió desde el plan y por qué. El borrador ya no habla de validación con personas: se cambia por el tercer AI, y que nadie lo comprobó va en los límites. **Ya se puede terminar:** los resultados están en `analisis/resultados.md` y las correcciones, con el texto sugerido, en [reporte/revision.md](reporte/revision.md). La comparación con otra app se agrega cuando esté H9. Tiene que cubrir todas las filas con R de [research/metodos-de-clase.md](research/metodos-de-clase.md), aplicadas al caso y sin explicar la teoría. Donde diga `[CLASE: tema]`, propón la frase a partir de la transcripción y deja en el pull request de qué clase sale, para que Jaime la confirme.

## Henry: contexto, verificación y slides

- [x] **H4. (Va primero) Buscar data de otra app de AI sin anuncios** para comparar: reseñas de Google Play de Gemini, Claude, Copilot u otra, que cubran de enero de 2025 a finales de 2026. Lo pidió el profesor y de esto depende M6. Lo que ya se revisó está al final de [data/revision.md](data/revision.md). (Henry: ninguna fuente revisada cubre todo el periodo. Ver `data/comparacion.md`.)
  - Entrega: `data/comparacion.md`. Tabla con: link, app, fechas que cubre, cuántas reseñas, licencia, si esa app tuvo anuncios y si sirve o no. Si ninguna sirve, dilo.
- [x] **H1. Buscar qué pasó en agosto de 2026.** Hay miles de reseñas de 1 estrella con frases repetidas entre el 3 y el 21 de agosto. ¿Alguna noticia, foro o publicación lo explica? Busca al menos 15 veces con palabras distintas. Si no aparece nada, eso también es un resultado: anota qué buscaste. (Henry: 27 búsquedas sobre la ola de agosto. Ver `research/agosto.md`.)
  - Entrega: `research/agosto.md`. Tabla con: qué dice, link, frase exacta de la página (menos de 15 palabras) y si explica las reseñas o no.
  - Terminada cuando: cada link se abrió 2 veces, la segunda solo para comprobar que la página dice eso.
- [x] **H2. Línea de tiempo de ChatGPT** entre enero de 2025 y diciembre de 2026: anuncios, precios, versiones nuevas, caídas y polémicas. Sirve para saber qué más pudo mover las reseñas. (Henry: 30 eventos y 24 meses de valoraciones. Ver `research/linea-de-tiempo.md`.)
  - Entrega: `research/linea-de-tiempo.md`. Entre 20 y 30 eventos, cada uno con fecha, link y frase exacta. Al final, los meses de `analisis/por-mes.csv` donde cambiaron las estrellas y qué eventos coinciden. Coincidir no es causar.
  - Terminada cuando: cada fecha se comprobó en la página original.
- [x] **H3. Cómo le fue a otras empresas que pusieron anuncios.** Entre 4 y 6 casos, como Netflix, Spotify, YouTube u otro chatbot de AI: qué hicieron, si los que pagan también los ven y qué pasó después. Sirve para que la recomendación a OpenAI tenga con qué compararse. (Henry: 4 empresas y 3 lecciones para Go. Ver `research/otras-empresas.md`.)
  - Entrega: `research/otras-empresas.md`. Tabla con: empresa, qué hizo, qué pasó, link y frase exacta (menos de 15 palabras). Al final, 3 lecciones para OpenAI y de qué caso sale cada una.
  - Terminada cuando: cada dato se comprobó en la página original y ninguno viene solo de un blog de marketing.
- [x] **H5. Repetir el análisis desde cero.** Escribe tu propio código a partir de `clasificacion/`, `data/clave.csv` y `analisis/plan-de-analisis.md`, sin mirar el de Mark. Después compara. _Necesita M5._ (Henry: resultados reproducidos con los datos del PR 11. Ver `analisis/repeticion.md`, `analisis/repeticion.py`.)
  - Entrega: `analisis/repeticion.py` y `analisis/repeticion.md`, con cada número lado a lado y si coincide.
- [ ] **H6. Revisar el reporte.** Cada número contra `analisis/resultados.md`, cada cita contra `research/fuentes.md`, y el formato APA 7. No cambies el texto. _Necesita N4._ (Henry: revisión del borrador. Falta el N4 definitivo y su maquetación. Ver `reporte/revision.md`.)
  - Entrega: `reporte/revision.md`. Lista de errores con la frase exacta, qué está mal y cómo quedaría.
- [x] **H7. Slides**, solo con números que estén en `analisis/`, y siguiendo [ESTILO.md](ESTILO.md) y [el feedback del profesor](reporte/feedback-profesor.md). **Empieza ya** con la estructura, los títulos, el problema, el método y agosto, que salen de `data/revision.md`. Los resultados se ponen cuando esté M5. (Henry: 10 diapositivas y 4 de apéndice con notas. Usa el PR 11. Ver `slides/presentacion.pptx`.)
  - Entrega: `slides/presentacion.pptx`, máximo 10 slides más el apéndice, con notas de lo que se dice en cada uno.
  - Terminada cuando: cada número tiene su fuente en las notas y se revisó cada slide como imagen para ver que nada se monte ni se corte.
- [x] **H8. Material para practicar.** 20 preguntas difíciles que haría el profesor con su respuesta corta, empezando por las de [PROYECTO.md](PROYECTO.md), y 1 hoja por persona con lo que le toca explicar. _Necesita M5._ (Henry: 20 preguntas y 4 hojas con reparto provisional. Ver `slides/preguntas.md`, `slides/hojas.md`.)
  - Entrega: `slides/preguntas.md` y `slides/hojas.md`

- [ ] **H9. (Va primero) ChatGPT contra Claude.** Claude es el competidor directo y Anthropic prometió que no va a tener anuncios, así que es la mejor comparación. El profesor la pidió y tiene que quedar hecha.
  - **Base principal:** [generative-ai-reviews-50k](https://huggingface.co/datasets/jahnavik186/generative-ai-reviews-50k), licencia CC BY-NC 4.0. Trae 10,000 reseñas de cada app. Las de **Claude** van del 13 de mayo de 2025 al 31 de marzo de 2026, con el 9 de febrero en el medio.
  - **Segunda comparación: Perplexity**, en la misma base, desde el 4 de octubre de 2025. Tuvo anuncios y los fue quitando a finales de 2025, así que se explica aparte. Comprueba eso con una fuente.
  - **Gemini no sirve** porque en esa base empieza el 25 de febrero de 2026. Copilot tampoco, porque tiene anuncios.
  - **Para ver qué pasó después de marzo**, prueba con las 2 bases de Claude de 2026 que ya encontraste en H4 (junio a julio, y octubre). Compara ChatGPT en esos mismos días. Va como prueba extra, porque son fuentes distintas.
  - **Confirma primero:** que sean de Google Play y cuántas reseñas de cada app quedan antes y después.
  - **Compara igual con igual:** mismas fechas, mismas palabras clave y misma regla de repetidas. Esa base solo trae reseñas de 10 palabras o más, así que a ChatGPT se le pone ese mismo mínimo. Usa nuestra data de ChatGPT, y la de esa base para ver si da parecido.
  - **Clasifica** las que mencionan anuncios con `research/esquema.md` y 2 AIs distintos. En Claude mucha gente puede celebrar que no hay anuncios o compararlo con ChatGPT: eso también es un resultado.
  - **Reporta** cuánto cambió cada app y la diferencia entre esos cambios, con intervalo de 95%. Repítelo sin el 28 de febrero al 18 de marzo, porque en esos días OpenAI tuvo otra polémica que también pudo mover las reseñas de las 2 apps. Si hay menos de 5 casos en alguna casilla, usa Fisher y dilo.
  - **Di los límites:** unas 7 semanas de "después" en la base principal, y usuarios distintos en cada app. Ayuda a comparar, no prueba la causa.
  - Entrega: `analisis/otra-app.md`, `analisis/otra-app.py`, 1 gráfico en `analisis/graficos/` y `data/comparacion.md` corregido.
  - Terminada cuando: hay un número para Claude y otro para ChatGPT en las mismas fechas. Si algo de esta base falla, resuélvelo con otra y explica por qué.
- [ ] **H10. Versión final de los slides**, hechos de nuevo desde cero con [slides/guia.md](slides/guia.md). Los números ya están bien. Cambian la historia, el diseño y las notas. Tienes libertad en el diseño mientras cumpla la guía. _Empieza ya. Lo de Claude se pone cuando esté H9._
  - Entrega: `slides/presentacion.pptx`, y `preguntas.md` y `hojas.md` ajustados a los slides nuevos.
  - Terminada cuando: pasa la lista completa del final de `slides/guia.md`.

## Jaime: dirección y revisión

- [x] Entregar el plan (Homework 12)
- [x] Pasar el feedback del profesor al repo
- [x] Contestar las 4 decisiones que pidió Mark en M3 (están en `DECISIONES.md`)
- [x] Primera revisión de la data, muestra, esquema de clasificación y plan de análisis
- [x] Encontrar la base para comparar con Claude
- [x] Repetir el análisis final para confirmar los números
- [x] Lista de métodos de la clase y guía de los slides
- [ ] **J1. Conexiones con la clase** en el reporte: confirmar o escribir cada `[CLASE: tema]`
- [ ] **J2. Edición final del reporte:** que suene a una sola persona, con intro, conclusión y APA
- [ ] **J3. Apertura y cierre de la presentación**, y el hilo entre las 4 partes

## Al final, los 4

- [ ] **Practicar.** Cada uno explica su parte y responde preguntas de las partes de los otros.
