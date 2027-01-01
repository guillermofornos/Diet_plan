"""Rutina semanal de Guillermo: comida, deporte y sueño (29 de diciembre de 2026; el 30: el horario de todo el año —estudio, desayuno,
Duolingo y gimnasio a las 8:40—, el pádel en su sitio, los días de Vigo y los 45 puntos de los vídeos que faltaban; el 1 de enero
de 2027, lo que suman los 21 vídeos del canal «Dr. Veller»: `veller/SINTESIS.md` y `veller/VIDEOS.md`; y, el mismo día, tres mejoras que
aprobó Guillermo a partir de dos vídeos de testosterona: `TESTOSTERONA.md`).

Sale de los vídeos del Dr. Borja Bandera (endocrino) que pasó Guillermo (49, 12 y 2 más, y uno buscado aparte: 64), cruzados con su test de intolerancias
(`PERFIL.md`), su objetivo y su plan (`yo.py`). Qué dice cada vídeo y por qué se adopta, se adapta o se deja fuera
cada consejo: `endocrino/SINTESIS.md` y `endocrino/VIDEOS.md`.

De aquí salen la pestaña «Rutina» de la página (`gen_page.py`) y `RUTINA_SEMANAL.md` (`gen_md.py`).
Los suplementos nuevos y los cambios de dosis van siempre como propuesta para hablar con su médico.
"""

YT = "https://www.youtube.com/watch?v="
REPO = "https://github.com/guillermofornos/Diet_plan/blob/main/"

# Nombre corto de cada vídeo, para citar la fuente de cada bloque
VID = {
    "6vy9dPQYcFY": "colesterol", "O9f8i9H5gzE": "placa en las arterias", "DJ0wgkmRISQ": "hígado graso",
    "3yznvI3c7jI": "gases y heces sueltas", "IU47_6mH41E": "daño digestivo", "SR0BMLd87QI": "intestino y ansiedad",
    "Xz-X4rd_Tf4": "granada", "tNwmrucgCVI": "engordar después de los 40", "SnBzC_kcT60": "déficit invisible",
    "ok7-K5p1TDQ": "10 mitos de la grasa", "P04Ilq92aDw": "grasa abdominal", "DNps3U9TiW4": "7 expertos en obesidad",
    "jC5NM4e1Tqg": "composición corporal", "rIlxckCluXc": "desayuno", "iEbWjTQ_O4M": "ayuno", "y7_qy76qVms": "autofagia",
    "r_qn1LmtffY": "entrenar después de los 40", "i24pOqZbVUw": "10.000 pasos", "74Sl_6IlrZ4": "escaleras",
    "ySjrRfwl0OY": "mazas y abdomen", "zC2xCZGkUIg": "baños fríos", "ONelPVEtN3Q": "creatina, 7 errores",
    "ezacmHvuA8A": "creatina y cáncer", "ZgrIGtvLlS8": "bicarbonato", "ETc5vvAw81w": "café y L-teanina",
    "HNMkm9C0L8A": "vitamina D baja", "Q_wJBSxAdsE": "cuánta vitamina D", "qQOrg0dJBRE": "vitamina D y corazón",
    "7G4mIWffilw": "vitamina B12", "P72Vxlxyzqw": "dormir 2 horas menos", "OPQvgJTS_Ik": "dormir mal",
    "Jnuc7E_xCvU": "12 terapias contra el estrés", "gJbuSRykwmk": "estrés y envejecimiento", "LtIIEj2nYC4": "hidratación y cortisol",
    "1kJdJtgsaSQ": "cansancio", "R0ScFPgLf8U": "7 hábitos cognitivos", "lanLeBjaF8w": "capacidad lectora",
    "k2kqQztfZpQ": "biohacker estresado", "wMIlL824Ses": "hormonas después de los 35", "snF12SavhDk": "tadalafilo",
    "o-pKuh8To8Q": "erección", "dhnYDJ4Vz8g": "salud testicular", "HuqlaRRQgGs": "colágeno", "ffUFhue4VGk": "piel flácida",
    "oHdxRoq3lws": "verano y piel", "tWgnsWTPurg": "melatonina y piel", "JIbl3pQpHgI": "riñón", "qpRLnXQ4G90": "cáncer",
    "l_mCZ4oQvYA": "ictus",
    # Los 12 del segundo envío
    "sQWhdpdV5YQ": "grasa visceral", "8ESeboDxslc": "alimentos y cáncer", "gQ687j1SB_8": "hábitos antiestrés",
    "35YX6Pq8e6Y": "escudo antiedad", "e_hP7lkrag8": "memoria", "d76BQs2VT9w": "lavar la piel",
    "mvyv6DBLqDk": "nutrientes para la piel", "5ZT418KIGcA": "prevenir el ictus", "H_cKhSQg1mQ": "activos orales para la piel",
    "ClUrWefSs6c": "sus 5 errores", "WCp7vPK7nDI": "libido", "DTSOMB-PqOo": "kiwi y sueño",
    # 1 de enero de 2027: dos que pasó al preguntar por el ayuno y uno buscado aparte (el de su experiencia)
    "28o-5mfDP2s": "freidora de aire", "5kU6iqg-ZOQ": "ayuno y corazón (2024)", "tnLqDx9Cd18": "su experiencia con el ayuno (2019)",
    # 1 de enero de 2027: los 21 del canal «Dr. Veller»
    "75rfVTXeeJY": "colesterol sin medicamentos", "n-2rkycFjLw": "bajar el colesterol", "pxF5vr2UH7A": "ajo con limón", "d7drqKYmlR8": "falsos sanos",
    "XvafFTOKGOk": "cenas con hidratos", "oXQXUpMoPF8": "grasa abdominal, 7 hábitos", "L6m3pKudhoU": "cómo comer el arroz", "C0fIEiYo2MA": "talones y azúcar",
    "BEpwlLRiczw": "leche sin lactosa", "wwS90cLBkJk": "café y colesterol", "6eWprww1dyE": "café y memoria", "IGWyrxmiuqU": "5 bebidas y riñón",
    "HoKQz96fBN8": "5 alimentos y cáncer", "WFZ6u6VYi_A": "Akkermansia", "MVU4uS77qNc": "inflamación", "d2b7ysfPt8k": "10 verduras",
    "JYV4ZWtaf3I": "omega 3 y arritmia", "SpvjaIAPOEg": "magnesio", "7GlKizUU2Cw": "glicina", "tpr0OqT68Pc": "7 hábitos de la mañana", "6g2y671hj3E": "autofagia (2026)",
    # 1 de enero de 2027: dos de otros canales, sobre testosterona (TESTOSTERONA.md)
    "xPzPz4cc7OA": "testosterona paso a paso", "amKp_yhOzDM": "testosterona a los 62",
}


def _f(*ids):
    return [(VID[i], YT + i) for i in ids]


