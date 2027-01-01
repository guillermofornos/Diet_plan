# Generador de los menús (semanas 3 a 10)

Programa en Python que genera, a partir de las recetas y del plan semanal, todo lo de las semanas 3 a 10 (26 oct – 20 dic):

- los menús (`menus/semana_03..10.md`) y las listas de la compra (`listas_compra/lista_semana_03..10.md`);
- `recetas/recetas_videos_internet.md`, `recetas/recetas_robot_cecotec.md` y `recetas/batch_cooking.md`;
- la página del mes (el artifact que ve Indi en el móvil);
- el HTML de los Google Docs de cada semana (lista de la compra, y menú con las recetas).

No edites a mano esos ficheros del repositorio: cambia el generador y vuelve a generarlos.

## Cómo se usa

Desde esta carpeta:

```bash
python3 plan.py          # kcal y proteína de cada día, y la comprobación de pescados
python3 gen_md.py        # escribe los .md del repositorio
python3 gen_page.py      # página del mes en salida/menu_mes.html (semanas de PAGINA, en gen_page.py)
python3 gen_docs.py 5    # HTML de los Google Docs de la semana 5 en salida/docs/
```

`salida/` no se sube al repositorio.

## Dónde está cada cosa

- `recetas_*.py`: las recetas, con las cantidades **por persona** (`{n}` y `{n|singular|plural}` se multiplican por 2 al escribirlas).
- `nutri.py`: tabla nutricional (por 100 g). `shop.py`: cómo sale cada ingrediente en la lista de la compra, y lo fijo de cada semana que no sale de ninguna receta (`FIJOS`: el café descafeinado de tueste natural y los filtros de papel).
- `plan.py`: qué se come cada día (`SEMANAS`: hasta la 8, escritas a mano; desde la 9, sacadas de `CICLO`), los cambios respecto a cada fuente (`CAMBIOS`) y las notas de la compra (`NOTA_COMPRA`).
- `batch.py`: el batch cooking de cada domingo y los recordatorios de cada noche (hasta la semana 8, uno por semana; desde la 9, uno por semana del ciclo, con las fechas puestas al generar).
- `consejos.py`: los consejos de salud por objetivo, por plato y por momento del día. Alimenta la pestaña «Salud», los tres de cada día, la línea verde de cada plato, `TIPS_Y_HABITOS.md` y la primera línea de los eventos del calendario. Todo plato del ciclo tiene que tener el suyo (`comprobar`).
- `plantilla.html`: la página del mes.

## Normas del plan

