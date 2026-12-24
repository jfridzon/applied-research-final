# El proyecto, explicado fácil

## La historia

ChatGPT no tenía anuncios y mucha gente lo decía como algo bueno en sus reseñas. El 9 de febrero de 2026 empezó a mostrarlos en Estados Unidos, en el plan gratis y en Go, que cuesta $8 al mes. Después llegaron a más países.

OpenAI necesita esa plata, pero le está quitando a la gente algo que le gustaba. Y en Go hay personas que pagan y aun así ven anuncios.

## La pregunta

¿Los usuarios empezaron a quejarse de los anuncios, y OpenAI puede confiar en sus reseñas para saberlo?

## A quién le sirve y para qué

Al equipo de producto de OpenAI, que tiene que decidir si deja los anuncios en un plan pago.

| Si encontramos que... | OpenAI debería... |
|---|---|
| Se queja sobre todo gente que paga | Quitar los anuncios de Go primero |
| Se quejan todos por igual | Cambiar cómo se muestran |
| Casi nadie se queja de verdad | Seguir, y vigilar si cambia |

## Qué queremos probar

- **H1:** después de los anuncios, una parte más grande de las reseñas de 1 y 2 estrellas se queja de los anuncios.
- **H2:** de las reseñas que mencionan anuncios, una parte más pequeña es para celebrar que no hay.
- **RQ1:** ¿qué tan distinta sale la conclusión si nadie quita las reseñas repetidas?

## Cómo lo hacemos

1. Bajar las reseñas y limpiar la data. **Listo.**
2. Clasificar 951 reseñas sin ver la fecha ni las estrellas. 651 se leen a mano, y un AI clasifica todas para comparar.
3. Comparar antes y después con chi-square.
4. Repetirlo con y sin las reseñas repetidas.
5. Escribir el reporte y armar la presentación.

## Por qué es bueno

- **Es algo que casi nadie sabe:** hay una ola de reseñas que parecen falsas en agosto, y sin limpiarla la conclusión cambia por completo.
- **Sirve para una entrevista:** "Analicé más de 1 millón de reseñas para ver cómo reaccionaron los usuarios a los anuncios de ChatGPT, y encontré que un mes entero de reseñas parecía falso."
- **Usa lo que vimos en clase:** investigación en redes, coding, chi-square, sesgos, variables que confunden y ética.

## Lo que NO podemos decir

- Que los anuncios **causaron** algo. No hay grupo de control.
- Que esto es lo que piensan **todos** los usuarios. Solo son los de Android que escriben reseñas.
- Que las reseñas de agosto **son falsas**. Decimos que parecen hechas con una plantilla.
- **Por qué** la gente se siente así. Una reseña dice de qué se queja, no el motivo de fondo.

## Preguntas que el profesor podría hacer

- ¿Cómo sabes que fue por los anuncios y no por otra cosa?
- ¿Por qué quitaste reseñas? ¿No estás escogiendo la data que te conviene?
- Si la diferencia es significativa pero tan pequeña, ¿importa?
- ¿A quién representan estas reseñas?
- ¿Cómo se pusieron de acuerdo al clasificar?
- Es público, ¿pero está bien usar lo que escribió la gente?
