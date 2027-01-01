# Plan de dieta y entrenamiento

Repositorio personal de dieta, deporte y sueño de Guillermo. Es público: aquí no van datos de salud más allá de los que ya están en `PERFIL.md`.

## Objetivo (desde el 29 de diciembre de 2026)
- **14 % de grasa a finales de marzo de 2027** (unos 79–80 kg), sin perder músculo.
- **Ritmo:** unos 0,75 kg por semana durante 12 semanas, del 4 de enero al 29 de marzo.
- **Entreno:** gimnasio lunes (pecho), martes, jueves y viernes (8:40, con Indi); pádel, 2 clases y 1 partido.
- **Después:** desde el 30 de marzo se sale del déficit, 200 kcal más al día cada semana hasta que el peso se quede quieto.
- El plan, con sus hitos y sus señales de freno: **[`RUTINA_SEMANAL.md`](RUTINA_SEMANAL.md)**.

*El plan original (octubre de 2026) era bajar de 91 a 81 kg en 8 semanas; de ahí vienen `MACROS_Y_CALORIAS.md` y las primeras semanas de menús.*

## Estructura del Repositorio

- **`PERFIL.md`**: Tus datos personales, intolerancias y alimentos permitidos/prohibidos.
- **`MACROS_Y_CALORIAS.md`**: Explicación del déficit calórico y reparto de macronutrientes.
- **`menus/`**: Menús detallados semana a semana.
- **`listas_compra/`**: Listas de la compra semanales para que no falte de nada.
- **`recetas/`**: Instrucciones detalladas para preparar las comidas.
  - **`recetas/recetas_videos_internet.md`**: comidas y cenas de otoño sacadas de vídeos de YouTube y recetas de internet (lentejas, pescado y marisco con gracia, cenas de Lara Ibarra), con cantidades para 2 personas y enlace a la fuente. Son la base de los menús de las semanas 3 a 10 (26 oct – 20 dic), con pescado y marisco distinto cada semana (pulpo, sepia, rape, calamares, dorada y lubina a la sal, salmón…).
  - **`recetas/fast_food_saludable.md`**: 6 recetas "fast food" saludables (burger crispy, Big Mac, tacos, fajitas, fingers y kebab) adaptadas a tus intolerancias, con macros aproximados. Son cenas habituales de los menús desde la semana 1.
  - **`recetas/recetas_robot_cecotec.md`**: recetas del robot Cecotec: 7 de su libro (lentejas con jamón, potaje de garbanzos, ternera a la jardinera, arroz con pollo, ternera escalfada, risotto con pollo y albóndigas) 2 cremas de su web (calabaza y zanahoria) y la sopa cremosa de pollo con huevo pochado, adaptadas a tus intolerancias y con los programas del robot. Entran en los menús desde la semana 4.
  - **`recetas/batch_cooking.md`**: el batch cooking de cada domingo (semanas 3 a 11), paso a paso con hora y fuego (desde la semana 8, en dos tandas, mediodía y cenas, y con como mucho 2 ollas y 1 sartén a la vez; el horno, la airfryer y la Mambo, en paralelo): qué va a la nevera, qué al congelador y los recordatorios de cada noche. El pescado se cocina siempre el día que se come.
- **`generador/`**: el programa que genera los menús, las listas, las recetas y el batch cooking de las semanas 3 a 11, la página del mes y los Google Docs para Indi. Cómo se usa, en `generador/README.md`.
- **`RUTINA_SEMANAL.md`**: tu rutina de comida, deporte y sueño para el 14 % de marzo: objetivo e hitos, el día en 100 puntos, las listas de «sí, no y con tope», la semana, el día hora a hora, las cuatro sesiones de gimnasio, los planes de colesterol e intestino, suplementos y analíticas. La genera `generador/gen_md.py` desde `generador/rutina.py`; es la pestaña «Rutina» de la página del mes.
- **`endocrino/`**: los 64 vídeos del endocrino (Dr. Borja Bandera), 61 del 29 de diciembre de 2026 y 3 del 1 de enero de 2027: una ficha por vídeo (`VIDEOS.md`) y la síntesis por temas con lo que se adopta, se adapta o se deja fuera (`SINTESIS.md`).
- **`veller/`**: los 21 vídeos del canal «Dr. Veller» (1 de enero de 2027), con el mismo esquema: fichas (`VIDEOS.md`), síntesis con lo que se adopta y lo que no (`SINTESIS.md`) y quién habla en el canal y con qué cautelas (`README.md`).
- **`TESTOSTERONA.md`**: los dos vídeos de testosterona de otros canales (1 de enero de 2027), con lo que se ha cogido de ellos: cuándo y cómo salir del déficit, cuándo hacer la analítica y los intervalos 4 × 4.
- **`PLAN_PERSONAL.md`**: tu parte del menú (el 60 %), los cazos de proteína y los suplementos de cada día. Es la pestaña «Tú».
- **`SEGUIMIENTO.md`**: la tabla de las 12 semanas, con el peso objetivo de cada lunes.
- **`SUPLEMENTACION.md`**: Recomendaciones opcionales para complementar tu dieta.
- **`GUIA_CERVEZA.md`**: Cómo integrar tus 3 cervezas semanales sin arruinar el progreso.
- **`TIPS_Y_HABITOS.md`**: lo de cada día para vivir más (colesterol, grasa, sueño, cocina, moverse y cabeza), con un consejo por plato. Sale también en la pestaña «Salud» de la página y en los eventos del calendario.
- **`Consejo.md`**: Archivo original con tus notas base.

## Reglas de oro

1. **Dormir 7 horas y media.** Es donde más margen hay, y con poco sueño lo que se pierde es músculo.
2. **Cuatro días de fuerza.** Nunca se cambia una sesión por más pádel.
3. **Lo del plan y nada más,** también el fin de semana: es donde se decide el 14 %.
4. **Las 3 cervezas,** con comida y repartidas entre viernes y sábado (`GUIA_CERVEZA.md`).
5. **Si saltan las señales de freno, una semana más suelta** y se sigue. Mejor llegar dos semanas tarde que llegar sin músculo.