- Las recetas son para 2 personas: los dos coméis lo mismo.
- Días de entreno, unas 1950 kcal; días de descanso, unas 1600 (±120 kcal).
- Nunca pollo en la comida y en la cena del mismo día.
- Ni atún (tampoco bonito) ni calabacín. Merluza siempre rebozada. Solomillos de pollo en vez de contramuslos.
- El pescado y el marisco se cocinan el día que se comen; en el batch solo se deja la base o la salsa.
- Nunca merluza y bacalao en la misma semana, y entre una y otra, al menos una semana sin ninguna de las dos.
- Nunca el mismo pescado o marisco dos semanas seguidas, ni la misma comida o cena dos semanas seguidas (desde la semana 6).
- Desde la semana 8 (norma del 28 de noviembre, cuando salieron lentejas tres semanas seguidas con recetas distintas), tampoco otro plato del mismo tipo: entre unas lentejas y las siguientes, sean de la receta que sean, una semana de por medio, y lo mismo con los garbanzos y con los guisos de ternera (estofado, carne guisada o jardinera). Los tipos están en `FAMILIAS` (`plan.py`): si dos platos te parecen el mismo, se añaden ahí.
- **Ciclo de 5 semanas** (28 de noviembre): desde la semana 9 (lunes 7 de diciembre) el menú son 5 semanas que se repiten (`CICLO` en `plan.py`; los batches, en `CICLO_BATCH` de `batch.py`). Las normas de no repetir valen también de la semana 5 a la 1 (`comprobar_ciclo`). Para generar más semanas, se sube `ULTIMA_SEMANA`: la 14 vuelve a ser la 1 del ciclo. Los festivos y los cumpleaños (`FESTIVOS`) dejan libre una comida o una cena, y lo de ese plato desaparece solo del batch, de los avisos y de la compra. Una semana partida (`PARTIDAS`, 30 de diciembre) es la que no puede cocinarse entera el domingo: cambia días de sitio, deja fuera de las tandas lo que se cocina entre semana y pone sus propios avisos (la 14, del 11 al 17 de enero).
- Como mucho 2 platos con pollo a la semana, contando comidas y cenas y cualquier plato que lo lleve, también sopas, cremas y arroces (`comprobar_pollo`, desde la semana 9).
- **Normas por defecto** (28 de noviembre): si un día no llega a `UMBRAL_PROTEINA` (120 g de proteína por persona, lo que pone cada día del menú), la merienda de los dos es un batido de proteínas (`ME_BE` o `ME_BD`, lo pone `con_batido` en `plan.py`); para Guillermo, aparte de sus cazos de siempre. Si falta una receta de cena, la cena es avena con leche y cacao (`CENAC`). Si Guillermo pasa una receta que ya está, se le dice y se trata como favorita: tan a menudo como dejen las normas.
- **Avena de cena los días de carne** (27 de diciembre): el día que la comida lleva pollo o carne de ternera o de cerdo, la cena es la avena con leche y cacao (`CENAC`); lo vigila `comprobar_avena` desde la semana 12 (28 de diciembre). Cuenta la carne como tal, entera o picada (`CARNE` en `plan.py`); el jamón de las lentejas, no. Las cenas fuera o libres no cambian. La avena no cuenta para «no repetir» (`REPETIBLES`) y su aviso de cada día sale solo (`_batch_ciclo`). Cuando se puso quedaban 15 cenas en casa por vuelta para sus 11 recetas de cena y la ensalada de huevo semanal (desde el 4 de enero son 13): sale su sopa cremosa de pollo (`SOPA`, en `PROPIAS_FUERA`), de la misma familia que su sopa casera, y salen las cenas que no eran suyas (crema de verduras, pizza de avena, tortilla, sándwiches). Las semanas 9 a 11, ya pasadas, se quedan como fueron (`CICLO_ANTES`, y sus batches en `batch_antes.py`).
- **Brócoli, arándanos y menos jamón** (1 de enero de 2027): brócoli con mostaza en dos comidas de cada semana del ciclo (`CON_BROCOLI` en `plan.py`; lo vigila `comprobar_brocoli`), 80 g de arándanos y canela de Ceilán en la avena de la cena y la mitad de jamón en lentejas y en las dos cremas. El arroz suelto, en unas 10 partes de agua y escurrido. El motivo de cada cambio, en `veller/SINTESIS.md`. Desde ese día, `gen_md.py` no reescribe los menús ni las listas de las semanas ya pasadas.
- **Kebab de tofu los viernes** (1 de enero de 2027): su receta (`TOFUTOR`) va los viernes a mediodía desde la semana 13, porque esa noche cenan fuera (`VIERNES` en `plan.py`). Sustituye al arroz tres delicias con tofu (`ARR3D`) y al solomillo al piquillo (`SOLPIQ`), que no eran suyos y salen del ciclo. Está en `REPETIBLES`: puede repetir de una semana a otra. El viernes de la semana 4 hay magro en salsa, porque el martes ya va su kebab de pollo, con el mismo adobo y la misma salsa (`PARECIDOS`). El tofu se hornea en el batch y se congela.
- **Pescado de horno, los lunes** (1 de enero de 2027): lubina y dorada a la sal, salmón en papillote y lenguado o gallos (`PESCADO_HORNO`), el lunes a mediodía desde la semana 13 (`DIAS_FIJOS_SEMANA`; lo vigila `comprobar_dias_fijos`). Se compra el sábado: dos días en la parte más fría de la nevera, como mucho, o congelado y a la nevera el domingo por la noche.
- **Yogur con la avena** (1 de enero de 2027): las noches de avena de los días de gimnasio (lunes, martes y jueves), un yogur +Proteínas natural, neutro, para cada uno (`con_yogur` en `plan.py`). No está en la receta de la avena, sino en el total del día (`YOGUR` en `yo.py`) y en la lista de la compra, que lo pone en packs de 4 (`packs4` en `shop.py`).
- **29 de diciembre:** Guillermo no quiso la ensaladilla de pasta (`PASTAF`) ni el fish & chips (`FISHCHIPS`). En vez del fish & chips, lenguado o gallos al horno (`LENG`, una receta para los dos: se compra el que haya). En vez de la ensaladilla eligió platos con carne, sabiendo que esos días la cena pasa a ser la avena: solomillos a la barbacoa (`BBQ`, martes de la semana 3) y gratinado de pollo al curry (`CURRY`, lunes de la semana 5). Con eso salen del ciclo dos cenas suyas, la Big Mac Fit (`FF2`, que sigue como opción del sábado) y la sopa casera (`SOPAV`), apuntadas en `PROPIAS_FUERA`; quedan 13 cenas en casa por vuelta (8 suyas y la ensalada de huevo semanal).
- La pasta boloñesa con carne picada (`BOLO`, pedida el 28 de noviembre «al menos cada par de semanas») y el estofado van 2 veces en cada vuelta (`FRECUENCIA_CICLO`): con 5 semanas, cada 2 o 3 semanas. Su ternera al miso (`MISO`) y sus carrilleras (`CARRI`, 3 de diciembre: de ternera y sin Pedro Ximénez) van en la Le Creuset a fuego mínimo, como el estofado: nunca dos de los tres la misma semana (`LE_CREUSET` en `plan.py`). No son de la familia de los guisos de ternera: con el estofado dos veces por vuelta, no cabría ninguno más.
- En cada vuelta del ciclo (antes, cada mes): salmón 2 semanas, una dorada a la sal y una lubina a la sal, sin quitar guisos ni marmitakos para meterlos, y el arroz meloso con secreto ibérico en la Le Creuset.
- Ningún plato, ni otro del mismo tipo, se repite dentro de la misma semana: las lentejas, un solo día (desde la semana 7).
- Cenas ligeras (desde la semana 8): cremas, sándwiches, tortilla o tomates rellenos. Kebab, fajitas, tacos, pizza o hamburguesa, el día que la comida es de legumbre (o, como mucho, una vez suelta a la semana). El pescado, nunca de cena: a mediodía y hecho en el momento. Desde la semana 13, el que va al horno, los lunes, y el resto, el fin de semana.
- Las recetas que pasa Guillermo (`PROPIAS` en `plan.py`) se apuntan como suyas y tienen prioridad sobre las demás: todas entran en el ciclo (las que no, en `PROPIAS_FUERA`, con el motivo) y, para hacer sitio a un plato o resolver un choque de normas, sale uno que no sea suyo. Las comidas de `recetas_ciclo.py` las buscó Claude para llegar a 2 platos de pollo por semana: no son suyas.
- Cada semana, una cena es la ensalada cremosa de huevo y gambas (25 de noviembre; `SEMANALES` en `plan.py`): no cuenta en la norma de no repetir ni en la rotación de pescado.
- Los meses se cuentan en bloques de 4 semanas desde la 8 (30 de noviembre).
- Guillermo come el 60 % de la comida y la cena (Indi, el 40 %) y desayuna solo los días de gimnasio. Su plan (kcal por tipo de día, proteína y suplementos) está en `yo.py`, sale en la pestaña «Tú» de la página y en `PLAN_PERSONAL.md`.
- **Lo que aprobó el 1 de enero a partir de dos vídeos de testosterona** (`TESTOSTERONA.md`): salida del déficit desde el 30 de marzo, analítica un jueves a primera hora (ahora y en junio) e intervalos 4 × 4 los jueves desde abril. Está en `rutina.py`.
- Su rutina de comida, deporte y sueño (objetivo del 14 % en marzo, listas de «sí, no y con tope», semana, horario, gimnasio, planes de colesterol e intestino) está en `rutina.py`: sale en la pestaña «Rutina» de la página y en `RUTINA_SEMANAL.md` (lo escribe `gen_md.py`). Viene de los 64 vídeos del endocrino documentados en `endocrino/`; cada bloque cita sus vídeos con `_f(...)` y los nombres cortos de `VID`. En la pestaña del menú, cada día sale ya marcado con el entreno de su semana tipo (`ACT_DEF` en `plantilla.html`).
- Nada de pavo, ni en comidas ni en cenas, y los guisantes con jamón no cuentan como plato principal.
- El estofado de ternera (tu receta del 22 de noviembre) es el guiso de carne habitual: dos veces en cada vuelta del ciclo (semanas 1 y 4), a fuego suave en la Le Creuset (nunca en la olla a presión).
- `python3 plan.py` comprueba las normas de pescado, de repetición, de pollo y del ciclo, y las de los fuegos del batch (`comprobar_fuegos` en `batch.py`).
- Comidas de lunes a viernes en táper, hechas el domingo, con un solo robot (la Mambo de Cecotec). En los fuegos, como mucho 2 ollas y 1 sartén a la vez (en los pasos, fuegos 1 y 2 para las ollas y 3 para la sartén); el horno y la airfryer, en paralelo.
