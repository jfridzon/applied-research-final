# Tareas

El reparto es una propuesta de Jaime y puede cambiar. Cada tarea dice qué se entrega y cómo saber que está terminada.

Al terminar: `- [x] tarea (Nombre: 1 línea de qué quedó y dónde)`

## Todos

- [ ] **T0. Entender el proyecto.** Tu AI te explica [PROYECTO.md](PROYECTO.md). Después le dices a Jaime por WhatsApp si te gusta el tema o si prefieres otro. No hace falta subir nada.

## Mark: data y análisis

- [ ] **M1. Volver a correr el código.** Sigue `data/README.md`, corre `analisis/piloto.py` y confirma que te da los mismos números de `data/revision.md`. Busca errores en el código, sobre todo en cómo se detectan las reseñas repetidas.
  - Entrega: `analisis/verificacion.md`, con qué coincidió, qué no y qué cambiarías.
- [ ] **M2. Clasificar las primeras 100 reseñas** (id 1 a 100) con [research/esquema.md](research/esquema.md), sin hablar con Nessim ni ver su archivo.
  - Entrega: `analisis/clasificacion/mark.csv`
- [ ] **M3. Medir cuánto coinciden Mark y Nessim** en esas 100, con Cohen's kappa para cada código. Si alguno da menos de .70, digan qué definición hay que arreglar. _Necesita M2 y N2._
  - Entrega: `analisis/kappa.md` y el código.
- [ ] **M4. Clasificar** de la 101 a la 375. _Cuando Jaime apruebe M3._
  - Entrega: se agregan a `analisis/clasificacion/mark.csv`
- [ ] **M5. Análisis final** según [analisis/plan-de-analisis.md](analisis/plan-de-analisis.md). _Necesita la clasificación._
  - Entrega: código, `analisis/resultados.md` y los gráficos en `analisis/graficos/`

## Nessim: fuentes y reporte

- [ ] **N1. Leer completos los artículos** de [research/fuentes.md](research/fuentes.md). Hasta ahora solo se usó el resumen de cada uno. Confirma que lo que decimos es cierto y busca 2 o 3 más, revisados por expertos, sobre anuncios en apps o en AI.
  - Entrega: `research/fuentes.md` actualizado, con la página de donde sale cada dato.
- [ ] **N2. Clasificar las primeras 100 reseñas** (id 1 a 100), sin hablar con Mark ni ver su archivo.
  - Entrega: `analisis/clasificacion/nessim.csv`
- [ ] **N3. Clasificar** de la 376 a la 650. _Cuando Jaime apruebe M3._
  - Entrega: se agregan a `analisis/clasificacion/nessim.csv`
- [ ] **N4. Borrador del reporte final** en inglés, siguiendo [ESTILO.md](ESTILO.md) y el feedback del profesor. _Necesita M5._
  - Entrega: `reporte/reporte-borrador.md`

## Henry: clasificación, preguntas y slides

- [ ] **H1. Buscar qué pasó en agosto de 2026.** Hay miles de reseñas de 1 estrella con frases repetidas entre el 3 y el 21 de agosto. ¿Alguna noticia, foro o publicación lo explica? Si no encuentras nada, eso también es un resultado: di dónde buscaste.
  - Entrega: `research/agosto.md`, con links.
- [ ] **H2. Línea de tiempo de ChatGPT** entre enero de 2025 y diciembre de 2026: anuncios, precios, versiones nuevas y polémicas. Sirve para saber qué más pudo mover las reseñas.
  - Entrega: `research/linea-de-tiempo.md`. Cada evento con su link.
- [ ] **H3. Clasificar** de la 651 a la 951. _Cuando Jaime apruebe M3._
  - Entrega: `analisis/clasificacion/henry.csv`
- [ ] **H4. 20 preguntas difíciles** que haría el profesor, con una respuesta corta cada una. Empieza por las de [PROYECTO.md](PROYECTO.md).
  - Entrega: `slides/preguntas.md`
- [ ] **H5. Primera versión de los slides**, según la parte de slides de [ESTILO.md](ESTILO.md). _Necesita M5._
  - Entrega: `slides/`

## Jaime: dirección y revisión

- [ ] Confirmar el tema con el grupo
- [ ] Revisar y entregar el plan (Homework 12)
- [ ] Pasar el feedback del profesor a `DECISIONES.md`
- [ ] Aprobar cada pull request
- [ ] Revisión final del reporte y los slides

## Al final, los 4

- [ ] **Practicar.** Cada uno explica su parte y responde preguntas de las partes de los otros.