def rutina():
    return dict(
        titulo="Tu rutina semanal",
        eyebrow="14 % de grasa en marzo · comida, deporte y sueño",
        intro=[
            "Sale de 64 vídeos del Dr. Borja Bandera: los 61 que me pasaste en diciembre, 2 más del 1 de enero y el de su experiencia con el ayuno, que he buscado yo. Están cruzados con tu test de intolerancias, tu plan de comidas y lo que marca tu Google Health de cada semana. El 30 de diciembre los he vuelto a contrastar con las transcripciones completas: 45 puntos faltaban o estaban mal resumidos, y ya están dentro. Lo que es tuyo no cambia: el menú, el 60 %, las 3 cervezas y el desayuno solo los días de gimnasio.",
            "El 1 de enero he sumado los 21 vídeos del canal «Dr. Veller». Coinciden con el endocrino en casi todo lo importante y añaden detalles de cocina y dos hábitos: están juntos en «Lo que suma el segundo canal» y repartidos por el horario, las recetas y los eventos.",
            "Y tres cambios que aprobaste ese mismo día, a partir de dos vídeos sobre testosterona de otros canales: desde el 30 de marzo se sale del déficit poco a poco, la analítica se hace un jueves a primera hora (ahora y en junio) y, desde abril, la cinta de los jueves pasa a ser intervalos 4 × 4.",
            "Gimnasio: lunes, pecho por tu cuenta; martes, jueves y viernes a las 8:40 con Indi, sin pecho. Pádel: clase el viernes a las 13:30 y el sábado a las 10:00 con Indi, y el partido, el domingo. Te levantas a las 7:00 (el miércoles, a las 8:30) y la mañana va siempre igual: estudio, desayuno, Duolingo y gimnasio. La comida, de 13:00 a 14:00. De 16:45 a 17:30, el segundo bloque de estudio, y ahí se acaba la jornada: 25 minutos de casa y 45 de lectura. Por la noche, 15 minutos para dejar listo el día siguiente y una serie de 22:00 a 23:00. He supuesto que el lunes entrenas a la misma hora que los demás días. Si no es así, dímelo y lo muevo.",
            "Los suplementos nuevos y cualquier cambio de dosis son propuestas para hablar con tu médico. Los vídeos son divulgación, no una consulta.",
        ],
        objetivo=dict(
            cifras=[("Objetivo", "14 % de grasa"), ("Fecha", "29 de marzo"), ("Ritmo", "0,7–0,8 kg/semana"), ("Peso final", "≈79,5 kg")],
            texto=[
                "Del 23,1 % al 14 % son unos 9 kg de grasa sin perder músculo. En las 12 semanas que van del 4 de enero al 29 de marzo, eso es 0,75 kg por semana: casi el doble que el plan anterior y el tope de lo que se puede perder conservando el músculo. Para el 1 de marzo haría falta 1 kg por semana, y ahí lo que se va es músculo: no lo planteo.",
                "El invitado de composición corporal del propio canal da 1–2 kg de grasa al mes como ritmo razonable, y el endocrino pide no comer muy por debajo de lo que gastas durante mucho tiempo. Vas a ir más deprisa que eso a propósito, durante 12 semanas y con red: proteína alta, 4 días de fuerza, sueño y las señales de freno de abajo.",
                "Los pesos de la tabla salen de tu último dato (88,7 kg el 23 de noviembre). Pésate el lunes 4 en ayunas: si sales con otro peso, suma o resta la diferencia a toda la columna.",
                "El déficit se encoge solo: el cuerpo compensa de media un 28 % de lo que gastas entrenando (de 300 kcal quedan unas 216) y, cuanto menos pesas, menos gastas. Si acabas marzo cerca de 80 kg, vas bien: no es motivo para añadir cinta.",
                "Desde el 30 de marzo la comida se sube poco a poco: 200 kcal más al día cada semana, hasta que el peso se quede quieto. Está en «Desde el 30 de marzo: salir del déficit». Un invitado suyo lo resume así: hacer las cosas bien el 80 % del tiempo es para una temporada con un objetivo grande, como esta; el resto del año basta con el 70 %.",
            ],
            hitos=[("4 ene", "88,7 kg", "23 %"), ("18 ene", "87,2 kg", "21,7 %"), ("1 feb", "85,6 kg", "20,2 %"), ("15 feb", "84,1 kg", "18,8 %"),
                   ("1 mar", "82,6 kg", "17,3 %"), ("15 mar", "81,0 kg", "15,6 %"), ("29 mar", "79,5 kg", "14 %")],
            palancas_h="De dónde sale el déficit que falta",
            palancas=[
                "Fin de semana dentro del plan: en las cenas fuera, proteína con verdura, sin pan, sin fritos y sin postre, y 3 cervezas en total. Es la fuga más grande: vale unas 150–200 kcal al día de media.",
                "Pasos: de tu media de diciembre a 10.000 al día, con movimiento en 8 de las 9 horas de trabajo. Unas 100 kcal al día.",
                "El cuarto día de fuerza (el pecho del lunes) y 25 minutos de cinta con cuesta al acabar el gimnasio martes y jueves. Unas 75 kcal al día de media. Con los pasos suman 175 sobre el papel y unas 125 de verdad, por esa compensación del 28 %.",
                "Dormir 7 horas y media: no quema más, pero con 2 horas menos de sueño lo que se pierde es sobre todo músculo, y al día siguiente se come más.",
                "De comida no recorto nada de entrada: ya vas justo. Las dos primeras semanas no cuentan, porque parte de lo que baja es agua: se decide el lunes 1 de febrero, con la media de las semanas 3 y 4 y la cintura. Si baja menos de 0,5 kg por semana, una de las dos cenas fuera se hace como en casa; si no basta, las dos (unas 135 kcal al día). El pan de la cena se queda: son entre 17 y 65 kcal al día, no las 150 que puse. La tostada de antes del pádel, también: es lo que te deja jugar fuerte y recuperar.",
            ],
            freno_h="Señales para frenar una semana",
            freno=[
                "Pierdes más de 1 kg por semana dos semanas seguidas (pasadas las dos primeras, que llevan agua).",
                "Bajan tus pesos o tus repeticiones en el gimnasio dos sesiones seguidas.",
                "Tu pulso en reposo sube 5 pulsaciones sobre tu media, duermes peor o estás irritable y con hambre todo el día.",
                "Notas menos deseo sexual o menos erecciones al despertar durante un par de semanas: el endocrino lo trata como un marcador de salud, y en déficit es de lo primero que avisa.",
                "Un tendón o una articulación que molesta más de una semana, un resfriado detrás de otro, o frío y cansancio con la báscula parada.",
                "Una semana de mucho estrés o de dormir mal: para el cuerpo, una dieta también es estrés, y se suman. Si tu reloj da la variabilidad del pulso y baja varios días, cuenta igual.",
                "Báscula parada y alguna de estas señales a la vez: se frena, no se recorta más (la regla es mía). Con una lesión, el déficit se para hasta que cure: comer muy poco retrasa la reparación del tendón.",
                "La semana de freno: 200 kcal más los días de pádel, viernes incluido (una tostada y una fruta); el partido se cambia por 45 minutos andando a un ritmo al que puedas hablar y dos ratos de 10 minutos de movilidad; en el gimnasio, los mismos pesos con una serie menos por ejercicio. Y se sigue.",
                "La semana del 15 de febrero te propongo una así aunque no haya señales. Las cantidades y esta semana son mías, no del endocrino.",
            ],
            medir=[
                "Peso: cada mañana en ayunas; cuenta la media de la semana.",
                "Cintura: los lunes, a la altura del ombligo. Es más fiable que el porcentaje de la báscula, que puede bailar 2–3 puntos de un día a otro.",
                "Google Health, cada semana: sueño medio (objetivo, 7 h 30), pasos al día (10.000), horas con 250 pasos (8 de 9) y minutos en zona activa: 300 es la meta, no el mínimo. Con 150 a la semana ya baja el cortisol, y lo mejor está entre 3 y 5 horas.",
            ],
        ),
        puntos=dict(
            intro="Lo que más pesa para llegar al 14 %, ordenado y puntuado según lo que dice el endocrino y lo que marcan tus datos. De lunes a jueves, 85 puntos o más; viernes y sábado, 70.",
            items=[
                (20, "Dormir", "Luz apagada a las 23:00 y 7 horas y media de sueño. Es donde más margen tienes."),
                (20, "Comer lo del plan", "Tu 60 %, la merienda y los cazos. Nada líquido con azúcar y nada fuera del plato."),
                (15, "Proteína", "170 g, repartidos en 3 o 4 tomas de 30 g o más. Ningún día en casa por debajo de 155: los más justos se quedan en 157–159."),
                (15, "El entreno del día", "La sesión de fuerza o el pádel. Los días sin entreno, 45 minutos andando."),
                (10, "Moverte", "10.000 pasos y 8 de las 9 horas de trabajo con 250 pasos."),
                (8, "Fibra y fermentados", "Avena o legumbre, 2–3 piezas de fruta, verdura en comida y cena, y kéfir o yogur."),
                (5, "Nada después de la cena", "Hasta la primera toma del día siguiente: el desayuno de las 7:45 con gimnasio (11 horas), el cazo de las 10:30 el miércoles (14) y el domingo sin partido (13), y lo de antes del pádel los días que juegas."),
                (4, "Luz y pantallas", "Luz de día por la mañana; móvil y ordenador fuera a las 22:00 y la serie apagada a las 23:00."),
                (3, "Suplementos", "Creatina, vitamina D y omega 3 con la comida."),
            ],
        ),
        listas=dict(
            intro="Lo que sale de los vídeos, pasado por tu test y ordenado por peso. A: decide el 14 % de marzo. B: salud a largo plazo (arterias, hígado, intestino, cabeza). C: suma poco, pero no cuesta. El día que solo puedas con una parte, cumple las A.",
            grupos=[
                dict(h="Cada día, sí o sí", items=[
                    ("A", "Dormir 7 horas y media: luz apagada a las 23:00 y arriba a las 7:00. La noche de fútbol del martes, a las 00:30 como tarde, y el miércoles, arriba a las 8:30."),
                    ("A", "170 g de proteína, en 3 o 4 tomas de 30 g o más."),
                    ("A", "Lo del plan y nada más: tu 60 %, la merienda y los cazos."),
                    ("A", "10.000 pasos y ningún rato de más de 45 minutos sentado."),
                    ("A", "Nada desde la cena: 11 horas hasta el desayuno de los días de gimnasio; el miércoles (unas 14) y el domingo sin partido (unas 13), hasta el cazo de las 10:30."),
                    ("B", "Fibra soluble: avena, legumbre o las dos. El día sin ninguna, el psyllium, cuando lo hayas hablado con tu médico."),
                    ("B", "Un fermentado: 200 g de kéfir o de yogur natural."),
                    ("B", "Fruta entera, 2–3 piezas contando las del menú; una de ellas, kiwi o naranja."),
                    ("B", "Verdura en la comida y en la cena, y es lo primero que se come: después, la proteína, y al final el arroz, la patata o el pan."),
                    ("B", "Hilo dental por la noche, a las 21:45."),
                    ("B", "Luz de día antes de las 9:00 y 15 minutos andando después de comer y de cenar."),
                    ("B", "Agua: 2–2,5 litros, y el último vaso, con la cena."),
                    ("B", "Comer sentado, sin móvil, masticando bien y en 20 minutos o más. Antes de empezar, un minuto respirando despacio."),
                    ("B", "Leer 45 minutos en papel a las 18:00, de lunes a viernes."),
                    ("B", "Tapones para dormir todas las noches, haya ruido o no: de silicona y cómodos de lado."),
                    ("C", "25 minutos de casa al acabar de trabajar (17:30) y 15 para dejar listo el día siguiente (21:45)."),
                    ("C", "Escaleras: 3–6 pisos (50–100 escalones), de subida y de bajada. Más de 150 escalones al día se asocian a un 13 % más de artrosis de rodilla; es un estudio de observación."),
                    ("C", "En el trabajo, una cosa cada vez: dos bloques de 90 minutos sin correo ni mensajes."),
                    ("C", "Aceite de oliva virgen extra como única grasa de cocina; orégano, romero, cebolla y cúrcuma con pimienta, sin medida."),
                    ("C", "Los táperes, calentados en plato o en vidrio, no en plástico."),
                    ("C", "Talones arriba y abajo, sentado, 5–10 minutos mientras estudias, trabajas o ves la serie. No sustituye al paseo de después de comer."),
                    ("C", "Al despertar, dos minutos en la cama moviendo tobillos y pantorrillas y respirando (4 segundos al coger aire, 2 de pausa y 6 al soltarlo). El móvil, después."),
                    ("C", "Crema solar si vas a estar más de media hora al sol (el pádel de mediodía): dos dedos de crema para cara, cuello y orejas, más el dorso de las manos; gorra y gafas. Se repite cada 2 horas."),
                ]),
                dict(h="Cada semana, sí o sí", items=[
                    ("A", "4 sesiones de fuerza, con 10 series o más por grupo muscular."),
                    ("A", "Pádel: 2 clases y 1 partido. La semana sin pádel (Vigo, viajes), 3 ratos de 5 repeticiones de 1 minuto fuerte y 2 suaves, en cuesta (no en escaleras)."),
                    ("A", "2 ratos de 25 minutos de cinta con cuesta, a un ritmo al que puedas hablar; desde abril, el del jueves son intervalos 4 × 4. En total, hasta 300 minutos en zona activa."),
                    ("A", "Peso cada mañana y cintura el lunes."),
                    ("B", "Legumbre 4 días y avena 4 días o más."),
                    ("B", "Pescado 3 veces. Las semanas sin salmón, 2 cápsulas de omega 3 al día."),
                    ("B", "30 plantas distintas: cuentan fruta, verdura, legumbre, cereal integral, frutos secos, semillas y especias."),
                    ("B", "Brócoli 2 veces, al vapor 3–5 minutos y con mostaza al servir. Desde el 1 de enero ya va en el menú, en dos comidas de cada semana."),
                    ("B", "Remolacha y granada, en granos y no en zumo, 2 veces cada una: son de tus prioritarios."),
                    ("B", "Tensión en casa, una mañana a la semana: es el primer factor del ictus y no avisa. Y el pulso en la muñeca, un minuto: si va a saltos, al médico."),
                    ("B", "Un plan con gente además del pádel y un paseo de 45 minutos por un sitio verde."),
                    ("C", "Zanahoria, calabaza o boniato 3 veces: la vitamina A de la piel, sin espinacas."),
                    ("C", "Una vez a la semana, algo de memoria sin ayuda: una ruta sin GPS o la compra sin mirar la lista hasta el final."),
                ]),
                dict(h="Prohibido hasta el 29 de marzo", items=[
                    ("A", "Azúcar líquido: refrescos, zumos (también los naturales), batidos comprados y bebidas energéticas."),
                    ("A", "Alcohol fuera de las 3 cervezas. Nunca las tres el mismo día, y ninguna en casa entre semana: mientras el hígado elimina el alcohol, no se quema grasa."),
                    ("A", "Bollería, galletas, helados, chucherías, cereales de desayuno y pan blanco fuera del menú."),
                    ("A", "Fritos de bar, pizza industrial y hamburguesa con patatas fritas: grasa saturada con harina, la mezcla que más grasa visceral hace."),
                    ("A", "Picar entre horas y cualquier cosa después de la cena."),
                    ("A", "Repetir o comer de la fuente: se sirve el plato y lo demás se guarda."),
                    ("A", "Compensar: si un día te pasas, al siguiente ni ayuno ni doble sesión. Se vuelve al plan en la comida que toque y sin reñirte: castigarse hace abandonar antes."),
                    ("A", "Pantallas en la cama, y series más allá de las 23:00 entre semana. El fútbol del martes es la excepción."),
                    ("A", "Cambiar una sesión de fuerza por más pádel."),
                    ("B", "Entrenar al fallo, y añadir más alta intensidad a los tres días de pádel. El 4 × 4 de los jueves empieza en abril, ya sin déficit."),
                    ("B", "Entrenar a tope o pesado tras una noche de menos de 6 horas: ese día, técnica, poco peso o andar. El límite de 6 horas es mío."),
                    ("B", "Agua fría (ducha o baño) en las 4–6 horas siguientes a la fuerza."),
                    ("B", "Ibuprofeno «por si acaso», antes o después de jugar."),
                    ("B", "Trabajar después de las 17:30 y mirar el correo en la cama."),
                    ("B", "Reels, TikTok y Shorts, salvo lo que sea trabajo: compiten por la misma recompensa que el estudio y la lectura."),
                    ("B", "Pastillas para dormir sin receta (doxilamina, difenhidramina): en cuatro días dejan de hacer efecto y por la mañana queda niebla mental. Los antihistamínicos antiguos, también los de la alergia, estorban a la memoria: pregunta en la farmacia por uno moderno."),
                    ("B", "Embutidos, salchichas y beicon, y la carne quemada en la plancha."),
                    ("B", "Mantequilla, nata y aceite de coco; cualquier producto que ponga «parcialmente hidrogenado», y reutilizar el aceite de freír."),
                    ("B", "Edulcorantes y emulsionantes durante el mes del intestino: refrescos zero, salsas «sin azúcar», natillas +Proteínas y proteína con sucralosa."),
                    ("B", "Cualquier suplemento que no esté en tu lista: ni quemagrasas, ni berberina, ni «boosters» de testosterona."),
                    ("C", "Enjuague con clorhexidina a diario, salvo que lo mande el dentista."),
                    ("C", "Jabón «antibacteriano» y gel hidroalcohólico a diario, y jabón por todo el cuerpo en más de una ducha al día."),
                    ("C", "El portátil sobre las piernas."),
                    ("C", "Frutos secos o cereales blandos, rancios o con olor a humedad: a la basura."),
                ]),
                dict(h="Nunca: aquí manda tu test, aunque el endocrino lo recomiende", items=[
                    ("✕", "Nueces, almendras y avellanas (y, por prudencia mía, pecanas). Él las pone en casi cada desayuno. Los tuyos: pistachos, cacahuetes naturales y pipas de calabaza."),
                    ("✕", "Té verde, matcha y mate (teína 44), y el café sin filtrar. El tuyo, con filtro de papel, mejor descafeinado (cafeína 50) y solo por la mañana. Tus polifenoles: arándanos, granada, aceite de oliva y el cacao de la avena."),
                    ("✕", "Chocolate del 85 %: tu cacao es solo el de la avena y las natillas."),
                    ("✕", "Chucrut y col (42). Tus fermentados: kéfir y yogur natural."),
                    ("✕", "Espinacas, champiñones, rábano, espárragos, alcachofa, lechuga, pepino y calabacín. En su lugar: canónigos, rúcula, zanahoria, calabaza, pimiento y judías verdes."),
                    ("✕", "Sardinas, caballa y atún. Tu pescado azul es el salmón, dos semanas al mes, más las cápsulas de omega 3."),
                    ("✕", "Quesos curados, de oveja y grasos, y mantequilla: aquí el test y el colesterol dicen lo mismo."),
                    ("✕", "Zinc y hierro en suplemento (54 y 46 en tu test), si no lo pide una analítica."),
                    ("✕", "Pavo y alubias."),
                ]),
            ],
            topes=[
                ("3", "Cervezas a la semana, con comida y repartidas en dos días. El endocrino diría cero; tú decidiste tres."),
                ("10 %", "De las calorías, en caprichos: unas 1.400 kcal a la semana, y dentro van las 3 cervezas (unas 450). Lo demás son las dos cenas fuera."),
                ("500 g", "Carne roja a la semana, ya cocinada, y el cerdo cuenta. Son unos 700–750 g en crudo, y con tu 60 % las semanas del ciclo salen a 588, 336, 384, 588 y 396 g: entras en todas. Antes comparaba tu peso en crudo con el límite en cocinado y me salían tres semanas pasadas: era un error mío. Las cenas fuera también cuentan."),
                ("60 g", "Jamón a la semana, serrano y cocido: es carne procesada, y los dos canales piden acercarse a cero. Desde el 1 de enero el menú lleva la mitad y la tostada del pádel va sin él: con tu 60 %, 24, 18, 48, 12 y 0 g según la semana."),
                ("5 g", "Sal al día, contando la que ya trae la comida, que es el 70–80 % (el pan, el primero; luego embutido, queso, conservas, encurtidos y caldos). Para cocinar queda, como mucho, media cucharadita, con la soja y el miso dentro."),
                ("1", "Huevo al día de media: con uno, casi nadie cambia la analítica. Los 2 que puse antes eran cosa mía. El menú lleva entre 6 y 11 por semana; si el LDL sale alto, se bajan 6 semanas y se repite la analítica."),
                ("8 g", "Cacao al día: el de la avena."),
                ("600 mg", "EPA y DHA al día, tus 2 cápsulas de omega 3. El riesgo de arritmia se ha visto por encima de 1.500 mg y en personas con riesgo del corazón."),
                ("250 mg", "Magnesio «elemental» en suplemento: es el tope europeo. Con enfermedad de riñón, solo si lo manda el médico."),
                ("20 min", "De siesta, y antes de las 16:00."),
                ("1 h", "De diferencia en la hora de levantarte entre el diario y el fin de semana. El miércoles es hora y media: lo elegiste tú, por el fútbol."),
                ("17:30", "Fin del trabajo y del estudio."),
                ("20:30", "Para sentarte a cenar fuera viernes y sábado: cenar a las 23:00 un día y a las 20:00 el siguiente es, para el intestino, un pequeño cambio de hora."),
                ("23:00", "Fin de la serie, aunque el capítulo no haya acabado; el móvil y el ordenador, a las 22:00. El martes de fútbol, al acabar el partido."),
                ("1", "Producto con edulcorante al día, pasado el mes del intestino, y mejor no todos los días: lo que preocupa son años de consumo diario."),
                ("0", "Quemaduras de sol."),
            ],
            fuentes=_f("sQWhdpdV5YQ", "8ESeboDxslc", "DJ0wgkmRISQ", "6vy9dPQYcFY", "3yznvI3c7jI", "SR0BMLd87QI", "35YX6Pq8e6Y", "5ZT418KIGcA",
                       "ok7-K5p1TDQ", "P72Vxlxyzqw", "JIbl3pQpHgI", "IU47_6mH41E", "dhnYDJ4Vz8g", "o-pKuh8To8Q", "d76BQs2VT9w", "e_hP7lkrag8",
                       "74Sl_6IlrZ4", "OPQvgJTS_Ik", "1kJdJtgsaSQ", "DNps3U9TiW4", "oHdxRoq3lws", "gQ687j1SB_8", "Jnuc7E_xCvU"),
        ),
        semana=[
            ("Lunes", "Pecho (tú solo)", "Estudio a las 7:15, desayuno a las 7:45 y Duolingo a las 8:15. 08:40, potencia, press pesado y volumen de pecho y tríceps.",
             "A mediodía, el pescado de horno de la semana, hecho al momento. Paseo de 15 minutos después de comer y otro después de cenar."),
            ("Martes", "Gimnasio con Indi · Pierna", "Estudio a las 7:15, desayuno a las 7:45 y Duolingo a las 8:15. 08:40, cuádriceps y core, y 25 minutos de cinta con cuesta.",
             "Noche de fútbol: a la cama al acabar, como tarde a las 00:30."),
            ("Miércoles", "Sin gimnasio", "Sin madrugar: arriba a las 8:30, estudio a las 8:45, Duolingo a las 9:15 y 20 minutos andando a paso vivo.",
             "Sin desayuno: lo primero, a las 10:30, un cazo de proteína con el kiwi de la merienda. Por la tarde, los pasos que falten hasta 10.000."),
            ("Jueves", "Gimnasio con Indi · Espalda y hombro", "Estudio a las 7:15, desayuno a las 7:45 y Duolingo a las 8:15. 08:40, dominadas, remos, press militar y brazos, y 25 minutos de cinta con cuesta. Desde abril, intervalos 4 × 4 en lugar de la cinta.",
             "Cena ligera: mañana tocan pierna y pádel."),
            ("Viernes", "Gimnasio con Indi y clase de pádel", "Estudio a las 7:15, desayuno a las 7:45 y Duolingo a las 8:15. 08:40, peso muerto rumano, hip thrust y core, sin cinta. 13:30, clase de pádel de una hora.",
             "A las 12:30, la fruta de la merienda; la comida, a las 15:00. Cena fuera, en la mesa a las 20:30 como tarde: proteína con verdura. A dormir, como mucho una hora más tarde."),
            ("Sábado", "Clase de pádel con Indi", "Arriba a las 8:00 como tarde, sin estudio, y Duolingo. A las 8:30, la tostada con el cazo de proteína; a las 10:00, la clase.",
             "Compra en Mercadona al salir de la clase, con el pescado de horno del lunes. Cena fuera, a la misma hora que el viernes."),
            ("Domingo", "Partido de pádel o descanso activo", "El partido, si sale, con la tostada y el cazo 1–2 horas antes. Si no, un cazo de proteína y un kiwi a las 10:30 y paseo largo de 45–60 minutos por un sitio verde, mejor acompañado. Batch cooking en dos tandas.",
             "Pescado a mediodía y cena ligera. A las 21:45, 15 minutos para dejar lista la semana: bolsa del gimnasio, bolsa de pádel, táperes."),
        ],
        semana_nota="De lunes a viernes, además: la comida, de 13:00 a 14:00 (el viernes, de 15:00 a 16:00); estudio de 16:45 a 17:30; 25 minutos de casa, y 45 de lectura a las 18:00. Los días con Indi nunca llevan pecho: todo el pecho de la semana va el lunes. La cinta va martes y jueves (desde abril, el jueves, 4 × 4): el viernes ya hay pierna por la mañana y pádel a mediodía. El estudio, de lunes a viernes; el Duolingo, los siete días.",
        manana=dict(
            h="Tus mañanas y tus tardes",
            items=[
                "Lunes, martes, jueves y viernes, siempre en este orden: arriba a las 7:00, estudio de 7:15 a 7:45, desayuno de 7:45 a 8:15, Duolingo de 8:15 a 8:35 y gimnasio a las 8:40. Es así todo el año.",
                "El miércoles, arriba a las 8:30: estudio de 8:45 a 9:15 y Duolingo hasta las 9:35. No hay gimnasio ni desayuno; a las 10:30, el cazo con el kiwi.",
                "Sábado y domingo no hay estudio. El Duolingo sí, 20 minutos al levantarte: lo he dejado los siete días para no cortar la racha; si lo quieres solo entre semana, se quita. El domingo sin partido, a las 10:30, el cazo con el kiwi, como el miércoles.",
                "El estudio va primero porque es lo que más cabeza pide: en la mesa, con temporizador, un solo curso y solo su pestaña abierta. Ni correo ni mensajes hasta acabar.",
                "El desayuno, con el cazo de proteína, sentado y sin pantalla, siempre a la misma hora. Termina unos 25 minutos antes de entrenar: si te pesa en la sesión, deja la tostada para la vuelta y tómate antes el batido.",
                "Lo que cuesta desayunar antes de entrenar: de la cena al desayuno pasan 11 horas, no las 12 que pide el endocrino, y esos cuatro días comes en una ventana de 13 horas, no de 12. Es poca diferencia y la decisión es tuya.",
                "De 16:45 a 17:30, el segundo bloque de estudio: 45 minutos con la misma lista, por donde la dejaste por la mañana. Con los 30 de las 7:15 suman 1 hora y cuarto al día.",
                "A las 17:30 se acaba la jornada: 25 minutos de ordenar y tareas de casa y, de 18:00 a 18:45, lectura. El viernes, igual.",
                "Por la noche: a las 21:45, 15 minutos para dejar listo lo de mañana (de domingo a jueves); de 22:00 a 23:00, una serie, y a las 23:00, luz apagada. Hasta las 7:00 son 8 horas en la cama.",
                "La serie es decisión tuya: el endocrino pide lo contrario, papel y nada de pantallas antes de dormir. Para que cueste menos sueño: en la tele del salón y no en la cama, con luz baja, sin que salte sola al capítulo siguiente y sin móvil en la mano. Mira en Google Health dos semanas: si tardas más en dormirte o bajas de 7 horas, los últimos 15 minutos vuelven a ser de papel.",
            ],
            libre_h="Noches de fútbol",
            libres=[
                ("Miércoles, sin madrugar", "El martes puedes ver el partido: a la cama al acabar, como tarde a las 00:30. El miércoles te levantas a las 8:30 y son las mismas 8 horas en la cama."),
                ("Si el partido cae otra noche", "Te acuestas al acabar y al día siguiente te levantas a las 7:40. Si toca gimnasio: desayuno a las 7:45, Duolingo a las 8:15 y el estudio de ese día se salta. Si no toca: como un miércoles."),
                ("Mejor una noche por semana", "Con dos noches cortas la misma semana ya se nota en el gimnasio y en el hambre del día siguiente. La semana que haya dos partidos, siesta de 20 minutos antes de las 16:00 el día después del segundo."),
            ],
        ),
        vigo=dict(
            h="En Vigo: lo mismo, con calistenia a las 12:00",
            items=[
                "Allí no trabajas y no hay gimnasio ni pádel. Lo demás no cambia: las horas de levantarte y de acostarte, el estudio, el Duolingo, el menú, los pasos y la lectura.",
                "Fuerza: los mismos cuatro días, a las 12:00 y con el orden de siempre (potencia, fuerza y volumen), 50–55 minutos. Lunes, empuje: flexiones explosivas, flexiones con mochila y fondos. Martes, pierna: sentadilla con salto y búlgaras con mochila. Jueves, tirón y hombro: dominadas, remo invertido y flexiones en pica. Viernes, glúteo, femoral y core: puente a una pierna, peso muerto a una pierna con mochila y elevaciones de piernas.",
                "En lugar del pádel, intervalos tres tardes (lunes, miércoles y sábado): 5 veces 1 minuto fuerte y 2 suaves, en cuesta. No en escaleras: ahí manda el tope de escalones.",
                "En lugar de la cinta, 25 minutos de cuesta andando al acabar la calistenia del martes y del viernes.",
                "Desayuno: a las 7:45, como en casa. Con la sesión a las 12:00 también vale a las 10:00, y la noche pasa de 11 a 13 horas sin comer: tú eliges.",
                "El paseo con luz, cuando amanezca: en enero, hacia las 9:00.",
            ],
        ),
        horario=[
            ("07:00", "Arriba", "Lunes, martes, jueves y viernes; el miércoles, a las 8:30, y el fin de semana, a las 8:00 como tarde. Antes de salir de la cama, dos minutos: tobillos y pantorrillas, y respirar 4 segundos al coger aire, 2 de pausa y 6 al soltarlo. Luz fuerte encendida, agua fría en la cara, un vaso grande de agua y unas sentadillas. El móvil, que duerme fuera del dormitorio, todavía no se mira."),
            ("07:15", "Estudio", "De lunes a viernes, 30 minutos con temporizador: un solo curso, en la mesa, sin correo ni mensajes. El miércoles, a las 8:45."),
            ("07:45", "Desayuno", "Solo los días de gimnasio: el del menú con el cazo de proteína, sentado y sin pantalla. El café, con filtro de papel y mejor descafeinado. Han pasado 11 horas desde la cena. Los días sin gimnasio, agua; el miércoles y el domingo sin partido, hasta las 10:30."),
            ("08:15", "Duolingo", "20 minutos, los siete días. Es lo único del móvil antes de salir de casa, con el «no molestar» puesto. El miércoles, a las 9:15."),
            ("08:40", "Gimnasio", "Lunes, pecho; martes, jueves y viernes, con Indi. Sesión de 50–55 minutos, y 25 de cinta martes y jueves; desde abril, los jueves, 4 × 4 en vez de cinta. Los días sin gimnasio, 20 minutos andando a paso vivo, con luz de día."),
            ("10:15", "Trabajo", "Alarma cada 45 minutos: 2–3 minutos de pie, con 15–20 sentadillas, un tramo de escaleras o un paseo por casa. Son los 250 pasos por hora que mide Google Health. Botella de agua a la vista."),
            ("10:30", "Cazo y kiwi", "Solo el miércoles y el domingo sin partido, que no hay desayuno: uno de tus dos cazos de proteína con el kiwi de la merienda. El otro cazo, de postre en la cena."),
            ("13:00", "Comida", "Una hora. Tu 60 %, sentado, sin móvil y en no menos de 20 minutos. La verdura, lo primero, y el arroz, la patata o el pan, al final. Con ella: la creatina (5 g en un vaso grande de agua, 300–375 ml), la vitamina D y el omega 3. El viernes, de 15:00 a 16:00, después de la clase de pádel."),
            ("13:45", "Paseo", "15 minutos andando nada más comer, dentro de esa hora: unos 2.000 pasos y la glucosa de la comida mucho más plana."),
            ("16:30", "Merienda", "La del menú. El miércoles y el domingo sin partido, sin su kiwi, que ya va a las 10:30. El viernes, su fruta a las 12:30, una hora antes de la clase de pádel, y el resto a media tarde."),
            ("16:45", "Estudio", "Segundo bloque, de lunes a viernes: 45 minutos con temporizador, sin correo ni mensajes. La misma lista, por donde la dejaste por la mañana. De paso, talones arriba y abajo 5–10 minutos, con la punta en el suelo."),
            ("17:30", "Fin de la jornada y casa", "Ni correo ni mensajes de trabajo a partir de ahí. 25 minutos de ordenar y tareas de casa, de lunes a viernes: también suman pasos. Un lunes sí y otro no, la freidora de aire por dentro."),
            ("18:00", "Lectura", "45 minutos, de lunes a viernes, en papel y con el móvil en otra habitación. Es tu único rato de lectura del día: que no se lo coma nada."),
            ("18:45", "Tarde libre", "Recados andando, los pasos que falten hasta 10.000 y vida social. El pádel no va por la tarde: viernes a las 13:30, sábado a las 10:00 y el partido, el domingo."),
            ("20:00", "Cena", "Ligera y a la misma hora. Si es la avena y ha sido día de gimnasio, con un yogur +Proteínas natural, sin sabor. Un minuto de respiración lenta antes de empezar. De postre, los 2 kiwis de la prueba de sueño. Con ella, el último vaso de agua. Es lo último del día: nada de picar después."),
            ("20:45", "Paseo", "15 minutos después de cenar."),
            ("21:00", "Ducha caliente", "15 minutos, unas dos horas antes de apagar la luz: al salir baja la temperatura del cuerpo, y esa bajada es la señal de sueño. Solo agua: el jabón, en la ducha de después de entrenar."),
            ("21:45", "Preparar lo de mañana", "Lo primero, el hilo dental (viernes y sábado, al llegar a casa). Después, 15 minutos de domingo a jueves: apuntar en papel lo pendiente, ropa, bolsa del gimnasio o de pádel, táper y el curso que toca. El móvil, a cargar fuera del dormitorio. El magnesio, si lo tomas. El martes de fútbol, en el descanso."),
            ("22:00", "Ver una serie", "Una hora, en la tele del salón, con luz baja, sin móvil y con las piernas en alto. A las 23:00 se apaga, aunque el capítulo no haya acabado. El martes, si hay fútbol, el partido en su lugar."),
            ("23:00", "Luz apagada", "Habitación fresca (18–19 °C) y a oscuras, y tapones todas las noches. Ocho horas en la cama para dormir siete y media."),
        ],
        fuerza=dict(
            intro="Cuatro sesiones de 50–55 minutos, siempre en este orden: lo rápido primero, lo pesado después y el volumen al final. Si los días con Indi la rutina la marca otra persona, quédate con el orden y con las series de la semana; los ejercicios se pueden cambiar por otros del mismo tipo.",
            bloques=[
                ("Cómo es cada sesión", [
                    "Calentamiento, 5–7 minutos: remo o bici suave y 2–3 series de aproximación del primer ejercicio, cada una con más peso y con todo el recorrido.",
                    "Potencia, 5–7 minutos: un ejercicio, 3 series de 5 repeticiones con poco peso (30–50 % de tu máximo) y a la máxima velocidad al subir. 90 segundos de descanso. Si la repetición sale lenta, la serie se acaba.",
                    "Fuerza, 15 minutos: uno o dos ejercicios grandes, 3 series de 4–6 repeticiones con un peso con el que no saldrían más de 8. Descanso de 2–3 minutos.",
                    "Volumen, 20 minutos: 3–4 ejercicios, 2–3 series de 8–15 repeticiones, parando 2–3 antes del fallo y bajando en 2–3 segundos. Descanso de 60–90 segundos.",
                    "Todo el recorrido en cada repetición: lo que no recorres no gana fuerza ni protege el tendón.",
                ]),
                ("Las dos primeras semanas de vuelta al gimnasio", [
                    "Mismo orden y mismos ejercicios, con 2 series en vez de 3, y el ejercicio pesado con 6–8 repeticiones dejando 3–4 en reserva.",
                    "Por qué: el músculo se pone al día antes que el tendón, y con déficit el riesgo de lesión sube. La progresión la pide él; los números son míos.",
                    "Para los tendones, al acabar: 2–3 aguantes de 30–45 segundos (sentadilla en la pared, plancha o colgarte de la barra).",
                ]),
                ("Lunes · Pecho y tríceps (tú solo)", [
                    "Potencia: flexiones explosivas o press de banca al 40 %, 3 × 5.",
                    "Fuerza: press de banca, 3 × 4–6.",
                    "Volumen: press inclinado con mancuernas 3 × 8–12; fondos en paralelas o flexiones con lastre 3 × 8–12; cruces en polea o aperturas 3 × 12–15; extensión de tríceps en polea 2 × 10–15, alternada con elevaciones laterales 2 × 12–15.",
                    "Son 12 series de pecho: las de toda la semana, porque no vuelves a tocarlo.",
                ]),
                ("Martes · Pierna (cuádriceps) y core", [
                    "Potencia: salto al cajón bajo o sentadilla con salto, 3 × 5.",
                    "Fuerza: sentadilla o prensa, 3 × 4–6.",
                    "Volumen: sentadilla búlgara 3 × 8–10 por pierna; extensión de cuádriceps 2 × 12–15; gemelo 3 × 10–15; press Pallof 3 × 10 por lado y plancha lateral 2 × 30–40 segundos.",
                    "Al acabar: 25 minutos de cinta con cuesta (6–8 % a 5 km/h), sin agarrarte y a un ritmo al que puedas hablar.",
                ]),
                ("Jueves · Espalda, hombro y bíceps", [
                    "Potencia: lanzamiento de balón medicinal contra el suelo o remo explosivo con poco peso, 3 × 5.",
                    "Fuerza: dominadas con lastre (o jalón pesado) 3 × 4–6 y press militar 3 × 5–6.",
                    "Volumen: remo con barra o con mancuerna 3 × 8–10; remo en polea baja 3 × 10–12; elevaciones laterales 3 × 12–15; face pull 2 × 15; curl de bíceps 2 × 10–12.",
                    "Al acabar: 25 minutos de cinta con cuesta, como el martes. Es hasta el 29 de marzo.",
                    "Desde el jueves 1 de abril, intervalos 4 × 4: 8 minutos suaves, 4 bloques de 4 minutos fuertes (85–95 % de tu pulso máximo: solo salen frases cortas) con 3 minutos suaves entre ellos, y 3 de vuelta a la calma. Unos 35 minutos, en cinta con cuesta, bici o remo. Las dos primeras semanas, 2 y 3 bloques.",
                    "Si el viernes llegas a la pierna o al pádel con las piernas cargadas, un bloque menos. Y con menos de 6 horas de sueño, cinta suave.",
                ]),
                ("Viernes · Glúteo, femoral y core", [
                    "Potencia: swing con pesa rusa de 12–16 kg, 4 × 5.",
                    "Fuerza: peso muerto rumano, 3 × 5–6.",
                    "Volumen: hip thrust 3 × 8–12; curl femoral 3 × 10–12; zancadas hacia atrás 2 × 10 por pierna; elevaciones de piernas colgado 3 × 10–15 y rotaciones en polea 2 × 12 por lado.",
                    "Sin cinta: a las 13:30 tienes la clase de pádel.",
                ]),
                ("Cómo progresar", [
                    "A la semana salen 12 series de pecho, 11 de espalda, 10 de hombro (con las 2 de elevaciones laterales del lunes) y más de 16 de pierna: las 10 que pide la guía para ganar músculo, o más. Pasadas las 18–20 ya casi no se gana.",
                    "Apunta peso y repeticiones. Cuando llegues al tope de repeticiones en todas las series y te sobren 2, sube el peso.",
                    "Nunca al fallo: no da más músculo ni más fuerza y te quita la sesión siguiente.",
                    "En déficit, el objetivo es mantener o subir los pesos. Si bajan dos sesiones seguidas, es la señal de freno.",
                    "En Vigo o de viaje, sin gimnasio: calistenia a las 12:00 con el mismo orden (flexión explosiva, dominadas y búlgaras con mochila, y el volumen de siempre). El detalle, en «En Vigo».",
                ]),
            ],
            fuentes=_f("r_qn1LmtffY", "tNwmrucgCVI", "HuqlaRRQgGs", "P04Ilq92aDw", "wMIlL824Ses", "i24pOqZbVUw"),
        ),
        secciones=[
            dict(h="Cardio suave: la base de todo lo demás", items=[
                "Martes y jueves (desde abril, solo el martes), 25 minutos de cinta con cuesta al acabar el gimnasio: 6–8 % a 5 km/h, a un ritmo al que puedas hablar. Con el 11–12 % que usa él se gasta más por minuto, pero ya no es suave, y la intensidad te la pone el pádel.",
                "Desde abril, el jueves cambia a intervalos 4 × 4: es lo que mejor sube el VO2 máx. En un ensayo con 40 hombres, tres veces por semana durante 8 semanas, subió un 7 %, bastante más que con cardio suave. Espera a abril porque en déficit ya tienes bastante con la fuerza y el pádel, y con uno a la semana basta: el vídeo pide dos, pero tus partidos ya son intensos.",
                "Domingo sin partido: el paseo largo, o 40–50 minutos de carrera suave, a un ritmo al que puedas hablar.",
                "El pádel hace de trabajo de intensidad. Andar en cuesta usa más grasa como combustible, pero eso no es perder más grasa al cabo del mes: lo decide lo que comes y gastas en todo el día.",
                "Si llueve: 30 minutos andando, alternando 3 minutos rápido y 3 despacio, cinco veces.",
                "Para la grasa visceral pide alta intensidad 3 días por semana (5 veces 1 minuto por encima del 80 % de tu pulso máximo, con 2 minutos suaves). Tus tres días de pádel ya lo son: hasta abril no añadas más. Solo las semanas sin pádel, ese esquema en cuesta.",
                "Lo suave no genera deuda: andar deprisa se puede hacer a diario, también después de una sesión dura. De sus cinco errores, el primero fue entrenar siempre a tope sin esa base.",
            ], fuentes=_f("P04Ilq92aDw", "y7_qy76qVms", "i24pOqZbVUw", "DJ0wgkmRISQ", "sQWhdpdV5YQ", "ClUrWefSs6c", "35YX6Pq8e6Y", "xPzPz4cc7OA") + [
                ("intervalos 4 × 4 (ensayo)", "https://pubmed.ncbi.nlm.nih.gov/17414804/")]),
            dict(h="Pádel", items=[
                "Dos clases y un partido: viernes a las 13:30, sábado a las 10:00 con Indi y, el domingo, el partido. Es tu cardio de intensidad y, además, tu vida social, que en la lista del endocrino contra el estrés va la tercera, por delante de cualquier suplemento.",
                "Antes de jugar: el viernes, la fruta de la merienda a las 12:30 y la comida al acabar, a las 15:00; el sábado, la tostada con el cazo de proteína a las 8:30. La tostada lleva medio plátano en rodajas (hasta el 1 de enero, jamón serrano: la proteína ya la pone el cazo) y va antes del partido y antes de la clase del sábado. No se quita aunque haya que recortar: con varias sesiones fuertes por semana se bajan las grasas y los caprichos, no los hidratos buenos.",
                "Lo ideal es terminar 4 horas antes de acostarte: con las clases a mediodía y por la mañana, de sobra. El partido del domingo, por la mañana o a primera hora de la tarde: el lunes se madruga.",
                "Agua: medio litro antes y otro medio por cada hora de partido.",
                "Si un día duele algo, paracetamol antes que ibuprofeno, y nunca ibuprofeno «por si acaso» antes de jugar ni justo después de sudar mucho: lo dicen el vídeo del riñón y el del colágeno.",
            ], fuentes=_f("OPQvgJTS_Ik", "Jnuc7E_xCvU", "JIbl3pQpHgI", "HuqlaRRQgGs")),
            dict(h="Moverte durante el día", items=[
                "Pasos: 10.000 al día, repartidos en tres ratos (al levantarte, después de comer y después de cenar). Para la salud bastan 7.000 y los 10.000 son un eslogan, pero tú buscas gasto: cada 2.000 pasos son unas 80–100 kcal.",
                "Cada 45 minutos sentado, 2–3 minutos de pie. Trabajar 8–10 horas sentado es un riesgo aunque entrenes. En Google Health es el dato «horas con 250 pasos»: el objetivo es 8 de las 9.",
                "Escaleras, de subida y de bajada: 3–6 pisos al día (50–100 escalones), sin pasar de 150. Pisa con toda la planta y, al bajar, mira el escalón, no el móvil.",
                "Test de los 4 pisos: 60 escalones seguidos, deprisa pero sin correr. Menos de 60 segundos está muy bien; en forma, menos de 45. Apúntalo hoy y repítelo en dos meses. Con dolor en el pecho, ahogo o una enfermedad del corazón, no lo hagas: antes, al médico.",
                "Más de la mitad del movimiento del día, antes de comer: quien se mueve por la mañana duerme mejor.",
            ], fuentes=_f("i24pOqZbVUw", "74Sl_6IlrZ4", "tNwmrucgCVI", "qpRLnXQ4G90", "P72Vxlxyzqw", "o-pKuh8To8Q")),
            dict(h="Sueño", items=[
                "Horario fijo: 23:00–07:00, y 7 horas y media dormido. Es tu mayor margen de mejora: súbelo 15 minutos cada semana hasta llegar. El sábado y el domingo, levántate como mucho a las 8:00 aunque te acuestes tarde, y si hace falta, siesta de 20 minutos. La noche del martes es la del fútbol: 00:30–08:30, las mismas 8 horas en la cama, hora y media más tarde.",
                "Acostarte media hora antes vale más que cualquier suplemento: quien duerme 2 horas menos de lo que necesita sigue perdiendo peso, pero casi todo es músculo. Con el horario nuevo te acuestas media hora más tarde y te levantas media hora más tarde: siguen siendo 8 horas en la cama. Si una noche te acuestas tarde, a la mañana siguiente manda el sueño y se salta el estudio.",
                "Entreno intenso, terminado 4 horas antes de dormir. Por eso viene tan bien el gimnasio de las 8:40.",
                "Tapones todas las noches, no solo cuando algo te despierta: él los usa a diario y lo llama anticiparse. Buenos, de silicona y cómodos para dormir de lado.",
                "El último vaso de agua, con la cena: él deja de beber a las 20:00. Levantarse a orinar es de lo que más corta el sueño.",
                "Vitamina D por la mañana o a mediodía, nunca en el pastillero de la noche.",
                "La ducha fría, si la quieres, por la mañana y nunca después de la sesión de fuerza: no hace perder grasa y puede frenar el músculo. No hace falta.",
                "Si un día no hay manera de dormir, levántate, haz algo tranquilo y aguanta al día siguiente sin siesta larga: esa noche duermes.",
                "Prueba de 4 semanas: 2 kiwis de postre en la cena. Son tu fruta del día, no fruta de más, y el kiwi es de tus prioritarios. En el estudio que comenta, 15 deportistas durmieron casi una hora más, pero es un estudio flojo, sin grupo de control: mídelo tú en Google Health y, si no cambia nada, vuelve a tu fruta de siempre.",
                "La avena de cena juega a favor: los hidratos de la cena ayudan a dormirse antes, y la avena es de los alimentos con melatonina.",
                "El móvil duerme fuera del dormitorio. A las 21:45, 15 minutos para dejar listo lo de mañana: con lo pendiente apuntado en papel, la cabeza no lo repasa en la cama.",
                "Si roncas con pausas (te lo dirá quien duerme contigo), al médico: la apnea roba el sueño profundo, que es el que limpia el cerebro.",
                "Si haciendo todo esto 3–4 semanas sigues durmiendo mal, al médico: el tratamiento de primera línea del insomnio es la terapia cognitivo-conductual, no una pastilla. Y las pastillas para dormir que ya se toman no se dejan de golpe.",
            ], fuentes=_f("P72Vxlxyzqw", "OPQvgJTS_Ik", "y7_qy76qVms", "SnBzC_kcT60", "zC2xCZGkUIg", "Jnuc7E_xCvU", "DTSOMB-PqOo", "gQ687j1SB_8", "e_hP7lkrag8")),
            dict(h="Comer: lo que añade el endocrino a tu menú", items=[
                "Proteína repartida: 30–35 g en cada comida. Con tu 60 % y los cazos ya lo cumples (unos 170 g al día, 1,9 g por kilo: dentro de lo que el nefrólogo da por seguro con riñones sanos).",
                "Comida fuerte a mediodía y cena ligera, como ya haces: la misma comida gasta más en digerirse por la mañana que por la noche.",
                "Come despacio: ninguna comida en menos de 20 minutos y el tenedor en la mesa entre bocado y bocado. Se come hasta un 10 % menos sin notarlo.",
                "Cero azúcar líquido (refrescos, zumos, batidos comprados): es lo que más grasa mete en el hígado. La fruta, entera.",
                "Fin de semana parecido a los días de diario: es donde se decide el 14 %. Las 3 cervezas, repartidas entre viernes y sábado, nunca las tres juntas.",
                "Frutos secos: en tu test, almendras, nueces y avellanas están fuera. Los tuyos son pistachos, cacahuetes naturales y pipas de calabaza.",
                "Glicina y vitamina C para tendones y piel: tus carrilleras y el estofado ya ponen la primera; kiwi, naranja o pimiento cada día, la segunda.",
                "Cada plato, montado sobre lo que más sacia: patata cocida, pescado blanco, avena, legumbre, huevo, carne magra, manzana y naranja. Tu menú ya está hecho así; es la regla para cuando comes fuera.",
                "Más potasio y menos sodio: fruta y verdura en cada comida y poca sal añadida. Es la pareja que más pesa en la tensión. El 70–80 % de la sal ya viene en la comida, y el pan es lo que más aporta: ahí se gana más que quitando el salero.",
            ], fuentes=_f("tNwmrucgCVI", "rIlxckCluXc", "SnBzC_kcT60", "DJ0wgkmRISQ", "ok7-K5p1TDQ", "HuqlaRRQgGs", "JIbl3pQpHgI", "ClUrWefSs6c", "5ZT418KIGcA")),
            dict(h="Lo que suma el segundo canal", items=[
                "Son los 21 vídeos del canal «Dr. Veller». Los títulos prometen de más (ninguna bebida destapa arterias y ningún alimento mata el cáncer) y no he podido comprobar quién habla en cada uno: he cogido solo lo que se sostiene al mirarlo en los estudios.",
                "En el plato: brócoli con mostaza en dos comidas de cada semana, arándanos y canela de Ceilán en la avena de la cena, la mitad de jamón y el arroz suelto lavado, cocido en mucha agua y escurrido. Y tu kebab de tofu, los viernes a mediodía: en cuatro de cada cinco semanas, una comida menos de carne.",
                "En la mesa: primero la verdura, luego la proteína y, al final, el arroz, la patata o el pan. En personas con prediabetes la glucosa subió un 39 % menos; a la larga, en diabéticos, no se ha visto que mejore a los consejos de siempre. No cuesta nada y ayuda a comer despacio.",
                "En la compra: pan con «harina integral» como primer ingrediente, listas cortas y nada «parcialmente hidrogenado».",
                "En el cuerpo: hilo dental cada noche, talones arriba y abajo cuando toca estar sentado, dos minutos de respiración antes del móvil y el pulso a mano el día de la tensión.",
                "Lo que confirman los dos canales: café con filtro de papel, andar después de comer, cero azúcar líquido, avena y legumbre, fuerza, y dormir siete horas o más a hora fija.",
                "Donde se contradicen manda lo que ya tenías: el ayuno se queda en 11–14 horas aunque aquí lleguen a 16, y el aceite de oliva sirve para cocinar aunque en un vídeo digan que solo en crudo.",
            ], fuentes=_f("75rfVTXeeJY", "n-2rkycFjLw", "XvafFTOKGOk", "oXQXUpMoPF8", "L6m3pKudhoU", "C0fIEiYo2MA", "HoKQz96fBN8", "MVU4uS77qNc", "d2b7ysfPt8k", "wwS90cLBkJk", "JYV4ZWtaf3I", "SpvjaIAPOEg", "tpr0OqT68Pc") + [
                ("orden de la comida (ensayo)", "https://doi.org/10.1111/dom.13503"), ("orden de la comida en diabetes (metaanálisis)", "https://doi.org/10.1136/bmjdrc-2021-002534"),
                ("carne roja: límite en cocinado", "https://www.wcrf.org/research-policy/evidence-for-our-recommendations/limit-red-processed-meat")]),
            dict(h="Grasa visceral: sus 7 pasos y cómo los cumples", items=[
                "Es la grasa de dentro del abdomen, la que más pesa en el riesgo del corazón y la que mide la cintura. Su plan es de 8 semanas como mínimo; el tuyo, de 12.",
                "1. Azúcar fuera y proteína arriba (pide 1,3 g por kilo): hecho, vas a 1,9.",
                "2. Comer dentro de 12 horas: los días de gimnasio, de 7:45 a 20:45, son 13, una más de lo que pide, por desayunar antes de entrenar; el miércoles y el domingo sin partido, de 10:30 a 20:45, son 10.",
                "3. Grasa saturada al mínimo: en tus recetas no hay mantequilla, nata ni quesos curados. Queda vigilar las dos cenas fuera.",
                "4. 20 g de fibra soluble al día: avena, lino, legumbre, fruta entera y, si tu médico lo ve bien, psyllium.",
                "5. Alta intensidad 3 días: tus dos clases y tu partido de pádel.",
                "6. Berberina: fuera. No da dosis y tu plan no la necesita.",
                "7. Fármacos (semaglutida y similares): los pone como último escalón y con receta. No es tu caso; se habla con el médico.",
            ], fuentes=_f("sQWhdpdV5YQ", "gJbuSRykwmk", "wMIlL824Ses")),
            dict(h="Desde el 30 de marzo: salir del déficit", items=[
                "Por qué: un déficit largo baja la testosterona, y a quien ya está delgado, entrena mucho y come poco se la baja más. Ahora te toca perder grasa, que es lo que la sube; cerca del 14 % pasas a ser el otro caso. Lo decidiste el 1 de enero.",
                "Cómo: 200 kcal más al día cada semana, hasta que la media del peso lleve dos semanas quieta. Calculo que te quedarás cerca de 2.600 kcal al día de media. Es una estimación mía: manda la báscula.",
                "Primera subida, la grasa buena: una cucharada de aceite de oliva en crudo (10 ml) y medio aguacate pequeño (70 g). Ahora la grasa ronda el 23 % de tus calorías, y en los vídeos piden cerca del 30 %.",
                "Segunda subida: 30 g de pistachos o de cacahuetes naturales. Tercera: más arroz, patata, avena o pan en la comida de los días de gimnasio y de pádel.",
                "La proteína no baja: 160–170 g. El menú de los dos tampoco cambia: lo que se añade es solo tuyo.",
                "Los primeros 7–10 días la báscula puede subir 1 kg: es agua y comida en camino. Si la cintura no sube, vas bien. Si sube dos semanas seguidas, te quedas en la cantidad de la semana anterior.",
                "Si llegas al 14 % antes, se empieza antes. Si el 29 de marzo te falta poco, también se empieza: no alargues el déficit.",
            ], fuentes=_f("xPzPz4cc7OA", "amKp_yhOzDM", "DNps3U9TiW4", "wMIlL824Ses") + [
                ("testosterona y pérdida de peso (metaanálisis)", "https://pubmed.ncbi.nlm.nih.gov/23482592/"), ("dietas bajas en grasa y testosterona (6 ensayos)", "https://arxiv.org/pdf/2204.00007")]),
            dict(h="Matices en tus recetas", items=[
                "Avena de cena: desde el 1 de enero lleva 80 g de arándanos y canela de Ceilán. Por tu cuenta, una cucharada de lino molido (10 g). Con sus 70 g de avena ya tienes el betaglucano del día.",
                "Batido de la merienda: con kéfir en vez de leche y 150 g de arándanos congelados en vez del plátano, es tu fermentado y tus polifenoles del día, con las mismas calorías.",
                "Meriendas de natillas +Proteínas: durante el mes del intestino, yogur natural o kéfir con la misma fruta y las pipas.",
                "Platos con salsa barbacoa o ketchup «sin azúcar» (solomillos a la barbacoa, crispy chicken): llevan edulcorantes. Durante ese mes, tomate triturado con pimentón ahumado y un chorrito de vinagre.",
                "Táperes de arroz, pasta y patata: no cambies nada. Cocinados el domingo y enfriados en la nevera, ya llevan almidón resistente. El arroz suelto se cuece en mucha agua y se escurre, para que lleve menos arsénico, y el menú alterna blanco e integral.",
                "Ajo: la cantidad de siempre, picado lo primero y con 10 minutos de reposo antes de la sartén.",
                "Guisos de sepia y de calamares: una punta de guindilla, si te apetece. Lo de que el picante alimenta a la Akkermansia está visto en ratones.",
                "Media ración de legumbre dos días más por semana, como guarnición: 100 g de garbanzos o lentejas de bote en lugar de la mitad del arroz, la pasta o el pan. Si no quieres tocar tu norma de no repetir legumbre, guisantes o edamame hacen el mismo papel.",
                "Carrilleras, estofado y caldos: son tu glicina para tendones y piel. No hace falta colágeno en polvo.",
                "Cenas fuera: medio plato de verdura, un cuarto de proteína y un cuarto de patata, arroz o pan. Los fritos y los quesos, para compartir.",
            ], fuentes=_f("6vy9dPQYcFY", "3yznvI3c7jI", "SR0BMLd87QI", "IU47_6mH41E", "HuqlaRRQgGs")),
            dict(h="Para añadir a tu compra", items=[
                "Kéfir de leche natural, sin azúcar: 1,4 kg a la semana (200 g al día).",
                "Arándanos congelados: 1 kg a la semana para tus batidos, si haces el cambio. Los de la avena de la cena ya van en la lista compartida.",
                "Pistachos o cacahuetes naturales, sin freír y sin sal: 140 g a la semana.",
                "Lino molido: un paquete dura un mes. Guárdalo en la nevera.",
                "Manzanas y kiwis o naranjas: una pieza de cada al día.",
                "Hilo dental. Y, si quieres algo caliente sin teína ni cafeína, flor de hibisco: una cucharada por taza, 10 minutos. Con pastillas para la tensión, pregunta antes.",
                "Psyllium (cáscara de ispágula) en polvo, sin sabor ni edulcorante: en farmacia o herbolario, cuando lo hayas hablado con tu médico.",
                "Proteína whey de sabor neutro, sin edulcorantes ni lecitina de soja, para el mes del intestino.",
                "No lo he metido en la lista de la compra compartida con Indi: es solo tuyo.",
            ], fuentes=[]),
            dict(h="Tu ayuno: el de la noche, de 11 a 14 horas", items=[
                "Tu ayuno es el de la noche, no el 16/8. Lunes, martes, jueves y viernes, 11 horas sin comer (de las 20:45 a las 7:45) y 13 de ventana. El sábado, más o menos igual. El miércoles, 14 y 10. El domingo, unas 12 y 11 con partido, y unas 13 y 10 sin él.",
                "Es casi lo que él recomienda hoy a quien no tiene ninguna enfermedad: 10–12 horas de ventana. Los días de gimnasio te pasas una hora por desayunar antes de entrenar, lejos de las 15 en las que el riesgo sube.",
                "El miércoles y el domingo sin partido, lo primero es a las 10:30: uno de tus dos cazos de proteína con el kiwi de la merienda. El otro cazo, de postre en la cena. No suma calorías. Antes pasabas unas 16 horas sin comer y lo hacías todo en menos de 8. El miércoles lo decidiste el 30 de diciembre, y el domingo, el 1 de enero.",
                "Qué hacía él: 16/8 a diario o casi, sin desayunar porque se levantaba sin hambre, y cada una o dos semanas uno de 18–20 horas, alguna vez de 24. Lo contó en 2019. Le servía para comer menos sin contar calorías, hacer mejor la digestión y ganar tiempo.",
                "Por qué lo dejó (lo cuenta en agosto de 2026): necesita comer más para entrenar fuerza y resistencia, y los estudios nuevos miden algo de músculo perdido y, de mediana edad en adelante, más LDL. Son tus dos mismos motivos.",
                "El número: en un estudio de 33.000 personas, el riesgo más bajo está en 11–12 horas de ventana. Comer en menos de 8, como costumbre, se asocia a un 30 % más de mortalidad, y en más de 15, a un 25 % más. Es de observación: no demuestra que la causa sea el horario.",
                "Lo que hay a favor, y él no cita: en 11 ensayos con gente con sobrepeso que además entrenaba, recortar el horario sumó 1,3 kg menos de grasa sin perder músculo. Tú ya pesas la comida, que es de donde sale casi todo el efecto. Si un día quieres probar, 8–10 horas de ventana, no menos, y la misma proteína.",
                "Su tope son 16 horas de ayuno, y con condiciones: sin patologías, con la proteína cubierta y 3–4 días de fuerza por semana. Si te mareas, te notas débil, ves borroso o te duele la cabeza, come: no es una carrera.",
                "Qué lo rompe, según él: cualquier cosa que pase de unas 50 kcal, y el batido de proteína siempre. El agua, las infusiones y el café solo, no.",
                "Él prefiere que la primera comida sea siempre a la misma hora. La tuya cambia (7:45, 8:30 o 10:30) porque solo desayunas si hay deporte: es lo que cuesta esa decisión. La nutricionista a la que entrevista va más lejos: tres comidas al día sin saltarse ninguna. Es experiencia de consulta, sin estudios.",
            ], fuentes=_f("iEbWjTQ_O4M", "5kU6iqg-ZOQ", "tnLqDx9Cd18", "rIlxckCluXc", "gQ687j1SB_8", "35YX6Pq8e6Y", "IU47_6mH41E") + [
                ("qué rompe el ayuno (2020)", YT + "a6tXEnnbiZ4"),
                ("estudio de la ventana de comida", "https://doi.org/10.1111/acel.70230"), ("ayuno más ejercicio, 11 ensayos", "https://doi.org/10.1093/nutrit/nuag137")]),
            dict(h="Estrés y cabeza", items=[
                "Su ranking contra el estrés crónico: ejercicio (9,8 sobre 10), sueño (9,5), gente (9), terapia cognitivo-conductual (8) y un curso de mindfulness de 8 semanas (MBSR, 7,5). Los goteros, los adaptógenos y el frío quedan muy por debajo.",
                "Naturaleza: 20 minutos andando entre árboles bajan el cortisol más que los mismos 20 minutos por una avenida. Es el paseo del domingo.",
                "Antes de una conversación difícil: 30 minutos de ejercicio suave ese día amortiguan el pico de cortisol, y justo antes, 5 minutos respirando 5 segundos al coger aire y 5 al soltarlo. Esa respiración, un rato cada día, no solo cuando hace falta.",
                "Beber poco alarga la respuesta de cortisol: no bajes de 1,5 litros; lo normal para ti son 2–2,5 entre bebida y comida, más lo del pádel. La orina, amarillo pálido.",
                "Leer en papel, los 45 minutos de las 18:00, es tu gimnasio de concentración. Él lee además por la noche, como señal de sueño; tú ves una serie.",
                "El cortisol no hay que bajarlo, hay que ordenarlo: alto al despertar (luz, agua fría en la cara, moverte) y bajo de noche (luz baja, ducha caliente, móvil fuera).",
                "Para cortar un pico de tensión: coge aire rápido por la nariz y suéltalo muy despacio por la boca, cinco veces.",
                "Una cosa cada vez. Sin atención no se graba el recuerdo: cierra las pestañas que no toquen y deja el móvil fuera de la mesa en los bloques de trabajo.",
                "Usa la inteligencia artificial y el GPS, pero no para todo: lo que nunca haces de memoria se desentrena. El estudio que cita sobre la IA es preliminar; la idea, razonable.",
                "Setas variadas (de ostra, shiitake, enoki, rebozuelo), alimento para el cerebro y para la microbiota según otro invitado. El champiñón, y el portobello, que es el mismo hongo, siguen fuera por tu test. Las demás, poco a poco y pasado el mes del intestino.",
            ], fuentes=_f("Jnuc7E_xCvU", "gJbuSRykwmk", "LtIIEj2nYC4", "R0ScFPgLf8U", "lanLeBjaF8w", "k2kqQztfZpQ", "gQ687j1SB_8", "e_hP7lkrag8")),
            dict(h="Piel", items=[
                "La piel se cuida sobre todo desde dentro: fuerza (el músculo rellena lo que deja la grasa que pierdes), proteína, sueño y no quemarte nunca.",
                "Vitamina C comida, no en crema: kiwi, naranja, pimiento y brócoli. Vitamina A: zanahoria, calabaza y boniato. Omega 3: tu salmón y tus cápsulas.",
                "Gel de ducha suave, sin sulfatos y de pH neutro o algo ácido. Jabón por todo el cuerpo, una vez al día; en la ducha de la noche, solo agua.",
                "Crema hidratante después de la ducha de la noche y crema solar cuando toque sol. De cremas, lo único con datos son los retinoides; eso, con un dermatólogo.",
                "Nada de colágeno en polvo, niacinamida, helecho «fotoprotector» ni silicio: efectos pequeños y, en tu caso, sin un problema que tratar.",
            ], fuentes=_f("ffUFhue4VGk", "HuqlaRRQgGs", "oHdxRoq3lws", "d76BQs2VT9w", "mvyv6DBLqDk", "H_cKhSQg1mQ", "tWgnsWTPurg")),
            dict(h="Hormonas y deseo", items=[
                "Solo el 2 % de los hombres de 40 a 79 años tiene la testosterona baja de verdad. Lo que la baja en el resto se arregla: grasa visceral, poco sueño y estrés. Tu plan va justo a las tres.",
                "Lo que la sube: perder esa grasa, dormir 7 horas y media y la parte pesada de las sesiones (3 series de 4–6 repeticiones).",
                "Lo que la baja y ya evitas: comer muy por debajo de lo que gastas durante meses (por eso se sale del déficit el 30 de marzo), muy poca grasa en la dieta y dormir 5 horas. En un estudio con 10 hombres jóvenes, una semana así la bajó entre un 10 y un 15 %.",
                "Zinc, magnesio, vitamina D y omega 3 solo la mueven si te faltan. El zinc te sale 54 en tu test: ni probarlo sin una analítica.",
                "El deseo es un marcador de salud. Si baja mientras pierdes peso, es señal de freno, no de suplemento.",
                "Calor fuera: ni portátil sobre las piernas ni ropa interior muy ajustada. La sauna a 80–90 °C dos veces por semana baja el recuento de espermatozoides; al dejarla, se recupera.",
                "Maca, arginina, ginseng, fenogreco y tribulus: él mismo dice que ayudan «un poco» y solo sobre una buena base. Fuera.",
            ], fuentes=_f("wMIlL824Ses", "WCp7vPK7nDI", "dhnYDJ4Vz8g", "o-pKuh8To8Q", "xPzPz4cc7OA", "amKp_yhOzDM") + [
                ("dormir 5 horas y testosterona (ensayo)", "https://pubmed.ncbi.nlm.nih.gov/21632481/")]),
            dict(h="Para que decidas tú", items=[
                "Esto cambia la comida o la compra de los dos, o es cosa de tu médico. No lo he tocado: dime qué quieres y lo cambio.",
                "Proteína whey de sabor neutro siempre, no solo el mes del intestino, y las natillas +Proteínas y las salsas «sin azúcar», 2–3 días por semana en vez de casi a diario.",
                "Ensalada de huevo y gambas con 2 huevos enteros y el resto claras: es la que más huevos suma.",
                "Glicina, 3 g antes de dormir. Lo cuenta un solo vídeo, el del canal «Dr. Veller», y lo presenta quien dice ser nutricionista: un estudio de 11 personas, sin problemas graves, y que con la comida también vale. El endocrino solo la nombra para el colágeno, sin dosis. Yo esperaría a ver qué hacen el horario y los kiwis.",
                "Sal con potasio en vez de la normal: el nefrólogo la recomienda y sabe casi igual. Con una enfermedad de riñón o medicación para la tensión, antes pregunta a tu médico.",
                "Esteroles vegetales, 2 g al día, solo si el LDL sale alto y tu médico lo ve bien: lo bajan entre un 6 y un 12 %, pero no hay ensayos que demuestren que eviten infartos.",
                "Las 3 cervezas se quedan: en el vídeo de la piel, él pone el límite en menos de 5 a la semana y repartidas. Pero si en la analítica salen altos el FIB-4, los triglicéridos o la glucosa, sin alcohol hasta repetirla: sobre un hígado así, multiplica el daño.",
            ], fuentes=_f("3yznvI3c7jI", "IU47_6mH41E", "8ESeboDxslc", "6vy9dPQYcFY", "JIbl3pQpHgI", "oHdxRoq3lws", "DJ0wgkmRISQ")),
        ],
        planes=[
            dict(h="Colesterol: plan de 8 semanas", intro="Según el endocrino, el LDL solo baja de una forma: que el hígado abra más receptores de LDL. Con comida, los que cocinaban en su casa lo bajaron un 13 % en seis meses; con la comida ya hecha, un 28,6 % en un mes; el conjunto de los ensayos ronda el 17 %. Lo demás es genética y, si hace falta, medicación que decide tu médico. En el otro vídeo cuenta que la placa de las arterias deja de crecer, e incluso retrocede, con el LDL mantenido por debajo de 70; tu objetivo concreto lo pone tu médico según tu riesgo.", pasos=[
                ("Semana 0", "Analítica de partida: LDL, ApoB, lipoproteína (a) —basta una vez en la vida— y TSH. Dile a tu médico que tomas creatina."),
                ("Cada día", "Fibra soluble, que es lo que más receptores abre. Los días de avena de cena ya llevas 3 g de betaglucano. El resto de días, psyllium: 5 g en un vaso grande de agua antes de la comida; a las dos semanas, otros 5 g antes de la cena. Es una propuesta: coméntala con tu médico."),
                ("Si haces los dos planes", "Manda la escalera de fibra del plan del intestino: psyllium y legumbre extra en la semana 3, pistachos en la 4 y la segunda toma de psyllium dos semanas después."),
                ("Cada día", "20 g de pistachos o de cacahuetes naturales (unas 115 kcal). Los días de natillas, en lugar de las pipas de calabaza; los demás, aparte. Un puñado de 30 g al día baja unos 5 puntos; con 20 g, algo menos."),
                ("Cada semana", "Legumbre 4 días: el plato o los dos platos del menú y, hasta llegar a 4, media ración (100 g cocidos de garbanzos o lentejas de bote, enjuagados) en lugar de la mitad del arroz, la pasta o el pan."),
                ("Ya lo haces", "Cocinas con aceite de oliva y en tus recetas no hay mantequilla, nata ni quesos curados. Lo que queda por vigilar son las dos cenas fuera (fritos, quesos, hamburguesas) y el embutido: el jamón, de vez en cuando."),
                ("De regalo", "Cada kilo que pierdes baja más o menos 1 punto de LDL, y entrenar, unos 7. Tus 9 kilos pendientes cuentan casi tanto como todo lo anterior."),
                ("Semana 8", "Repite la analítica y decide con tu médico. Con LDL de 190 o más, o la lipoproteína (a) alta, hay que mirar si es de familia."),
                ("No", "Levadura roja de arroz (es una estatina sin control de dosis), aceite de coco, y vitamina K2 o infusiones «para limpiar las arterias»."),
            ], fuentes=_f("6vy9dPQYcFY", "O9f8i9H5gzE", "DJ0wgkmRISQ", "rIlxckCluXc")),
            dict(h="Intestino: plan de 4 semanas", intro="Para gases y heces sueltas sin un diagnóstico detrás, el endocrino propone quitar durante un mes lo que agrede al intestino y darle polifenoles, fibra, 12 horas de descanso por la noche y fermentados. Lo he pasado por tu test: sin chucrut (la col te sale 42), sin nueces y sin café.", pasos=[
                ("Antes de empezar", "Si tienes gases, hinchazón o heces sueltas a menudo, primero el diagnóstico y después la fibra: celiaquía y sobrecrecimiento bacteriano (SIBO) dan estos síntomas y, además, bajan la vitamina B12. Pídeselo a tu médico."),
                ("Semana 1", "Fuera edulcorantes y emulsionantes durante 4 semanas: proteína whey sin edulcorar (casi todas las de sabor llevan sucralosa o acesulfamo, y muchas, lecitina de soja, que en tu test sale 45) y nada de refrescos zero. Mira la etiqueta de las natillas +Proteínas, el jamón cocido, los panes y tortillas, las salsas y los caldos de cartón. Emulsionantes: E-466, E-433, E-471, E-472, E-415, E-322 y los fosfatos (E-338 a E-341 y E-450 a E-452). Edulcorantes: sucralosa, acesulfamo, sacarina y sorbitol (E-420). También fuera el jarabe de agave, la fructosa añadida y el glutamato (E-621). Los vídeos nombran las familias; los números E los he puesto yo. Las natillas pasan a ser kéfir o yogur natural con la misma fruta y las pipas."),
                ("Semana 1", "Kéfir de leche, 200 g al día, y 150 g de arándanos (congelados valen igual). Caben en el batido de la merienda: kéfir en vez de leche y arándanos en vez de plátano."),
                ("Semana 2", "Sube 5 g de fibra: una manzana con piel y un kiwi o una naranja enteros al día (cuenta la fruta que ya lleva tu merienda), y una cucharada de lino molido en la avena o en el yogur."),
                ("Semana 3", "Otros 5 g: el psyllium del plan de colesterol y la media ración de legumbre."),
                ("Semana 4", "Otros 5 g: los pistachos, y el arroz y la patata de los táperes, que al enfriarse en la nevera ya forman almidón resistente. Objetivo: unos 40 g de fibra al día."),
                ("Siempre", "Nada después de la cena. Los días de gimnasio pasan 11 horas hasta el desayuno de las 7:45 (el vídeo pide 12: es lo que cuesta desayunar antes de entrenar); el miércoles, unas 14. Comer sentado, despacio y sin móvil."),
                ("Siempre", "La creatina, disuelta en un vaso grande y recién hecha: tomada con poca agua da justo estos síntomas."),
                ("Las primeras semanas", "Cuenta con más gases las dos o tres primeras: a la paciente que pone de ejemplo le pasó, y después dejó de hincharse aun comiendo más fibra."),
                ("Si no mejora", "Si la fibra te hincha, quédate una semana más en ese escalón antes de subir. Y si a las 4 semanas sigue igual, o hay sangre, fiebre, pérdida de peso sin buscarla o te despierta de noche, al médico de digestivo. Esto último lo añado yo: el vídeo no habla de cuándo consultar."),
            ], fuentes=_f("3yznvI3c7jI", "IU47_6mH41E", "SR0BMLd87QI", "ONelPVEtN3Q", "SnBzC_kcT60", "JIbl3pQpHgI", "7G4mIWffilw")),
        ],
        suplementos=[
            ("Creatina", "Misma dosis (5 g), nueva pauta: todos los días con la comida de mediodía, disuelta en 300–375 ml de agua y recién hecha. Si te cuesta tanta agua, en 150–200 ml de agua templada (50–60 °C, nunca hirviendo) también se disuelve. Ni en zumo ni preparada de antes.", "Cambio de pauta"),
            ("Proteína whey", "Durante el mes del intestino, sin edulcorantes ni lecitina de soja (sabor neutro, o aislada si la leche te sienta regular).", "Cambio de producto"),
            ("Vitamina D3", "Sigue con 1.000–2.000 UI a mediodía y pide la 25-OH vitamina D y el calcio. El endocrino apunta a 40–60 ng/mL, que suele pedir 2.000–4.000 UI al día; las guías oficiales se conforman con 20–30. No subas de 2.000 sin analítica; por encima de 80 ng/mL no hay más beneficio y sí más riesgo. No la cortes en marzo por calendario: sigue hasta que la analítica diga cuánta te hace falta, porque al perder grasa el nivel puede caer. Si no sube, antes de aumentar la dosis se miran el magnesio y el intestino.", "Con tu médico"),
            ("Psyllium", "5 g antes de la comida; a las dos semanas, 5 g también antes de la cena. Siempre con un vaso grande de agua y separado 2 horas de cualquier medicamento.", "Propuesta nueva, con tu médico"),
            ("Omega 3 y magnesio", "Como están. En el omega 3 cuenta la suma de EPA y DHA: 300 mg por cápsula, 600 al día con dos, lejos de los 1.500 a partir de los que se ha visto más arritmia en personas de riesgo. En el magnesio, la cifra de «elemental»: 250 mg al día como mucho, nunca con enfermedad de riñón y no el día que juntes mucho sudor e ibuprofeno. El magnesio hace falta para activar la vitamina D, pero con legumbres, pipas de calabaza y cacao no te falta.", "Sin cambios"),
            ("Melatonina", "Solo si hay que recolocar el horario: 1 mg una hora antes de acostarte, unas semanas. Más de 2 mg es medicamento con receta.", "Opcional"),
            ("No", "Zinc (54 en tu test) ni vitamina K2 «para acompañar» la vitamina D; L-teanina con cafeína, matcha o té verde (cafeína 50, teína 44); ashwagandha, rodiola y otros adaptógenos; NAC; berberina; bicarbonato; espermidina o urolitina; levadura roja de arroz; goteros de NAD; cereza ácida; colágeno, niacinamida, Polypodium y silicio para la piel; maca, arginina, ginseng, fenogreco y tribulus; selenio y yodo aparte (bastan la sal yodada y el pescado).", "Fuera, con su motivo en la documentación"),
        ],
        analiticas=[
            ("Para pedir ahora", [
                "Colesterol: LDL, HDL, triglicéridos, ApoB y lipoproteína (a).",
                "Tiroides: TSH.",
                "Azúcar: glucosa y hemoglobina glicosilada.",
                "Hígado: transaminasas y plaquetas (con la edad dan el índice FIB-4; las transaminasas normales no descartan hígado graso).",
                "Riñón: creatinina y filtrado, albúmina en orina y sedimento (que no haya sangre). La creatina sube la creatinina sin dañar el riñón: si el filtrado sale bajo, se confirma con cistatina C.",
                "Vitamina D (25-OH) y calcio.",
                "Hemograma y ferritina. La vitamina B12, solo si tomas omeprazol o metformina de forma habitual o notas hormigueos.",
            ]),
            ("En casa", [
                "Tensión, una mañana a la semana: sentado y tranquilo. La primera toma no se apunta; a los 5 minutos, otras dos separadas 2 minutos, y vale la media de esas dos. Objetivo, por debajo de 130/80; con 140/90 o más, al médico.",
                "Pulso a mano, después de la tensión: dos dedos en la muñeca durante un minuto. Si va a saltos o sin ritmo, al médico: puede ser una fibrilación auricular.",
                "Pulso en reposo (lo da el reloj): si sube 5–10 pulsaciones sobre tu media varios días, estás recuperando mal.",
                "Cintura, los lunes: por debajo de 102 cm es lo mínimo; cuanto más baje, menos grasa visceral.",
                "Test de los 4 pisos y sentadillas en 30 segundos, cada dos meses.",
                "Peso: la media de la semana, como ya haces.",
            ]),
            ("Cuándo repetir", [
                "Dos veces este año: ahora y en junio, no a finales de marzo. Al acabar el déficit las hormonas salen más bajas de lo que son; en junio llevarás dos meses comiendo normal.",
                "El día: un jueves a primera hora, en ayunas y solo con agua: tampoco café, ni descafeinado. El miércoles no hay gimnasio, y una sesión dura del día antes mueve la testosterona y las transaminasas. El desayuno y el gimnasio de ese jueves, después de la extracción.",
                "Si el LDL de ahora sale alto, el colesterol se repite a las 8 semanas del plan, sin esperar a junio. La vitamina D, a los 3 meses de cualquier cambio de dosis. Riñón y dentista, una vez al año: las encías inflamadas suben el riesgo de ictus.",
                "Testosterona, opcional, y se habla con tu médico: si la pides, total y libre, en ayunas y antes de las 10:00. Con síntomas (menos deseo, menos erecciones al despertar) deja de ser opcional. Una cifra baja se repite otro día antes de darla por buena.",
            ]),
            ("Cuándo no esperar", [
                "Media cara caída, un brazo que no responde o el habla rara, aunque se pase en 15 minutos: 112. Dos datos: qué lado falla y a qué hora se vio bien a la persona por última vez (si se ha despertado así, la hora de acostarse). Tumbada de lado, por si vomita, y nada por la boca, tampoco aspirina.",
                "El peor dolor de cabeza de tu vida, de golpe: 112.",
                "Dolor fuerte y repentino en un testículo: a urgencias antes de 4–6 horas. Un bulto blando de venas en el escroto, «como una bolsa de gusanos», de pie o al hacer fuerza: al urólogo, sin prisa.",
                "Erecciones peores durante meses: al médico, y que mire también el corazón; suele avisar unos años antes.",
                "Hormigueo en manos o pies que no se va: pide la vitamina B12.",
                "Heces grasas, brillantes y que flotan a menudo, o una vitamina D que no sube con suplemento: pregunta por la elastasa fecal, que mira el páncreas.",
                "Sangre en las heces, fiebre o pérdida de peso sin buscarla: al médico de digestivo.",
            ]),
        ],
        fuera=[
            ("Café sin filtrar, té verde, matcha y L-teanina con cafeína", "La cafeína te sale 50 y la teína 44. El café que sí entra: con filtro de papel, que retiene lo que sube el colesterol, mejor descafeinado y solo por la mañana."),
            ("Nueces, almendras y chucrut", "Fuera por tu test. En su lugar: pistachos, cacahuetes y pipas de calabaza; kéfir y yogur."),
            ("Reducir la proteína 1–2 días por semana", "Lo propone para la autofagia, pero choca con ganar músculo en déficit. Para cuando estés en mantenimiento."),
            ("Ayuno 16/8 más estricto", "Lo hizo años y lo ha dejado, y comer en menos de 8 horas, como costumbre, sale asociado a más mortalidad. Tus 11 horas de noche los días de gimnasio y 14 el miércoles ya dan casi todo lo que busca para el intestino. El detalle, en «Tu ayuno»."),
            ("Sauna 3–5 veces por semana", "No tienes; la ducha caliente de antes de dormir hace el papel para el sueño."),
            ("Baños de hielo, mazas, estimulador del nervio vago, colchón", "No hacen falta para tu objetivo, y todos llegan con patrocinio o código de descuento."),
            ("Bicarbonato antes de entrenar", "Mucho sodio y muchos problemas digestivos para un beneficio que el pádel no aprovecha."),
            ("Tadalafilo, estatinas, testosterona, semaglutida", "Son medicamentos: los cuenta bien, pero se hablan con tu médico, no se sacan de un vídeo."),
            ("Más alta intensidad hasta finales de marzo (HIIT 3 días) y 2 horas de cardio suave", "Tus tres días de pádel ya son la intensidad, y lo suave lo ponen la cinta y los paseos. Con 800 kcal de déficit, añadir más es lo que él mismo llama su peor error. En abril entra un día, el 4 × 4 del jueves."),
            ("Brotes de brócoli crudos casi a diario; té verde o mate entre horas", "Brócoli al vapor con mostaza dos veces por semana; el té y el mate, fuera por tu test."),
            ("Suplementos para la piel y para el deseo", "Colágeno, niacinamida, Polypodium, silicio, maca, arginina, ginseng: efectos pequeños según él mismo, y varios llegan con su marca o su máster detrás."),
            ("El chupito de ajo y limón en ayunas", "Tres dientes de ajo crudos, con el ajo en 43 en tu test. Las cifras que da salen de extractos, y ninguna bebida destapa arterias."),
            ("Probiótico de Akkermansia", "Caro y con ensayos pequeños. Lo que la alimenta ya lo comes: arándanos, granada y uva con piel."),
            ("Ducha fría, sauna y un día con poca proteína, por la autofagia", "Casi todo viene de animales y de células. El frío lo descartaste, sauna no tienes y bajar la proteína va contra conservar músculo."),
            ("Berberina y NAC", "Las nombra sin dosis. La primera actúa como un medicamento para el azúcar: si un día hiciera falta, lo decide tu médico."),
        ],
        doc=[("Síntesis por temas", REPO + "endocrino/SINTESIS.md"), ("Los 64 vídeos, uno a uno", REPO + "endocrino/VIDEOS.md"),
             ("Segundo canal: síntesis", REPO + "veller/SINTESIS.md"), ("Segundo canal: los 21 vídeos", REPO + "veller/VIDEOS.md")],
    )


