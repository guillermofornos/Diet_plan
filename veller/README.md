# El segundo canal: «Dr. Veller»

Guillermo pasó 21 vídeos del canal de YouTube [«Dr. Veller»](https://www.youtube.com/@DrVeller) el 1 de enero de 2027 para sumar lo que sirviera a la dieta, la página y los eventos. Aquí está qué dicen, qué se ha cogido y qué no. El primer canal, el del endocrino, está en [`endocrino/`](../endocrino/README.md).

| Documento | Qué es |
| :--- | :--- |
| [`SINTESIS.md`](SINTESIS.md) | Cada consejo, con su vídeo y su minuto, la decisión y cómo queda en el plan. Empieza por aquí |
| [`VIDEOS.md`](VIDEOS.md) | Las 21 fichas: qué defiende cada vídeo, qué se puede hacer y qué hay que leer con cautela |

Lo que se ha adoptado vive en el generador: las recetas (`generador/recetas_*.py`), los consejos (`generador/consejos.py`) y la rutina (`generador/rutina.py`, sección «Lo que suma el segundo canal»).

## Quién habla en el canal

Es un canal argentino de divulgación con unos 6,5 millones de suscriptores. En los vídeos, quien habla se presenta unas veces como nefrólogo, otras como cardiólogo y otras como nutricionista, así que pueden ser varias personas. **No he encontrado una fuente independiente que confirme quién es el Dr. Veller ni su titulación.** Por eso aquí no vale «lo dice el médico»: un consejo entra si se sostiene con estudios o si no tiene coste ni riesgo.

Los títulos prometen mucho más que los vídeos: «destapar las arterias», «matar al cáncer», «puede parar tu corazón». Dentro, el contenido suele ser más prudente.

## Cómo se ha hecho

1. Subtítulos automáticos de los 21 vídeos, leídos enteros. Las transcripciones no se guardan en el repositorio.
2. Una ficha por vídeo, con palabras propias y el minuto de cada punto.
3. Cruce con el test de intolerancias (`PERFIL.md`), el objetivo de marzo, el menú de cinco semanas y lo ya decidido.
4. Contraste con estudios de los puntos que cambian algo. Están en la tabla «Qué dicen los estudios» de la síntesis.

## Con qué criterio

- **El test manda** sobre cualquier recomendación.
- **Lo que decidiste tú no se toca:** las 3 cervezas, el 60 %, el desayuno solo los días de gimnasio, el ayuno de noche y la serie.
- **Cambios de comida pequeños y sin coste:** se aplican. **Suplementos nuevos y dosis:** solo como propuesta para tu médico.
- **Si los dos canales coinciden,** pesa más. Si se contradicen, manda el estudio.

## Límites

- Los subtítulos automáticos tienen errores; los números dudosos se han comprobado o no se han puesto.
- Buena parte de los estudios sobre alimentos son de observación: enseñan que dos cosas van juntas, no que una cause la otra.
- Ningún alimento de esta lista trata ni cura un cáncer, ni sustituye una medicación.
- No es consejo médico.

## Los vídeos, por temas

**Colesterol y arterias**

- [Cómo Bajar el Colesterol Alto sin Medicamentos](https://www.youtube.com/watch?v=75rfVTXeeJY) · 13 sep 2026
- [La forma MÁS RÁPIDA de bajar el colesterol de manera NATURAL y SIN PASTILLAS](https://www.youtube.com/watch?v=n-2rkycFjLw) · 19 nov 2026
- [La Mejor Bebida para Destapar las Arterias a Cualquier Edad - ¡Mata el colesterol!](https://www.youtube.com/watch?v=pxF5vr2UH7A) · 10 jun 2026
- [Este 'Alimento Saludable' Causa MÁS Infartos y Muertes que el Colesterol - Cardiólogo Explica](https://www.youtube.com/watch?v=d7drqKYmlR8) · 13 feb 2026

**Grasa, hígado y azúcar**

- [5 Cenas con Carbohidratos que Sí Ayudan al Hígado Graso](https://www.youtube.com/watch?v=XvafFTOKGOk) · 21 dic 2026
- [¡Dile Adiós a la Grasa Abdominal del Cortisol con este Secreto!](https://www.youtube.com/watch?v=oXQXUpMoPF8) · 5 oct 2026
- [Come Así el Arroz para NUNCA disparar la Glucosa ¡El Truco de tus Abuelos!](https://www.youtube.com/watch?v=L6m3pKudhoU) · 7 sep 2026
- [¡Por Favor! Haz este Ejercicio para bajar un 50% el Azucar en Sangre (Rapido y Facil)](https://www.youtube.com/watch?v=C0fIEiYo2MA) · 19 sep 2026
- [¡Mira lo que pasa al tomar leche deslactosada! (Glucosa, Acné y Diabetes)](https://www.youtube.com/watch?v=BEpwlLRiczw) · 25 may 2026

**Café y otras bebidas**

- [Parece Sano, Pero MAL PREPARADO Daña tus Vasos y Sube el Colesterol (Cardiólogo Advierte)](https://www.youtube.com/watch?v=wwS90cLBkJk) · 30 dic 2026
- [¡Agrega esto al café para proteger tu cerebro de la Demencia y recuperar tu memoria!](https://www.youtube.com/watch?v=6eWprww1dyE) · 19 ago 2026
- [Nefrólogo Revela: 5 Bebidas Naturales que Protegen tus riñones y Salvan de la Insuficiencia Renal](https://www.youtube.com/watch?v=IGWyrxmiuqU) · 28 ene 2026

**Comida, intestino y cáncer**

- [Oncólogos revelan cómo MATAR al Cáncer ANTES que crezca](https://www.youtube.com/watch?v=HoKQz96fBN8) · 1 dic 2026
- [ESTA Bacteria Intestinal Ayuda a Curar el Cáncer desde Adentro ¡COME ESTO para Potenciarla!](https://www.youtube.com/watch?v=WFZ6u6VYi_A) · 5 ago 2026
- [5 Peores Alimentos que Alimentan la Inflamación Silenciosa - Causan Cáncer, Infarto y Demencia](https://www.youtube.com/watch?v=MVU4uS77qNc) · 21 sep 2026
- [Conoce la Verdura que MATA el Colesterol y LIMPIA Coágulos de tus Vasos Sanguíneos ¡Sin remedios!](https://www.youtube.com/watch?v=d2b7ysfPt8k) · 28 ago 2026

**Suplementos y sueño**

- [Aceite de Pescado y Daño Cardíaco: Nuevos Estudios lo CAMBIAN todo](https://www.youtube.com/watch?v=JYV4ZWtaf3I) · 23 dic 2026
- [Ayuda a dormir, pero puede PARAR tu Corazón](https://www.youtube.com/watch?v=SpvjaIAPOEg) · 15 dic 2026
- [1 Cucharada para dormir rápido y profundo TODA la Noche - Mejora el sueño después de los 60](https://www.youtube.com/watch?v=7GlKizUU2Cw) · 2 nov 2026

**Hábitos y longevidad**

- [Cardiólogos advierten: Este Hábito matutino Previene Infartos, coágulos y ACV en Adultos Mayores](https://www.youtube.com/watch?v=tpr0OqT68Pc) · 21 oct 2026
- [Haz esto y tu cuerpo se comerá sus propias enfermedades](https://www.youtube.com/watch?v=6g2y671hj3E) · 28 jul 2026
