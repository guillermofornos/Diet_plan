"""Rutina semanal de Guillermo: comida, deporte y sueño (29 de diciembre de 2026; el 30: mañanas de cursos y Duolingo, miércoles sin madrugar por el fútbol del martes,
pádel en viernes, sábado y domingo, cursos solo entre semana, lectura de noche y los días de Vigo).

Sale de los 61 vídeos del Dr. Borja Bandera (endocrino) que pasó Guillermo (49 y 12 más), cruzados con su test de intolerancias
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
}


def _f(*ids):
    return [(VID[i], YT + i) for i in ids]


def rutina():
    return dict(
        titulo="Tu rutina semanal",
        eyebrow="14 % de grasa en marzo · comida, deporte y sueño",
        intro=[
            "Sale de los 61 vídeos del Dr. Borja Bandera que me pasaste (49 y 12 más), cruzados con tu test de intolerancias, tu plan de comidas y lo que marca tu Google Health de cada semana. Lo que es tuyo no cambia: el menú, el 60 %, las 3 cervezas y el desayuno solo los días de gimnasio.",
            "Gimnasio: lunes, pecho por tu cuenta; martes, jueves y viernes a las 8:50 con Indi, sin pecho. Pádel: clase el viernes a las 13:30 y el sábado a las 10:00 con Indi, y el partido, el domingo. De lunes a viernes te levantas a las 6:30 para los cursos y el Duolingo (el miércoles, a las 7:30) y desayunas antes de entrenar; cada noche, lectura antes de dormir. He supuesto que el lunes entrenas a la misma hora que los demás días. Si no es así, dímelo y lo muevo.",
            "Los suplementos nuevos y cualquier cambio de dosis son propuestas para hablar con tu médico. Los vídeos son divulgación, no una consulta.",
        ],
        objetivo=dict(
            cifras=[("Objetivo", "14 % de grasa"), ("Fecha", "29 de marzo"), ("Ritmo", "0,7–0,8 kg/semana"), ("Peso final", "≈79,5 kg")],
            texto=[
                "Del 23,1 % al 14 % son unos 9 kg de grasa sin perder músculo. En las 12 semanas que van del 4 de enero al 29 de marzo, eso es 0,75 kg por semana: casi el doble que el plan anterior y el tope de lo que se puede perder conservando el músculo. Para el 1 de marzo haría falta 1 kg por semana, y ahí lo que se va es músculo: no lo planteo.",
                "El invitado de composición corporal del propio canal da 1–2 kg de grasa al mes como ritmo razonable, y el endocrino pide no comer muy por debajo de lo que gastas durante mucho tiempo. Vas a ir más deprisa que eso a propósito, durante 12 semanas y con red: proteína alta, 4 días de fuerza, sueño y las señales de freno de abajo.",
                "Los pesos de la tabla salen de tu último dato (88,7 kg el 23 de noviembre). Pésate el lunes 4 en ayunas: si sales con otro peso, suma o resta la diferencia a toda la columna.",
            ],
            hitos=[("4 ene", "88,7 kg", "23 %"), ("18 ene", "87,2 kg", "21,7 %"), ("1 feb", "85,6 kg", "20,2 %"), ("15 feb", "84,1 kg", "18,8 %"),
                   ("1 mar", "82,6 kg", "17,3 %"), ("15 mar", "81,0 kg", "15,6 %"), ("29 mar", "79,5 kg", "14 %")],
            palancas_h="De dónde sale el déficit que falta",
            palancas=[
                "Fin de semana dentro del plan: en las cenas fuera, proteína con verdura, sin pan, sin fritos y sin postre, y 3 cervezas en total. Es la fuga más grande: vale unas 150–200 kcal al día de media.",
                "Pasos: de tu media de diciembre a 10.000 al día, con movimiento en 8 de las 9 horas de trabajo. Unas 100 kcal al día.",
                "El cuarto día de fuerza (el pecho del lunes) y 20 minutos de cinta inclinada al acabar el gimnasio martes y jueves. Unas 75 kcal al día de media.",
                "Dormir 7 horas y media: no quema más, pero con 2 horas menos de sueño lo que se pierde es sobre todo músculo, y al día siguiente se come más.",
                "De comida no recorto nada de entrada: ya vas justo. Si en las dos primeras semanas la media no baja 0,7 kg por semana, fuera el pan de la cena y la tostada de antes de las clases de pádel (unas 150 kcal).",
            ],
            freno_h="Señales para frenar una semana",
            freno=[
                "Pierdes más de 1 kg por semana dos semanas seguidas (pasadas las dos primeras, que llevan agua).",
                "Bajan tus pesos o tus repeticiones en el gimnasio dos sesiones seguidas.",
                "Tu pulso en reposo sube 5 pulsaciones sobre tu media, duermes peor o estás irritable y con hambre todo el día.",
                "Notas menos deseo sexual o menos erecciones al despertar durante un par de semanas: el endocrino lo trata como un marcador de salud, y en déficit es de lo primero que avisa.",
                "Entonces, una semana con 200 kcal más (una tostada y una fruta) y una serie menos por ejercicio, y se sigue. A mitad de camino, la semana del 15 de febrero, te propongo una semana así aunque no haya señales. Esto último es mío, no del endocrino.",
            ],
            medir=[
                "Peso: cada mañana en ayunas; cuenta la media de la semana.",
                "Cintura: los lunes, a la altura del ombligo. Es más fiable que el porcentaje de la báscula, que puede bailar 2–3 puntos de un día a otro.",
                "Google Health, cada semana: sueño medio (objetivo, 7 h 30), pasos al día (10.000), horas con 250 pasos (8 de 9) y minutos en zona activa (300 o más).",
            ],
        ),
        puntos=dict(
            intro="Lo que más pesa para llegar al 14 %, ordenado y puntuado según lo que dice el endocrino y lo que marcan tus datos. De lunes a jueves, 85 puntos o más; viernes y sábado, 70.",
            items=[
                (20, "Dormir", "En la cama a las 22:15 y 7 horas y media de sueño. Es donde más margen tienes."),
                (20, "Comer lo del plan", "Tu 60 %, la merienda y los cazos. Nada líquido con azúcar y nada fuera del plato."),
                (15, "Proteína", "170 g, repartidos en 3 o 4 tomas de 30 g o más. Ningún día por debajo de 160."),
                (15, "El entreno del día", "La sesión de fuerza o el pádel. Los días sin entreno, 45 minutos andando."),
                (10, "Moverte", "10.000 pasos y 8 de las 9 horas de trabajo con 250 pasos."),
                (8, "Fibra y fermentados", "Avena o legumbre, 2–3 piezas de fruta, verdura en comida y cena, y kéfir o yogur."),
                (5, "Nada después de la cena", "Hasta el desayuno de las 7:30 los días de gimnasio (11 horas) o hasta la comida el resto."),
                (4, "Luz y pantallas", "Luz de día por la mañana y pantallas fuera a las 21:30."),
                (3, "Suplementos", "Creatina, vitamina D y omega 3 con la comida."),
            ],
        ),
        listas=dict(
            intro="Lo que sale de los 61 vídeos, pasado por tu test y ordenado por peso. A: decide el 14 % de marzo. B: salud a largo plazo (arterias, hígado, intestino, cabeza). C: suma poco, pero no cuesta. El día que solo puedas con una parte, cumple las A.",
            grupos=[
                dict(h="Cada día, sí o sí", items=[
                    ("A", "Dormir 7 horas y media: en la cama a las 22:15 y arriba a las 6:30. La noche de fútbol del martes, hasta las 23:30, y el miércoles, arriba a las 7:30."),
                    ("A", "170 g de proteína, en 3 o 4 tomas de 30 g o más."),
                    ("A", "Lo del plan y nada más: tu 60 %, la merienda y los cazos."),
                    ("A", "10.000 pasos y ningún rato de más de 45 minutos sentado."),
                    ("A", "Nada desde la cena: 11 horas hasta el desayuno de los días de gimnasio; el resto de días, hasta la comida."),
                    ("B", "Fibra soluble: avena, legumbre o las dos. El día sin ninguna, el psyllium, cuando lo hayas hablado con tu médico."),
                    ("B", "Un fermentado: 200 g de kéfir o de yogur natural."),
                    ("B", "Fruta entera, 2–3 piezas contando las del menú; una de ellas, kiwi o naranja."),
                    ("B", "Verdura en la comida y en la cena."),
                    ("B", "Luz de día antes de las 9:00 y 15 minutos andando después de comer y de cenar."),
                    ("B", "Agua: 2–2,5 litros, y el último vaso a las 21:00."),
                    ("B", "Comer sentado, sin móvil y en 20 minutos o más."),
                    ("B", "Leer en papel antes de dormir: de 21:45 a 22:30, hasta apagar la luz."),
                    ("C", "Escaleras: 3–6 pisos, de subida y de bajada."),
                    ("C", "En el trabajo, una cosa cada vez: dos bloques de 90 minutos sin correo ni mensajes."),
                    ("C", "Aceite de oliva virgen extra como única grasa de cocina; orégano, romero, cebolla y cúrcuma con pimienta, sin medida."),
                    ("C", "Los táperes, calentados en plato o en vidrio, no en plástico."),
                    ("C", "Crema solar si vas a estar más de media hora al sol (el pádel de mediodía): dos dedos de crema para cara, cuello y orejas."),
                ]),
                dict(h="Cada semana, sí o sí", items=[
                    ("A", "4 sesiones de fuerza, con 10 series o más por grupo muscular."),
                    ("A", "Pádel: 2 clases y 1 partido. La semana sin pádel (Vigo, viajes), 3 ratos de 5 repeticiones de 1 minuto fuerte y 2 suaves, en cuesta o en escaleras."),
                    ("A", "2 ratos de 20 minutos de cinta con cuesta y 300 minutos o más en zona activa."),
                    ("A", "Peso cada mañana y cintura el lunes."),
                    ("B", "Legumbre 4 días y avena 4 días o más."),
                    ("B", "Pescado 3 veces. Las semanas sin salmón, 2 cápsulas de omega 3 al día."),
                    ("B", "30 plantas distintas: cuentan fruta, verdura, legumbre, cereal integral, frutos secos, semillas y especias."),
                    ("B", "Brócoli 2 veces, al vapor 3–5 minutos y con una cucharadita de mostaza al servir (el rábano que propone él te sale 43)."),
                    ("B", "Remolacha y granada, en granos y no en zumo, 2 veces cada una: son de tus prioritarios."),
                    ("B", "Tensión en casa, una mañana a la semana: es el primer factor del ictus y no avisa."),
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
                    ("A", "Pantallas en la cama y series después de las 21:30 entre semana. El fútbol del martes es la excepción."),
                    ("A", "Cambiar una sesión de fuerza por más pádel."),
                    ("B", "Entrenar al fallo, y añadir más alta intensidad a los tres días de pádel."),
                    ("B", "Agua fría (ducha o baño) en las 4–6 horas siguientes a la fuerza."),
                    ("B", "Ibuprofeno «por si acaso», antes o después de jugar."),
                    ("B", "Trabajar después de las 19:00 y mirar el correo en la cama."),
                    ("B", "Embutidos, salchichas y beicon, y la carne quemada en la plancha."),
                    ("B", "Mantequilla, nata y aceite de coco."),
                    ("B", "Edulcorantes y emulsionantes durante el mes del intestino: refrescos zero, salsas «sin azúcar», natillas +Proteínas y proteína con sucralosa."),
                    ("B", "Cualquier suplemento que no esté en tu lista: ni quemagrasas, ni berberina, ni «boosters» de testosterona."),
                    ("C", "Enjuague con clorhexidina a diario, salvo que lo mande el dentista."),
                    ("C", "Jabón «antibacteriano» y gel hidroalcohólico a diario, y jabón por todo el cuerpo en más de una ducha al día."),
                    ("C", "El portátil sobre las piernas."),
                    ("C", "Frutos secos o cereales blandos, rancios o con olor a humedad: a la basura."),
                ]),
                dict(h="Nunca: aquí manda tu test, aunque el endocrino lo recomiende", items=[
                    ("✕", "Nueces, almendras y avellanas (y, por prudencia mía, pecanas). Él las pone en casi cada desayuno. Los tuyos: pistachos, cacahuetes naturales y pipas de calabaza."),
                    ("✕", "Café, té verde, matcha y mate (cafeína 50, teína 44). Tus polifenoles: arándanos, granada, aceite de oliva y el cacao de la avena."),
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
                ("500 g", "Carne roja a la semana. Si coinciden guiso de ternera, boloñesa y hamburguesa, la cena fuera, de pescado."),
                ("60 g", "Jamón serrano a la semana: cuenta como carne procesada. La tostada de antes del partido puede ir con huevo cocido."),
                ("5 g", "Sal al día: una cucharadita rasa, contando la de cocinar, la soja y el miso."),
                ("2", "Huevos al día de media. Si el LDL sale alto, se bajan 6 semanas y se repite la analítica."),
                ("8 g", "Cacao al día: el de la avena."),
                ("20 min", "De siesta, y antes de las 16:00."),
                ("1 h", "De diferencia en la hora de levantarte entre el diario y el fin de semana."),
                ("19:00", "Fin del trabajo."),
                ("21:30", "Fin de las pantallas. El martes de fútbol, al acabar el partido."),
                ("1", "Producto con edulcorante al día, pasado el mes del intestino."),
                ("0", "Quemaduras de sol."),
            ],
            fuentes=_f("sQWhdpdV5YQ", "8ESeboDxslc", "DJ0wgkmRISQ", "6vy9dPQYcFY", "3yznvI3c7jI", "SR0BMLd87QI", "35YX6Pq8e6Y", "5ZT418KIGcA",
                       "ok7-K5p1TDQ", "P72Vxlxyzqw", "JIbl3pQpHgI", "IU47_6mH41E", "dhnYDJ4Vz8g", "o-pKuh8To8Q", "d76BQs2VT9w", "e_hP7lkrag8"),
        ),
        semana=[
            ("Lunes", "Pecho (tú solo)", "Cursos a las 6:40 y desayuno a las 7:30. A la hora de siempre, potencia, press pesado y volumen de pecho y tríceps.",
             "Paseo de 15 minutos después de comer y otro después de cenar."),
            ("Martes", "Gimnasio con Indi · Pierna", "Cursos a las 6:40 y desayuno a las 7:30. 08:50, cuádriceps y core, y 20 minutos de cinta inclinada.",
             "Noche de fútbol: a la cama al acabar, como tarde a las 23:30."),
            ("Miércoles", "Sin gimnasio", "Sin madrugar: arriba a las 7:30, cursos y Duolingo de 7:40 a 8:30 y 20 minutos andando a paso vivo.",
             "Sin desayuno. Por la tarde, los pasos que falten hasta 10.000."),
            ("Jueves", "Gimnasio con Indi · Espalda y hombro", "Cursos a las 6:40 y desayuno a las 7:30. 08:50, dominadas, remos, press militar y brazos, y 20 minutos de cinta inclinada.",
             "Cena ligera: mañana tocan pierna y pádel."),
            ("Viernes", "Gimnasio con Indi y clase de pádel", "Cursos a las 6:40 y desayuno a las 7:30. 08:50, peso muerto rumano, hip thrust y core, sin cinta. 13:30, clase de pádel de una hora.",
             "A las 12:30, la fruta de la merienda; la comida, a las 15:00. Cena fuera: proteína con verdura. A dormir, como mucho una hora más tarde."),
            ("Sábado", "Clase de pádel con Indi", "Arriba a las 7:30 como tarde, sin cursos. A las 8:30, la tostada con el cazo de proteína; a las 10:00, la clase.",
             "Compra en Mercadona al salir de la clase. Cena fuera."),
            ("Domingo", "Partido de pádel o descanso activo", "El partido, si sale. Si no, paseo largo de 45–60 minutos por un sitio verde, mejor acompañado. Batch cooking en dos tandas.",
             "Pescado a mediodía y cena ligera. Deja preparada la semana: bolsa del gimnasio, bolsa de pádel, táperes."),
        ],
        semana_nota="Los días con Indi nunca llevan pecho: todo el pecho de la semana va el lunes. La cinta va martes y jueves: el viernes ya hay pierna por la mañana y pádel a mediodía. Los cursos, de lunes a viernes; el Duolingo y la lectura de la noche, los siete días.",
        manana=dict(
            h="Tus mañanas: cursos, Duolingo y desayuno",
            items=[
                "De lunes a viernes: 30 minutos de cursos y 20 de Duolingo antes de cualquier otra cosa. Los cursos son los bloques de estudio de tu calendario, en 30 minutos: 2 horas y media a la semana. Se madruga de lunes a viernes menos el miércoles.",
                "Sábado y domingo no hay cursos. El Duolingo sí, 20 minutos al levantarte: lo he dejado los siete días para no cortar la racha; si lo quieres solo entre semana, se quita.",
                "Primero los cursos, que es lo que más cabeza pide: en la mesa, con temporizador, un solo curso y solo su pestaña abierta. Ni correo ni mensajes hasta acabar.",
                "Después, Duolingo: es lo único que se hace con el móvil antes de salir de casa, y con el «no molestar» puesto.",
                "Los días de gimnasio (lunes, martes, jueves y viernes), el desayuno del menú con el cazo de proteína a las 7:30, sentado y sin pantalla: 80 minutos antes de entrenar, lo justo para que no pese en la sesión. Siempre a la misma hora.",
                "Para que madrugar no salga del sueño, la noche se adelanta media hora: pantallas fuera a las 21:30, en la cama a las 22:15 y luz apagada a las 22:30.",
                "Sábado y domingo puedes levantarte hasta las 7:30.",
                "Lo que cuesta: con el desayuno a las 7:30, de la cena al desayuno pasan 11 horas, no las 12 que pide el endocrino, y esos cuatro días comes en una ventana de 13 horas, no de 12. Es poca diferencia y la decisión es tuya.",
            ],
            libre_h="Noches de fútbol",
            libres=[
                ("Miércoles, sin madrugar", "El martes puedes ver el partido: a la cama al acabar, como tarde a las 23:30. El miércoles te levantas a las 7:30 y los cursos y el Duolingo van de 7:40 a 8:30; como no hay gimnasio, caben igual antes del trabajo."),
                ("Si el partido cae otra noche", "Te acuestas al acabar y al día siguiente te levantas a las 7:15. Si toca gimnasio: desayuno a las 7:30, Duolingo de 7:50 a 8:10 y los cursos de ese día se saltan. Si no toca: como un miércoles."),
                ("Mejor una noche por semana", "Con dos noches cortas la misma semana ya se nota en el gimnasio y en el hambre del día siguiente. La semana que haya dos partidos, siesta de 20 minutos antes de las 16:00 el día después del segundo."),
            ],
        ),
        vigo=dict(
            h="En Vigo: lo mismo, con calistenia a las 12:00",
            items=[
                "Allí no trabajas y no hay gimnasio ni pádel. Lo demás no cambia: las horas de levantarte y de acostarte, los cursos, el Duolingo, el menú, los pasos y la lectura.",
                "Fuerza: los mismos cuatro días, a las 12:00 y con el orden de siempre (potencia, fuerza y volumen), 50–55 minutos. Lunes, empuje: flexiones explosivas, flexiones con mochila y fondos. Martes, pierna: sentadilla con salto y búlgaras con mochila. Jueves, tirón y hombro: dominadas, remo invertido y flexiones en pica. Viernes, glúteo, femoral y core: puente a una pierna, peso muerto a una pierna con mochila y elevaciones de piernas.",
                "En lugar del pádel, intervalos tres tardes (lunes, miércoles y sábado): 5 veces 1 minuto fuerte y 2 suaves, en cuesta o en escaleras.",
                "En lugar de la cinta, 20 minutos de cuesta andando al acabar la calistenia del martes y del viernes.",
                "Desayuno: a las 7:30, como en casa. Con la sesión a las 12:00 también vale a las 10:00, y la noche pasa de 11 a 14 horas sin comer: tú eliges.",
                "El paseo con luz, cuando amanezca: en enero, hacia las 9:00.",
            ],
        ),
        horario=[
            ("06:30", "Arriba", "De lunes a viernes; el miércoles y el fin de semana, a las 7:30 como tarde. Luz fuerte encendida, agua fría en la cara y un vaso grande de agua. El móvil, que duerme fuera del dormitorio, todavía no se mira."),
            ("06:40", "Cursos", "De lunes a viernes, 30 minutos con temporizador: un solo curso, en la mesa, sin correo ni mensajes."),
            ("07:10", "Duolingo", "20 minutos, los siete días. Es lo único del móvil antes de salir de casa, con el «no molestar» puesto."),
            ("07:30", "Desayuno", "Solo los días de gimnasio: el del menú con el cazo de proteína, sentado y sin pantalla. Han pasado 11 horas desde la cena y faltan 80 minutos para entrenar. Los días sin gimnasio, agua."),
            ("07:50", "Luz y paseo", "10–20 minutos andando en la calle en cuanto haya luz; los días de gimnasio, es el camino de ida. Los días sin gimnasio, 20 minutos a paso vivo o subiendo escaleras."),
            ("08:50", "Gimnasio", "Lunes, pecho; martes, jueves y viernes, con Indi. Sesión de 50–55 minutos."),
            ("10:15", "Trabajo", "Alarma cada 45 minutos: 2–3 minutos de pie, con 15–20 sentadillas, un tramo de escaleras o un paseo por casa. Son los 250 pasos por hora que mide Google Health. Botella de agua a la vista."),
            ("13:15", "Comida", "Tu 60 %, sentado, sin móvil y en no menos de 20 minutos. Con ella: la creatina (5 g en un vaso grande de agua, 300–375 ml), la vitamina D y el omega 3. El viernes, a las 15:00, después de la clase de pádel."),
            ("13:45", "Paseo", "15 minutos andando nada más comer: unos 2.000 pasos y la glucosa de la comida mucho más plana."),
            ("16:30", "Merienda", "La del menú. El viernes, su fruta a las 12:30, una hora antes de la clase de pádel, y el resto a media tarde."),
            ("18:00", "Cierre", "Fin del trabajo, o a las 19:00 como muy tarde: ni correo ni mensajes de trabajo a partir de ahí."),
            ("18:30", "Tarde libre", "Recados andando, los pasos que falten hasta 10.000 y vida social. El pádel no va por la tarde: viernes a las 13:30, sábado a las 10:00 y el partido, el domingo."),
            ("20:00", "Cena", "Ligera y a la misma hora. De postre, los 2 kiwis de la prueba de sueño. Es lo último del día: nada de picar después."),
            ("20:30", "Paseo", "15 minutos después de cenar. Último vaso de agua antes de las 21:00, para no levantarte de noche."),
            ("21:00", "Ducha caliente", "15 minutos de agua caliente (o baño): al salir baja la temperatura del cuerpo, y esa bajada es la señal de sueño. Solo agua: el jabón, en la ducha de después de entrenar."),
            ("21:30", "Pantallas fuera", "Antes, 5 minutos apuntando en papel lo pendiente de mañana y dejando listo el curso que toca. Luz baja. El magnesio, si lo tomas."),
            ("21:45", "Lectura", "Libro en papel, mejor novela, hasta apagar la luz: 45 minutos, los últimos ya en la cama. Las noches que acaban tarde (el fútbol del martes, las cenas fuera), 15 minutos antes de dormir."),
            ("22:15", "A la cama", "Habitación fresca (18–19 °C) y a oscuras; tapones si hay ruido. Luz apagada a las 22:30: ocho horas en la cama para dormir siete y media."),
        ],
        fuerza=dict(
            intro="Cuatro sesiones de 50–55 minutos, siempre en este orden: lo rápido primero, lo pesado después y el volumen al final. Si los días con Indi la rutina la marca otra persona, quédate con el orden y con las series de la semana; los ejercicios se pueden cambiar por otros del mismo tipo.",
            bloques=[
                ("Cómo es cada sesión", [
                    "Calentamiento, 5 minutos: remo o bici suave y dos series ligeras del primer ejercicio.",
                    "Potencia, 5–7 minutos: un ejercicio, 3 series de 5 repeticiones con poco peso (30–50 % de tu máximo) y a la máxima velocidad al subir. 90 segundos de descanso. Si la repetición sale lenta, la serie se acaba.",
                    "Fuerza, 15 minutos: uno o dos ejercicios grandes, 3 series de 4–6 repeticiones con un peso con el que no saldrían más de 8. Descanso de 2–3 minutos.",
                    "Volumen, 20 minutos: 3–4 ejercicios, 2–3 series de 8–15 repeticiones, parando 2–3 antes del fallo y bajando en 2–3 segundos. Descanso de 60–90 segundos.",
                ]),
                ("Lunes · Pecho y tríceps (tú solo)", [
                    "Potencia: flexiones explosivas o press de banca al 40 %, 3 × 5.",
                    "Fuerza: press de banca, 3 × 4–6.",
                    "Volumen: press inclinado con mancuernas 3 × 8–12; fondos en paralelas o flexiones con lastre 3 × 8–12; cruces en polea o aperturas 3 × 12–15; extensión de tríceps en polea 2 × 10–15.",
                    "Son 12 series de pecho: las de toda la semana, porque no vuelves a tocarlo.",
                ]),
                ("Martes · Pierna (cuádriceps) y core", [
                    "Potencia: salto al cajón bajo o sentadilla con salto, 3 × 5.",
                    "Fuerza: sentadilla o prensa, 3 × 4–6.",
                    "Volumen: sentadilla búlgara 3 × 8–10 por pierna; extensión de cuádriceps 2 × 12–15; gemelo 3 × 10–15; press Pallof 3 × 10 por lado y plancha lateral 2 × 30–40 segundos.",
                    "Al acabar: 20 minutos de cinta con cuesta (10–12 % a 5 km/h), sin agarrarte.",
                ]),
                ("Jueves · Espalda, hombro y bíceps", [
                    "Potencia: lanzamiento de balón medicinal contra el suelo o remo explosivo con poco peso, 3 × 5.",
                    "Fuerza: dominadas con lastre (o jalón pesado) 3 × 4–6 y press militar 3 × 5–6.",
                    "Volumen: remo con barra o con mancuerna 3 × 8–10; remo en polea baja 3 × 10–12; elevaciones laterales 3 × 12–15; face pull 2 × 15; curl de bíceps 2 × 10–12.",
                    "Al acabar: 20 minutos de cinta con cuesta.",
                ]),
                ("Viernes · Glúteo, femoral y core", [
                    "Potencia: swing con pesa rusa de 12–16 kg, 4 × 5.",
                    "Fuerza: peso muerto rumano, 3 × 5–6.",
                    "Volumen: hip thrust 3 × 8–12; curl femoral 3 × 10–12; zancadas hacia atrás 2 × 10 por pierna; elevaciones de piernas colgado 3 × 10–15 y rotaciones en polea 2 × 12 por lado.",
                    "Sin cinta: a las 13:30 tienes la clase de pádel.",
                ]),
                ("Cómo progresar", [
                    "A la semana salen 12 series de pecho, 11 de espalda, 8 de hombro y más de 16 de pierna: por encima de las 10 que pide la guía para ganar músculo.",
                    "Apunta peso y repeticiones. Cuando llegues al tope de repeticiones en todas las series y te sobren 2, sube el peso.",
                    "Nunca al fallo: no da más músculo ni más fuerza y te quita la sesión siguiente.",
                    "En déficit, el objetivo es mantener o subir los pesos. Si bajan dos sesiones seguidas, es la señal de freno.",
                    "En Vigo o de viaje, sin gimnasio: calistenia a las 12:00 con el mismo orden (flexión explosiva, dominadas y búlgaras con mochila, y el volumen de siempre). El detalle, en «En Vigo».",
                ]),
            ],
            fuentes=_f("r_qn1LmtffY", "tNwmrucgCVI", "HuqlaRRQgGs", "P04Ilq92aDw", "wMIlL824Ses", "i24pOqZbVUw"),
        ),
        secciones=[
            dict(h="Cardio suave: lo que quema la grasa que mueve el pádel", items=[
                "Martes y jueves, 20 minutos de cinta con cuesta al acabar el gimnasio. Con más del 11 % de pendiente se gasta en unos 38 minutos lo mismo que con 10.000 pasos.",
                "Domingo sin partido: el paseo largo, o 40–50 minutos de carrera suave, a un ritmo al que puedas hablar.",
                "El pádel hace de trabajo de intensidad. Lo suave de después (el paseo de vuelta o 15 minutos andando) es lo que gasta la grasa que moviliza el esfuerzo fuerte.",
                "Si llueve: 30 minutos andando, alternando 3 minutos rápido y 3 despacio, cinco veces.",
                "Para la grasa visceral pide alta intensidad 3 días por semana (5 veces 1 minuto por encima del 80 % de tu pulso máximo, con 2 minutos suaves). Tus tres días de pádel ya lo son: no añadas más. Solo las semanas sin pádel, ese esquema en cuesta o en escaleras.",
                "Lo suave no genera deuda: andar deprisa se puede hacer a diario, también después de una sesión dura. De sus cinco errores, el primero fue entrenar siempre a tope sin esa base.",
            ], fuentes=_f("P04Ilq92aDw", "y7_qy76qVms", "i24pOqZbVUw", "DJ0wgkmRISQ", "sQWhdpdV5YQ", "ClUrWefSs6c", "35YX6Pq8e6Y")),
            dict(h="Pádel", items=[
                "Dos clases y un partido: viernes a las 13:30, sábado a las 10:00 con Indi y, el domingo, el partido. Es tu cardio de intensidad y, además, tu vida social, que en la lista del endocrino contra el estrés va la tercera, por delante de cualquier suplemento.",
                "Antes de jugar: el viernes, la fruta de la merienda a las 12:30 y la comida al acabar, a las 15:00; el sábado, la tostada con el cazo de proteína a las 8:30. La tostada lleva 20 g de jamón serrano y va antes del partido y, de momento, también antes de la clase del sábado: la de la clase es lo primero que se quita si hay que recortar.",
                "Lo ideal es terminar 4 horas antes de acostarte: con las clases a mediodía y por la mañana, de sobra. El partido del domingo, por la mañana o a primera hora de la tarde: el lunes se madruga.",
                "Agua: medio litro antes y otro medio por cada hora de partido.",
                "Si un día duele algo, paracetamol antes que ibuprofeno, y nunca ibuprofeno «por si acaso» antes de jugar ni justo después de sudar mucho: lo dicen el vídeo del riñón y el del colágeno.",
            ], fuentes=_f("OPQvgJTS_Ik", "Jnuc7E_xCvU", "JIbl3pQpHgI", "HuqlaRRQgGs")),
            dict(h="Moverte durante el día", items=[
                "Pasos: 10.000 al día, repartidos en tres ratos (al levantarte, después de comer y después de cenar). Para la salud bastan 7.000 y los 10.000 son un eslogan, pero tú buscas gasto: cada 2.000 pasos son unas 80–100 kcal.",
                "Cada 45 minutos sentado, 2–3 minutos de pie. Trabajar 8–10 horas sentado es un riesgo aunque entrenes. En Google Health es el dato «horas con 250 pasos»: el objetivo es 8 de las 9.",
                "Escaleras siempre, de subida y de bajada: 3–6 pisos al día (50–100 escalones). Pisa con toda la planta y, al bajar, mira el escalón, no el móvil.",
                "Test de los 4 pisos: 60 escalones seguidos, deprisa pero sin correr. Menos de 60 segundos está muy bien; en forma, menos de 45. Apúntalo hoy y repítelo en dos meses.",
                "Más de la mitad del movimiento del día, antes de comer: quien se mueve por la mañana duerme mejor.",
            ], fuentes=_f("i24pOqZbVUw", "74Sl_6IlrZ4", "tNwmrucgCVI", "qpRLnXQ4G90", "P72Vxlxyzqw", "o-pKuh8To8Q")),
            dict(h="Sueño", items=[
                "Horario fijo: 22:30–06:30, y 7 horas y media dormido. Es tu mayor margen de mejora: súbelo 15 minutos cada semana hasta llegar. El sábado y el domingo, levántate como mucho a las 7:30 aunque te acuestes tarde, y si hace falta, siesta de 20 minutos. La noche del martes es la del fútbol: 23:30–07:30, las mismas 8 horas en la cama, una hora más tarde.",
                "Acostarte media hora antes vale más que cualquier suplemento: quien duerme 2 horas menos de lo que necesita sigue perdiendo peso, pero casi todo es músculo. Por eso el madrugón de los cursos se paga acostándote antes, no durmiendo menos: si una noche te acuestas tarde, a la mañana siguiente manda el sueño.",
                "Entreno intenso, terminado 4 horas antes de dormir. Por eso viene tan bien el gimnasio de las 8:50.",
                "Vitamina D por la mañana o a mediodía, nunca en el pastillero de la noche.",
                "La ducha fría, si la quieres, por la mañana y nunca después de la sesión de fuerza: no hace perder grasa y puede frenar el músculo. No hace falta.",
                "Si un día no hay manera de dormir, levántate, haz algo tranquilo y aguanta al día siguiente sin siesta larga: esa noche duermes.",
                "Prueba de 4 semanas: 2 kiwis de postre en la cena. Son tu fruta del día, no fruta de más, y el kiwi es de tus prioritarios. En el estudio que comenta, 15 deportistas durmieron casi una hora más, pero es un estudio flojo, sin grupo de control: mídelo tú en Google Health y, si no cambia nada, vuelve a tu fruta de siempre.",
                "La avena de cena juega a favor: los hidratos de la cena ayudan a dormirse antes, y la avena es de los alimentos con melatonina.",
                "El móvil duerme fuera del dormitorio. Antes de entrar, 5 minutos apuntando en papel lo pendiente de mañana.",
                "Si roncas con pausas (te lo dirá quien duerme contigo), al médico: la apnea roba el sueño profundo, que es el que limpia el cerebro.",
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
                "Más potasio y menos sodio: fruta y verdura en cada comida y poca sal añadida. Es la pareja que más pesa en la tensión.",
            ], fuentes=_f("tNwmrucgCVI", "rIlxckCluXc", "SnBzC_kcT60", "DJ0wgkmRISQ", "ok7-K5p1TDQ", "HuqlaRRQgGs", "JIbl3pQpHgI", "ClUrWefSs6c", "5ZT418KIGcA")),
            dict(h="Grasa visceral: sus 7 pasos y cómo los cumples", items=[
                "Es la grasa de dentro del abdomen, la que más pesa en el riesgo del corazón y la que mide la cintura. Su plan es de 8 semanas como mínimo; el tuyo, de 12.",
                "1. Azúcar fuera y proteína arriba (pide 1,3 g por kilo): hecho, vas a 1,9.",
                "2. Comer dentro de 12 horas: los días de gimnasio, de 7:30 a 20:30, son 13, una más de lo que pide, por desayunar antes de entrenar; los demás, 7 u 8.",
                "3. Grasa saturada al mínimo: en tus recetas no hay mantequilla, nata ni quesos curados. Queda vigilar las dos cenas fuera.",
                "4. 20 g de fibra soluble al día: avena, lino, legumbre, fruta entera y, si tu médico lo ve bien, psyllium.",
                "5. Alta intensidad 3 días: tus dos clases y tu partido de pádel.",
                "6. Berberina: fuera. No da dosis y tu plan no la necesita.",
                "7. Fármacos (semaglutida y similares): los pone como último escalón y con receta. No es tu caso; se habla con el médico.",
            ], fuentes=_f("sQWhdpdV5YQ", "gJbuSRykwmk", "wMIlL824Ses")),
            dict(h="Matices en tus recetas", items=[
                "Avena de cena: añade una cucharada de lino molido (10 g) y, si hay, un puñado de arándanos o frambuesas. Con sus 70 g de avena ya tienes el betaglucano del día.",
                "Batido de la merienda: con kéfir en vez de leche y 150 g de arándanos congelados en vez del plátano, es tu fermentado y tus polifenoles del día, con las mismas calorías.",
                "Meriendas de natillas +Proteínas: durante el mes del intestino, yogur natural o kéfir con la misma fruta y las pipas.",
                "Platos con salsa barbacoa o ketchup «sin azúcar» (solomillos a la barbacoa, crispy chicken): llevan edulcorantes. Durante ese mes, tomate triturado con pimentón ahumado y un chorrito de vinagre.",
                "Táperes de arroz, pasta y patata: no cambies nada. Cocinados el domingo y enfriados en la nevera, ya llevan almidón resistente.",
                "Media ración de legumbre dos días más por semana, como guarnición: 100 g de garbanzos o lentejas de bote en lugar de la mitad del arroz, la pasta o el pan. Si no quieres tocar tu norma de no repetir legumbre, guisantes o edamame hacen el mismo papel.",
                "Carrilleras, estofado y caldos: son tu glicina para tendones y piel. No hace falta colágeno en polvo.",
                "Cenas fuera: proteína con verdura; los fritos y los quesos, para compartir.",
            ], fuentes=_f("6vy9dPQYcFY", "3yznvI3c7jI", "SR0BMLd87QI", "IU47_6mH41E", "HuqlaRRQgGs")),
            dict(h="Para añadir a tu compra", items=[
                "Kéfir de leche natural, sin azúcar: 1,4 kg a la semana (200 g al día).",
                "Arándanos congelados: 1 kg a la semana.",
                "Pistachos o cacahuetes naturales, sin freír y sin sal: 140 g a la semana.",
                "Lino molido: un paquete dura un mes. Guárdalo en la nevera.",
                "Manzanas y kiwis o naranjas: una pieza de cada al día.",
                "Psyllium (cáscara de ispágula) en polvo, sin sabor ni edulcorante: en farmacia o herbolario, cuando lo hayas hablado con tu médico.",
                "Proteína whey de sabor neutro, sin edulcorantes ni lecitina de soja, para el mes del intestino.",
                "No lo he metido en la lista de la compra compartida con Indi: es solo tuyo.",
            ], fuentes=[]),
            dict(h="Los días sin desayuno: una propuesta", items=[
                "Hoy, los tres días sin gimnasio comes de 13:15 a 20:45: una ventana de 7–8 horas. El endocrino dejó el ayuno: los datos nuevos (estudios de observación) apuntan a que lo mejor son 10–12 horas de ventana, y los ensayos, a que comer en menos de 8 hace perder músculo si no se acompaña de fuerza y de proteína alta.",
                "Tú sí lo acompañas (4 días de fuerza y 1,9 g de proteína por kilo), así que tu esquema vale tal como está.",
                "Si quieres afinarlo sin sumar calorías: los días sin gimnasio, toma uno de los dos cazos de proteína a las 10:30 con una fruta. Quedan tres tomas de proteína y una ventana de 10 horas. Tú decides: no lo he cambiado en tu plan.",
                "La nutricionista a la que entrevista va más lejos: tres comidas al día sin saltarse ninguna, y no tener hambre por la mañana lo lee como señal de estrés. Es experiencia de consulta, sin estudios, pero apunta en la misma dirección que el cazo de las 10:30.",
            ], fuentes=_f("iEbWjTQ_O4M", "rIlxckCluXc", "gQ687j1SB_8", "35YX6Pq8e6Y")),
            dict(h="Estrés y cabeza", items=[
                "Su ranking contra el estrés crónico: ejercicio (9,8 sobre 10), sueño (9,5) y gente (9). Los goteros, los adaptógenos y el frío quedan muy por debajo.",
                "Naturaleza: 20 minutos andando entre árboles bajan el cortisol más que los mismos 20 minutos por una avenida. Es el paseo del domingo.",
                "Antes de una reunión difícil: 5 minutos respirando 5 segundos al coger aire y 5 al soltarlo.",
                "Beber poco alarga la respuesta de cortisol: no bajes de 1,5 litros; lo normal para ti son 2–2,5 entre bebida y comida, más lo del pádel. La orina, amarillo pálido.",
                "Leer en papel cada noche, de 21:45 a 22:30, es a la vez tu gimnasio de concentración y tu señal de sueño.",
                "El cortisol no hay que bajarlo, hay que ordenarlo: alto al despertar (luz, agua fría en la cara, moverte) y bajo de noche (luz baja, papel, ducha caliente).",
                "Para cortar un pico de tensión: coge aire rápido por la nariz y suéltalo muy despacio por la boca, cinco veces.",
                "Una cosa cada vez. Sin atención no se graba el recuerdo: cierra las pestañas que no toquen y deja el móvil fuera de la mesa en los bloques de trabajo.",
                "Usa la inteligencia artificial y el GPS, pero no para todo: lo que nunca haces de memoria se desentrena. El estudio que cita sobre la IA es preliminar; la idea, razonable.",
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
                "El deseo es un marcador de salud. Si baja mientras pierdes peso, es señal de freno, no de suplemento.",
                "Calor fuera: ni portátil sobre las piernas ni ropa interior muy ajustada.",
                "Maca, arginina, ginseng, fenogreco y tribulus: él mismo dice que ayudan «un poco» y solo sobre una buena base. Fuera.",
            ], fuentes=_f("wMIlL824Ses", "WCp7vPK7nDI", "dhnYDJ4Vz8g", "o-pKuh8To8Q")),
        ],
        planes=[
            dict(h="Colesterol: plan de 8 semanas", intro="Según el endocrino, el LDL solo baja de una forma: que el hígado abra más receptores de LDL. Con comida se consigue entre un 15 y un 30 % como mucho; lo demás es genética y, si hace falta, medicación que decide tu médico. En el otro vídeo cuenta que la placa de las arterias deja de crecer, e incluso retrocede, con el LDL mantenido por debajo de 70; tu objetivo concreto lo pone tu médico según tu riesgo.", pasos=[
                ("Semana 0", "Analítica de partida: LDL, ApoB, lipoproteína (a) —basta una vez en la vida— y TSH. Dile a tu médico que tomas creatina."),
                ("Cada día", "Fibra soluble, que es lo que más receptores abre. Los días de avena de cena ya llevas 3 g de betaglucano. El resto de días, psyllium: 5 g en un vaso grande de agua antes de la comida; a las dos semanas, otros 5 g antes de la cena. Es una propuesta: coméntala con tu médico."),
                ("Cada día", "20 g de pistachos o de cacahuetes naturales (unas 115 kcal: quítalas del pan de la cena). Un puñado de 30 g al día baja unos 5 puntos; con 20 g, algo menos."),
                ("Cada semana", "Legumbre 4 días: las 2 comidas del menú y, otros 2 días, media ración (100 g cocidos de garbanzos o lentejas de bote, enjuagados) en lugar de la mitad del arroz, la pasta o el pan."),
                ("Ya lo haces", "Cocinas con aceite de oliva y en tus recetas no hay mantequilla, nata ni quesos curados. Lo que queda por vigilar son las dos cenas fuera (fritos, quesos, hamburguesas) y el embutido: el jamón, de vez en cuando."),
                ("De regalo", "Cada kilo que pierdes baja más o menos 1 punto de LDL, y entrenar, unos 7. Tus 7–8 kilos pendientes cuentan casi tanto como todo lo anterior."),
                ("Semana 8", "Repite la analítica y decide con tu médico. Con LDL de 190 o más, o la lipoproteína (a) alta, hay que mirar si es de familia."),
                ("No", "Levadura roja de arroz (es una estatina sin control de dosis), aceite de coco, y vitamina K2 o infusiones «para limpiar las arterias»."),
            ], fuentes=_f("6vy9dPQYcFY", "O9f8i9H5gzE", "DJ0wgkmRISQ", "rIlxckCluXc")),
            dict(h="Intestino: plan de 4 semanas", intro="Para gases y heces sueltas sin un diagnóstico detrás, el endocrino propone quitar durante un mes lo que agrede al intestino y darle polifenoles, fibra, 12 horas de descanso por la noche y fermentados. Lo he pasado por tu test: sin chucrut (la col te sale 42), sin nueces y sin café.", pasos=[
                ("Semana 1", "Fuera edulcorantes y emulsionantes durante 4 semanas: proteína whey sin edulcorar (casi todas las de sabor llevan sucralosa o acesulfamo, y muchas, lecitina de soja, que en tu test sale 45) y nada de refrescos zero. Mira la etiqueta de las natillas +Proteínas, de las salsas «sin azúcar» y de las tortillas de trigo: lo que lleve edulcorantes o emulsionantes (E-466, E-471, E-415), fuera este mes. Las natillas pasan a ser kéfir o yogur natural con la misma fruta y las pipas."),
                ("Semana 1", "Kéfir de leche, 200 g al día, y 150 g de arándanos (congelados valen igual). Caben en el batido de la merienda: kéfir en vez de leche y arándanos en vez de plátano."),
                ("Semana 2", "Sube 5 g de fibra: una manzana con piel y un kiwi o una naranja enteros al día (cuenta la fruta que ya lleva tu merienda), y una cucharada de lino molido en la avena o en el yogur."),
                ("Semana 3", "Otros 5 g: el psyllium del plan de colesterol y la media ración de legumbre."),
                ("Semana 4", "Otros 5 g: los pistachos, y el arroz y la patata de los táperes, que al enfriarse en la nevera ya forman almidón resistente. Objetivo: unos 40 g de fibra al día."),
                ("Siempre", "Nada después de la cena. Los días de gimnasio pasan 11 horas hasta el desayuno de las 7:30 (el vídeo pide 12: es lo que cuesta desayunar antes de entrenar); el resto de días, 16 o más. Comer sentado, despacio y sin móvil."),
                ("Siempre", "La creatina, disuelta en un vaso grande y recién hecha: tomada con poca agua da justo estos síntomas."),
                ("Si no mejora", "Si la fibra te hincha, quédate una semana más en ese escalón antes de subir. Y si a las 4 semanas sigue igual, o hay sangre, fiebre, pérdida de peso sin buscarla o te despierta de noche, al médico de digestivo. Esto último lo añado yo: el vídeo no habla de cuándo consultar."),
            ], fuentes=_f("3yznvI3c7jI", "IU47_6mH41E", "SR0BMLd87QI", "ONelPVEtN3Q", "SnBzC_kcT60")),
        ],
        suplementos=[
            ("Creatina", "Misma dosis (5 g), nueva pauta: todos los días con la comida de mediodía, disuelta en 300–375 ml de agua y recién hecha. Ni en zumo ni preparada de antes.", "Cambio de pauta"),
            ("Proteína whey", "Durante el mes del intestino, sin edulcorantes ni lecitina de soja (sabor neutro, o aislada si la leche te sienta regular).", "Cambio de producto"),
            ("Vitamina D3", "Sigue con 1.000–2.000 UI a mediodía y pide la 25-OH vitamina D y el calcio. El endocrino apunta a 40–60 ng/mL, que suele pedir 2.000–4.000 UI al día; las guías oficiales se conforman con 20–30. No subas de 2.000 sin analítica.", "Con tu médico"),
            ("Psyllium", "5 g antes de la comida; a las dos semanas, 5 g también antes de la cena. Siempre con un vaso grande de agua y separado 2 horas de cualquier medicamento.", "Propuesta nueva, con tu médico"),
            ("Omega 3 y magnesio", "Como están. El magnesio hace falta para activar la vitamina D, pero con legumbres, pipas de calabaza y cacao no te falta.", "Sin cambios"),
            ("Melatonina", "Solo si hay que recolocar el horario: 1 mg una hora antes de acostarte, unas semanas. Más de 2 mg es medicamento con receta.", "Opcional"),
            ("No", "Zinc (54 en tu test) ni vitamina K2 «para acompañar» la vitamina D; L-teanina con cafeína, matcha o té verde (cafeína 50, teína 44); ashwagandha, rodiola y otros adaptógenos; NAC; berberina; bicarbonato; espermidina o urolitina; levadura roja de arroz; goteros de NAD; cereza ácida; colágeno, niacinamida, Polypodium y silicio para la piel; maca, arginina, ginseng, fenogreco y tribulus; selenio y yodo aparte (bastan la sal yodada y el pescado).", "Fuera, con su motivo en la documentación"),
        ],
        analiticas=[
            ("Para pedir ahora", [
                "Colesterol: LDL, HDL, triglicéridos, ApoB y lipoproteína (a).",
                "Tiroides: TSH.",
                "Azúcar: glucosa y hemoglobina glicosilada.",
                "Hígado: transaminasas y plaquetas (con la edad dan el índice FIB-4; las transaminasas normales no descartan hígado graso).",
                "Riñón: creatinina y filtrado, y albúmina en orina. La creatina sube la creatinina sin dañar el riñón: si el filtrado sale bajo, se confirma con cistatina C.",
                "Vitamina D (25-OH) y calcio.",
                "Hemograma y ferritina. La vitamina B12, solo si tomas omeprazol o metformina de forma habitual o notas hormigueos.",
            ]),
            ("En casa", [
                "Tensión, una mañana a la semana: sentado, tres tomas; se descarta la primera y se hace la media de las otras dos. Objetivo, por debajo de 130/80.",
                "Pulso en reposo (lo da el reloj): si sube 5–10 pulsaciones sobre tu media varios días, estás recuperando mal.",
                "Cintura, una vez al mes: por debajo de 102 cm es lo mínimo; cuanto más baje, menos grasa visceral.",
                "Test de los 4 pisos y sentadillas en 30 segundos, cada dos meses.",
                "Peso: la media de la semana, como ya haces.",
            ]),
            ("Cuándo repetir", [
                "Colesterol, a las 8 semanas del plan. Vitamina D, a los 3 meses de cualquier cambio de dosis. Riñón, una vez al año.",
                "Testosterona, solo si hay síntomas (menos deseo, menos erecciones matutinas): en ayunas y antes de las 10:00. Lo que la sube de verdad es perder grasa visceral, dormir y la fuerza pesada.",
            ]),
            ("Cuándo no esperar", [
                "Media cara caída, un brazo que no responde o el habla rara, aunque se pase en 15 minutos: 112, diciendo la hora a la que empezó. Nada por la boca, tampoco aspirina.",
                "Dolor fuerte y repentino en un testículo: a urgencias antes de 4–6 horas.",
                "Erecciones peores durante meses: al médico, y que mire también el corazón; suele avisar unos años antes.",
                "Hormigueo en manos o pies que no se va: pide la vitamina B12.",
                "Sangre en las heces, fiebre o pérdida de peso sin buscarla: al médico de digestivo.",
            ]),
        ],
        fuera=[
            ("Café, té verde, matcha y L-teanina con cafeína", "La cafeína te sale 50 y la teína 44. Su truco del café de filtro para el colesterol no te hace falta."),
            ("Nueces, almendras y chucrut", "Fuera por tu test. En su lugar: pistachos, cacahuetes y pipas de calabaza; kéfir y yogur."),
            ("Reducir la proteína 1–2 días por semana", "Lo propone para la autofagia, pero choca con ganar músculo en déficit. Para cuando estés en mantenimiento."),
            ("Ayuno 16/8 más estricto", "Él mismo lo ha dejado. Tus 11 horas de noche los días de gimnasio, y más el resto, ya dan casi todo lo que busca para el intestino."),
            ("Sauna 3–5 veces por semana", "No tienes; la ducha caliente de antes de dormir hace el papel para el sueño."),
            ("Baños de hielo, mazas, estimulador del nervio vago, colchón", "No hacen falta para tu objetivo, y todos llegan con patrocinio o código de descuento."),
            ("Bicarbonato antes de entrenar", "Mucho sodio y muchos problemas digestivos para un beneficio que el pádel no aprovecha."),
            ("Tadalafilo, estatinas, testosterona, semaglutida", "Son medicamentos: los cuenta bien, pero se hablan con tu médico, no se sacan de un vídeo."),
            ("Más alta intensidad (HIIT 3 días) y 2 horas de cardio suave", "Tus tres días de pádel ya son la intensidad, y lo suave lo ponen la cinta y los paseos. Con 800 kcal de déficit, añadir más es lo que él mismo llama su peor error."),
            ("Brotes de brócoli crudos casi a diario; té verde o mate entre horas", "Brócoli al vapor con mostaza dos veces por semana; el té y el mate, fuera por tu test."),
            ("Suplementos para la piel y para el deseo", "Colágeno, niacinamida, Polypodium, silicio, maca, arginina, ginseng: efectos pequeños según él mismo, y varios llegan con su marca o su máster detrás."),
            ("Berberina y NAC", "Las nombra sin dosis. La primera actúa como un medicamento para el azúcar: si un día hiciera falta, lo decide tu médico."),
        ],
        doc=[("Síntesis por temas", REPO + "endocrino/SINTESIS.md"), ("Los 61 vídeos, uno a uno", REPO + "endocrino/VIDEOS.md")],
    )


def rutina_md():
    r = rutina()
    enl = lambda fs: "*Vídeos: " + " · ".join(f"[{n}]({u})" for n, u in fs) + ".*"
    out = [f"# {r['titulo']}", "",
           "*Lo genera `generador/gen_md.py` a partir de `generador/rutina.py`. Lo mismo, en la pestaña «Rutina» de la página del mes. "
           "De dónde sale cada cosa: [`endocrino/SINTESIS.md`](endocrino/SINTESIS.md) y [`endocrino/VIDEOS.md`](endocrino/VIDEOS.md).*", ""]
    out += [f"> {t}" for t in r["intro"][:1]] + [">"] + [f"> {t}" for t in r["intro"][1:2]] + [">"] + [f"> {t}" for t in r["intro"][2:]] + [""]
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