def rutina_md():
    r = rutina()
    enl = lambda fs: "*Vídeos: " + " · ".join(f"[{n}]({u})" for n, u in fs) + ".*"
    out = [f"# {r['titulo']}", "",
           "*Lo genera `generador/gen_md.py` a partir de `generador/rutina.py`. Lo mismo, en la pestaña «Rutina» de la página del mes. "
           "De dónde sale cada cosa: [`endocrino/SINTESIS.md`](endocrino/SINTESIS.md) y [`endocrino/VIDEOS.md`](endocrino/VIDEOS.md); del segundo canal, [`veller/SINTESIS.md`](veller/SINTESIS.md) y [`veller/VIDEOS.md`](veller/VIDEOS.md).*", ""]
    out += ["> " + "\n>\n> ".join(r["intro"]), ""]
    o = r["objetivo"]
    out += ["## El objetivo: 14 % de grasa en marzo", "", "| " + " | ".join(c[0] for c in o["cifras"]) + " |", "| " + " | ".join(":---" for _ in o["cifras"]) + " |",
            "| " + " | ".join(c[1] for c in o["cifras"]) + " |", ""]
    for t in o["texto"]:
        out += [t, ""]
    out += ["| Lunes | Peso (media de la semana) | Grasa |", "| :--- | :--- | :--- |"] + [f"| {a} | {b} | ≈{c} |" for a, b, c in o["hitos"]] + [""]
    out += [f"### {o['palancas_h']}", ""] + [f"{i}. {t}" for i, t in enumerate(o["palancas"], 1)] + [""]
    out += [f"### {o['freno_h']}", ""] + [f"- {t}" for t in o["freno"]] + [""]
    out += ["### Qué medir", ""] + [f"- {t}" for t in o["medir"]] + [""]
    out += ["## Tu día en 100 puntos", "", r["puntos"]["intro"], "", "| Puntos | Qué | Cómo se gana |", "| ---: | :--- | :--- |"]
    out += [f"| **{n}** | {a} | {b} |" for n, a, b in r["puntos"]["items"]] + [""]
    ls = r["listas"]
    out += ["## Sí, no y con tope", "", ls["intro"], ""]
    for g in ls["grupos"]:
        out += [f"### {g['h']}", "", "| Peso | Regla |", "| :---: | :--- |"] + [f"| **{a}** | {b} |" for a, b in g["items"]] + [""]
    out += ["### Con tope", "", "| Tope | De qué |", "| ---: | :--- |"] + [f"| **{a}** | {b} |" for a, b in ls["topes"]] + ["", enl(ls["fuentes"]), ""]
    out += ["## Tu semana", "", "| Día | Toca | Qué | Además |", "| :--- | :--- | :--- | :--- |"]
    out += [f"| **{d}** | {t} | {a} | {b} |" for d, t, a, b in r["semana"]] + ["", r["semana_nota"], ""]
    m = r["manana"]
    out += [f"## {m['h']}", ""] + [f"- {t}" for t in m["items"]] + ["", f"### {m['libre_h']}", ""]
    out += [f"- **{a}.** {b}" for a, b in m["libres"]] + [""]
    out += [f"## {r['vigo']['h']}", ""] + [f"- {t}" for t in r["vigo"]["items"]] + [""]
    out += ["## Un día de trabajo, hora a hora", "", "| Hora | Qué | Cómo |", "| :--- | :--- | :--- |"]
    out += [f"| {h} | **{t}** | {x} |" for h, t, x in r["horario"]] + [""]
    out += ["## El gimnasio: cuatro sesiones", "", r["fuerza"]["intro"], ""]
    for h, items in r["fuerza"]["bloques"]:
        out += [f"### {h}", ""] + [f"- {t}" for t in items] + [""]
    out += [enl(r["fuerza"]["fuentes"]), ""]
    for s in r["secciones"][:4]:
        out += [f"## {s['h']}", ""] + [f"- {t}" for t in s["items"]] + ["", enl(s["fuentes"]), ""]
    for p in r["planes"]:
        out += [f"## {p['h']}", "", p["intro"], "", "| Cuándo | Qué |", "| :--- | :--- |"]
        out += [f"| **{a}** | {b} |" for a, b in p["pasos"]] + ["", enl(p["fuentes"]), ""]
    for s in r["secciones"][4:]:
        out += [f"## {s['h']}", ""] + [f"- {t}" for t in s["items"]] + [""] + ([enl(s["fuentes"]), ""] if s["fuentes"] else [])
    out += ["## Suplementos: qué cambia", "", "| Qué | Cómo queda | Tipo de cambio |", "| :--- | :--- | :--- |"]
    out += [f"| **{a}** | {b} | {c} |" for a, b, c in r["suplementos"]] + [""]
    out += ["## Analíticas y medidas", ""]
    for h, items in r["analiticas"]:
        out += [f"### {h}", ""] + [f"- {t}" for t in items] + [""]
    out += ["## Lo que dejo fuera y por qué", "", "| Qué | Por qué |", "| :--- | :--- |"]
    out += [f"| {a} | {b} |" for a, b in r["fuera"]] + [""]
    return "\n".join(out)


if __name__ == "__main__":
    print(rutina_md())
