# Los vídeos del endocrino

El 29 de diciembre de 2026 Guillermo pasó 61 vídeos del canal del Dr. Borja Bandera (endocrino): 49 primero y 12 después. El encargo: revisarlos todos, documentarlos y sacar de ellos una rutina de comida, deporte y sueño para llegar al 14 % de grasa a finales de marzo.

El 1 de enero de 2027 pasó cuatro más al preguntar por el ayuno: dos ya estaban (ayuno de 2026 e hidratación) y dos son nuevos (ayuno de 2024 y freidora de aire). Para saber qué ayuno hacía él se buscó otro en su canal, el de su experiencia de 2019. Son 64 en total.

| Documento | Qué es |
| :--- | :--- |
| [`VIDEOS.md`](VIDEOS.md) | Los 64 vídeos, uno a uno: qué dice, lo accionable con el minuto enlazado y qué leer con cautela. |
| [`SINTESIS.md`](SINTESIS.md) | 239 consejos ordenados por temas, cada uno con su vídeo y su minuto y con lo que se ha hecho con él: adoptarlo, adaptarlo, dejarlo fuera o llevarlo al médico. |
| [`../RUTINA_SEMANAL.md`](../RUTINA_SEMANAL.md) | La rutina que sale de todo esto. Es la misma que la pestaña «Rutina» de la página del mes. |

## Cómo se ha hecho

1. **Transcripción.** Los subtítulos automáticos de YouTube de cada vídeo, bajados con `yt-dlp` (gratis; sin gastar créditos de vidIQ) y pasados a texto con marcas de minuto.
2. **Notas.** Una nota larga por vídeo: consejos con su minuto, dosis, alimentos, ejercicio, sueño, analíticas, lo que desaconseja, sus propias dudas y los patrocinios.
3. **Fichas.** Cada nota, condensada con palabras propias en la ficha de `VIDEOS.md`. Las notas largas y las transcripciones no están en el repositorio, que es público: son contenido del autor de los vídeos.
4. **Cruce.** Cada consejo, contra el test de intolerancias (`../PERFIL.md`), el objetivo, el horario de entrenos y el plan de comidas. El resultado está en `SINTESIS.md`.
5. **Rutina.** Lo adoptado y lo adaptado, en `generador/rutina.py`, de donde salen `RUTINA_SEMANAL.md` y la pestaña «Rutina».
6. **Segunda revisión (30 de diciembre).** Al condensar las transcripciones en notas y las notas en fichas se perdieron cosas. Se han vuelto a comparar los 61 vídeos con lo escrito y han salido 45 puntos que faltaban, estaban mal resumidos o no cuadraban con el menú. Cada uno se ha comprobado en su minuto y está corregido en las fichas, la síntesis y la rutina.

## Con qué criterio

- **Manda tu test y mandan tus decisiones.** Si el endocrino recomienda nueces, café o chucrut, se busca el equivalente que sí puedes tomar. Las 3 cervezas, el 60 % y el desayuno solo los días de gimnasio no se tocan.
- **Pesa más** lo que repite en varios vídeos, lo que tiene ensayos detrás y lo que mueve el objetivo de marzo. **Pesa menos** lo que sale de un estudio pequeño, lo que él mismo rebaja y lo que llega con un producto suyo o un código de descuento.
- **Nada de medicina a distancia.** Suplementos nuevos, cambios de dosis y medicamentos van como propuestas para el médico.
- **Lo que es mío va marcado como mío:** el ritmo de pérdida, el reparto de ejercicios por día y los pesos de las listas (sección 18 de la síntesis).

## Límites

- Los subtítulos automáticos fallan en nombres propios y en algunas cifras. Donde pasa, la ficha lo dice («no queda claro en los subtítulos»).
- Varios títulos prometen más de lo que el vídeo da. Está avisado en cada ficha.
- El canal tiene intereses comerciales (marca propia de suplementos, códigos de afiliado, patrocinios): sección 16 de la síntesis.
- Son vídeos de divulgación. No sustituyen a una consulta.

## Los vídeos, por temas

| Tema | Vídeos |
| :--- | ---: |
| Colesterol, arterias e hígado | 3 |
| Intestino | 4 |
| Perder grasa y metabolismo | 7 |
| Desayuno, ayuno y autofagia | 6 |
| Entrenamiento y movimiento | 6 |
| Suplementos | 8 |
| Sueño, estrés y cabeza | 12 |
| Hormonas y salud sexual | 5 |
| Piel y colágeno | 7 |
| Riñón, cáncer e ictus | 5 |
| En la cocina | 1 |
| **Total** | **64** |
