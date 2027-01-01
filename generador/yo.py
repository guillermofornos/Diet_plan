"""Plan personal de Guillermo (23 de noviembre de 2026; objetivo y días de entreno, del 29 de diciembre).

Come el 60 % de la comida y la cena que se cocina para los dos (Indi, el 40 %) y solo desayuna los días de gimnasio.
Entrena 4 días de gimnasio (lunes, pecho por su cuenta; martes, jueves y viernes a las 8:40 con Indi, sin pecho) y juega al
pádel 2 clases y 1 partido a la semana. Su plan de comida va por tipo de día (gimnasio, pádel o sin entreno); la semana, las
sesiones y el sueño están en `rutina.py` (pestaña «Rutina» y `RUTINA_SEMANAL.md`).
"""
from plan import R, NO_PLATO, macros_receta, con_yogur, CICLO, CENA_POR_DEFECTO, SEMANALES

REPARTO = 0.6                 # su parte de la comida y la cena
FACTOR = REPARTO * 2          # las recetas tienen las kcal por persona (el 50 %)
BATIDO = (120, 24)            # 1 cazo de proteína whey (30 g)
YOGUR = (62, 12)              # 1 yogur +Proteínas natural (120 g): con la avena de la cena los días de gimnasio, uno para cada uno (plan.con_yogur)
PREPADEL = (178, 6)           # 1 tostada integral (50 g) con medio plátano, antes del pádel (hasta el 1 de enero de 2027, con jamón serrano)


def _m(k):
    kc, p, _, _ = macros_receta(R[k])
    return kc, p


def dia_yo(fila, yogur=False):
    """Kcal y proteína de Guillermo un día del menú, según lo que entrene.
    Sin entreno y con pádel: sin desayuno y 2 cazos de proteína (el miércoles y el domingo sin partido, uno a las 10:30). Con gimnasio: el desayuno del menú y 1 cazo.
    `yogur`: la cena es la avena y ese día lleva su yogur (va entero, uno para cada uno, no al 60 %)."""
    d, c, me, ce = fila
    k = p = 0.0
    partes = {}
    for slot, key in (("Comida", c), ("Cena", ce)):
        if key not in NO_PLATO:
            kc, pr = _m(key)
            partes[slot] = round(FACTOR * kc)
            k += FACTOR * kc; p += FACTOR * pr
    kc, pr = _m(me); k += kc; p += pr
    if yogur: k += YOGUR[0]; p += YOGUR[1]; partes["Cena"] += YOGUR[0]
    wm = int(any(i == "whey" for _, ings in R[me]["grupos"] for i, _q, _t in ings))   # merienda de batido: va aparte de sus cazos
    dk, dp = _m(d)
    base, base_p = k, p                      # su 60 % de comida y cena + la merienda, sin desayuno ni batidos
    indi = indi_p = 0.0                      # Indi: el 40 %, con su desayuno y su merienda
    for key in (c, ce):
        if key not in NO_PLATO:
            kc2, pr2 = _m(key); indi += (2 - FACTOR) * kc2; indi_p += (2 - FACTOR) * pr2
    kc2, pr2 = _m(me); indi += kc2 + dk; indi_p += pr2 + dp
    if yogur: indi += YOGUR[0]; indi_p += YOGUR[1]
    sin = (k + 2 * BATIDO[0], p + 2 * BATIDO[1])
    padel = (sin[0] + PREPADEL[0], sin[1] + PREPADEL[1])
    gym = (k + BATIDO[0] + dk, p + BATIDO[1] + dp)
    return dict(sin=round(sin[0]), sin_p=round(sin[1]), padel=round(padel[0]), padel_p=round(padel[1]),
                gym=round(gym[0]), gym_p=round(gym[1]), desayuno=round(dk), partes=partes,
                fuera=ce in NO_PLATO, base=round(base), base_p=round(base_p), des=round(dk), des_p=round(dp),
                indi=round(indi), indi_p=round(indi_p), wm=wm)


def medias(semanas):
    """Media de kcal y proteína por tipo de día (solo días con comida y cena en casa)."""
    ds = [dia_yo(f, con_yogur(s, i)) for s in semanas for i, f in enumerate(s["filas"]) if f[1] not in NO_PLATO and f[3] not in NO_PLATO]
    med = lambda k: round(sum(d[k] for d in ds) / len(ds))
    return {k: med(k) for k in ("sin", "sin_p", "padel", "padel_p", "gym", "gym_p")}


def redondea(v, paso=50):
    return int(round(v / paso) * paso)


def miles(v):
    return f"{v:,}".replace(",", ".")


def plan_yo(semanas):
    m = medias(semanas)
    gym, padel, sin = (miles(redondea(m[k])) for k in ("gym", "padel", "sin"))
    return dict(
        titulo="Tu plan, Guillermo",
        intro=[
            "Objetivo: 14 % de grasa a finales de marzo (unos 79–80 kg) sin perder músculo. Punto de partida, el 23 de noviembre: 88,7 kg y 23,1 % de grasa.",
            "Hace falta perder unos 0,75 kg por semana: es el tope de lo que se puede sin perder músculo. Las cantidades de comida no cambian; lo que falta sale del fin de semana, de moverte más y de dormir. El detalle, semana a semana, en la pestaña Rutina.",
        ],
        cifras=[("Proteína", "≈170 g al día"), ("Con gimnasio", f"≈{gym} kcal"), ("Con pádel", f"≈{padel} kcal"), ("Sin entreno", f"≈{sin} kcal")],
        secciones=[
            ("Tu parte del menú", [
                "Comida y cena: el 60 % de lo que se cocina para los dos, también el pan y la patata. Indi, el 40 %. De cada 5 cazos, 3 son tuyos.",
                "Desayuno: solo los días de gimnasio. El miércoles y el domingo sin partido, lo primero es a las 10:30: 1 cazo de proteína con el kiwi de la merienda.",
                "Merienda: la del menú, todos los días.",
                "En cada día del menú tienes tus kcal y lo que cambian según entrenes.",
            ]),
            ("Días de gimnasio (lunes, martes, jueves y viernes)", [
                "El desayuno del menú, a las 7:45: después del estudio y antes del Duolingo y del gimnasio (8:40). Si te pesa al entrenar, deja la tostada para la vuelta.",
                "Con él, 1 cazo de proteína (con agua, con leche o dentro del batido del desayuno).",
                "Si la cena es la avena, con ella un yogur +Proteínas natural, sin sabor: eran los días con menos proteína. Ya está sumado en tus kcal del día y en la lista de la compra, que lo pone en packs de 4.",
                "El viernes hay, además, clase de pádel a las 13:30: a las 12:30, la fruta de la merienda; la comida, al acabar (15:00), y el resto de la merienda, a media tarde. El segundo cazo no hace falta.",
            ]),
            ("Días de pádel sin gimnasio (la clase del sábado y el partido del domingo)", [
                "Sin desayuno.",
                "Antes de jugar (el sábado, a las 8:30, para la clase de las 10:00; el domingo, 1–2 horas antes del partido), 1 cazo de proteína y 1 tostada integral con medio plátano en rodajas. Antes llevaba jamón serrano: la proteína ya la pone el cazo.",
                "La merienda del menú, a su hora, con el segundo cazo.",
                "Agua: medio litro antes y otro medio por cada hora de partido.",
            ]),
            ("Días sin entreno", [
                "El miércoles y el domingo sin partido, sin desayuno. A las 10:30, 1 cazo de proteína con el kiwi de la merienda; por la tarde, el resto de la merienda; y el segundo cazo, de postre en la cena (o con un vaso de leche).",
                "Las calorías son las mismas: solo cambia la hora. Entre la cena de la víspera y la primera toma pasan unas 14 horas el miércoles y 13 el domingo, y no 16 o más.",
                "Si descansas otro día, los 2 cazos van en la merienda y de postre en la cena.",
            ]),
            ("Suplementos: cuándo no, o con cuidado", [
                "Con los riñones sanos y sin medicación, ninguno de los dos canales pone pegas a estas dosis. Lo que avisan, uno a uno:",
                "Creatina: no daña el riñón, pero sube la creatinina de los análisis. Di que la tomas antes de la analítica; si hay dudas, se aclara con la cistatina C o la orina de 24 horas. La única cautela que ve el endocrino, y sin pruebas, son las dosis altas con un cáncer avanzado.",
                "Proteína whey: con enfermedad de riñón, la proteína del día se limita, y los batidos, con tu médico. Si tienes la tripa sensible, sin edulcorantes.",
                "Omega 3: con una enfermedad del corazón o varios factores de riesgo, más de 1.500 mg de EPA y DHA al día dan más arritmias. Tú tomas 600, o 300 las semanas con salmón.",
                "Vitamina D: el peligro es pasarse, porque sube el calcio. Nada de dosis enormes de golpe ni de subirla sin analítica; antes se miran el riñón, el intestino y el magnesio.",
                "Magnesio, si lo tomas: no sin tu médico con los riñones, el corazón o el hígado enfermos, ni los días de diarrea, de mucho sudor o de ibuprofeno. Estorba a algunos antibióticos.",
                "Los vídeos no lo dicen, pero con anticoagulantes o aspirina se consulta el omega 3, y con diuréticos para la tensión (tiazidas), la vitamina D. Si empiezas cualquier medicamento, enseña esta lista a tu médico o a tu farmacéutico.",
            ]),
            ("Fin de semana", [
                "Viernes y sábado, cena fuera: en la mesa a las 20:30 como tarde, un plato de proteína con verdura, sin pan ni fritos, y las 3 cervezas de la semana, con un vaso de agua entre una y otra.",
                "Domingo, vuelta al plan: pescado a mediodía y cena ligera. Y el lunes, a mediodía, el pescado de horno.",
            ]),
            ("Cómo saber si funciona", [
                "Pésate cada mañana en ayunas y mira la media de la semana, no el dato de un día.",
                "La báscula de composición, una vez por semana, siempre igual (en ayunas y tras ir al baño). Con la creatina marcará algo más de agua y de peso: es normal.",
                "El ritmo que buscas es 0,7–0,8 kg por semana. Las dos primeras semanas no cuentan. Si después la media baja menos de 0,5, una de las dos cenas fuera se hace como en casa, y si no basta, las dos; el pan de la cena y la tostada de antes del pádel se quedan. Si bajas más de 1 kg por semana, pierdes fuerza en el gimnasio o te molesta un tendón más de una semana, semana de freno.",
                "La cintura, los lunes: es más fiable que el porcentaje de grasa de la báscula.",
            ]),
            ("Para ganar músculo", [
                "Fuerza 4 días con cargas progresivas: cuando completes todas las repeticiones, sube el peso o una repetición.",
                "Al menos 10 series por grupo muscular a la semana, acabando cada serie a 2–3 repeticiones del fallo. Las sesiones, en la pestaña Rutina.",
                "Duerme 7 horas y media: con menos sueño, lo que se pierde en déficit es músculo.",
            ]),
        ],
        suplementos=[
            ("Café", "1 taza por la mañana, 2 como mucho. Con filtro de papel (goteo o V60) o soluble, y mejor descafeinado.",
             "Con el desayuno; los días sin desayuno, a media mañana. Siempre sin azúcar; un chorrito de leche, bien. El día de la analítica, ninguno antes: solo agua. El filtro retiene el cafestol, que es lo que sube el LDL, y descafeinado porque la cafeína sale 50 en tu test. Ni de prensa, ni de puchero, ni de la máquina de la oficina; el de cápsula o el espresso, solo de vez en cuando."),
            ("Proteína whey", "1 cazo (30 g: 24 g de proteína y 120 kcal). 2 al día los días sin gimnasio. Los días que toca batido de merienda (los que van cortos de proteína), ese batido va aparte.",
             "Con gimnasio, en el desayuno. Con pádel y sin gimnasio, antes de jugar y en la merienda. El miércoles y el domingo sin partido, a las 10:30 y de postre en la cena. Si descansas otro día, en la merienda y de postre en la cena. Tú solo gastas un bote de 1 kg en unas 3 semanas; con los batidos de merienda de Indi, algo menos: la que hace falta para esos batidos sale en la lista de la compra."),
            ("Creatina monohidrato", "5 g al día, también los días que no entrenas.",
             "Con la comida de mediodía, todos los días a la misma hora, disuelta en un vaso grande de agua (300–375 ml) y recién hecha: con poca agua da gases y molestias. En agua templada (50–60 °C) bastan 150–200 ml. Sin fase de carga."),
            ("Omega 3 (MyProtein)", "2 cápsulas al día; 1 las semanas con salmón (la 1 y la 3 del ciclo).",
             "Con la comida, que lleva algo de grasa. En la etiqueta cuenta la suma de EPA y DHA: 300 mg por cápsula, 600 al día. El riesgo de arritmia del que avisan los vídeos empieza por encima de 1.500 mg en personas con riesgo del corazón: no subas de tus 2 cápsulas por tu cuenta."),
            ("Vitamina D3", "1.000–2.000 UI al día, desde octubre y hasta que la próxima analítica diga cuánta te hace falta.",
             "Con la comida, nunca por la noche. Pide en la analítica (ahora y en junio) la vitamina D (25-OH) y el calcio, y ajusta la dosis con tu médico: por encima de 80 ng/mL hay más riesgo y ningún beneficio."),
            ("Magnesio (bisglicinato), opcional", "200–250 mg de magnesio «elemental»: es la cifra pequeña de la etiqueta, no la del bisglicinato.",
             "30 minutos antes de dormir, si duermes mal o te dan calambres después del pádel. El tope europeo para suplementos son 250 mg al día. Con enfermedad de riñón, no sin tu médico; y tampoco el día que tomes ibuprofeno después de sudar mucho."),
            ("Nada de", "Pre-entrenos ni bebidas energéticas (la cafeína sale 50 en tu test), quemagrasas ni BCAA.",
             "Con 170 g de proteína al día, los BCAA no aportan nada."),
        ],
    )


def reglas():
    """Todo lo acordado para el menú, para la pestaña «Tú» de la página."""
    cenas = [f[3] for s in CICLO for f in s if f[3] not in NO_PLATO]; avena = cenas.count(CENA_POR_DEFECTO)
    return [
        ("Normas por defecto", [
            "Cuando al día le falta proteína (no llega a 120 g por persona, lo que pone cada día del menú), la merienda de los dos es un batido de proteínas con leche y fruta en vez de las natillas.",
            "El día que a mediodía hay pollo o carne de ternera o de cerdo, la cena es avena con leche y una cucharada de cacao (desde el 28 de diciembre). Cuenta la carne como tal, también la picada; el jamón de las lentejas, no. Las cenas fuera no cambian.",
            "Los días de gimnasio que la cena es la avena (lunes, martes y jueves), un yogur +Proteínas natural, sin sabor, para cada uno (desde el 4 de enero): 12 g de proteína más. El miércoles no hace falta: el segundo cazo va de postre.",
            f"Con eso quedan, en cada vuelta, {avena} cenas de avena y {len(cenas) - avena} con receta: {len(set(cenas) - {CENA_POR_DEFECTO} - SEMANALES)} tuyas y la ensalada de huevo de cada semana. Salen las dos sopas de pollo (la cremosa y la casera) y la Big Mac Fit, que sigue como opción para los sábados que cenéis en casa.",
            "Cuando falta una receta de cena, la cena es también la avena con leche y cacao.",
            "Si me pasas una receta que ya está, te lo digo y la trato como favorita: entra tan a menudo como dejan las normas (la ensalada de huevo y gambas ya va cada semana).",
        ]),
        ("El ciclo", [
            "El menú son 5 semanas que se repiten desde el 7 de diciembre. Las normas de no repetir valen también de la semana 5 a la 1.",
            "Como mucho 2 platos con pollo a la semana, contando comidas y cenas y cualquier plato que lo lleve (también la sopa, las cremas y los arroces).",
            "Lo que antes era una vez al mes (el arroz con secreto, la dorada y la lubina a la sal, el salmón 2 semanas) es ahora una vez en cada vuelta de 5 semanas.",
        ]),
        ("Tus recetas", [
            "Las que pasas tú (enlace, foto, captura o texto) quedan apuntadas como tuyas y tienen prioridad sobre las demás: entran todas en el ciclo, y si hay que hacer sitio o elegir, se quedan las tuyas.",
            "Fuera del ciclo quedan la ternera a la jardinera, porque es el mismo guiso que tu estofado, y tres cenas: las dos sopas, porque llevan pollo y las semanas con sitio ya tienen sus 2 platos, y la Big Mac Fit, porque es carne roja y la semana con sitio ya lleva dos platos. La crema de zanahoria entra con una tosta de jamón y mozzarella en vez del calamar, porque el pescado no va de cena.",
            "Tu kebab de tofu (1 de enero) va los viernes a mediodía, que esa noche cenáis fuera, y ha quitado el sitio al arroz tres delicias con tofu y al solomillo al piquillo, que no eran tuyos y salen del ciclo. El viernes de la semana 4 hay magro: esa semana ya toca tu kebab de pollo, el martes, y se parecen mucho. Es la tercera excepción a no repetir plato de una semana a otra, con la ensalada de huevo y la avena.",
            "Las comidas de táper que ha buscado Claude (magro en salsa, pastel de carne, solomillos a la barbacoa y gratinado de pollo al curry) no son tuyas: cualquier receta que pases les quita el sitio.",
            "El 29 de diciembre salieron la ensaladilla de pasta y el fish & chips, que no te convencían: en su sitio van los solomillos a la barbacoa (sábado de la semana 3), el gratinado de pollo al curry (sábado de la semana 5) y el lenguado o los gallos al horno (lunes de la semana 5; el que haya en la pescadería).",
        ]),
        ("Comidas", [
            "Menos el kebab de tofu de los viernes, ningún plato se repite dentro de la semana ni de una semana a la siguiente, y tampoco el mismo tipo de plato aunque sea otra receta: entre unas lentejas y las siguientes, una semana sin lentejas; igual con los garbanzos y con los guisos de ternera. Lentejas, como mucho un día por semana.",
            "El estofado de ternera (tu receta) es el guiso de carne habitual: dos veces en cada vuelta del ciclo (semanas 1 y 4), a fuego suave en la Le Creuset (nunca en la olla a presión).",
            "Una vez en cada vuelta, el arroz meloso con secreto ibérico en la Le Creuset.",
            "Pasta boloñesa con carne picada, dos veces en cada vuelta: cada 2 o 3 semanas (con 5 semanas no cuadra cada 2 exactas sin repetirla de la semana 5 a la 1).",
            "Tu ternera al miso y tus carrilleras van en la Le Creuset a fuego mínimo, como el estofado: como solo hay una olla, nunca dos de los tres la misma semana. Las carrilleras, de ternera y sin el Pedro Ximénez (el alcohol sale alto en tu test): balsámico y una cucharadita de miel.",
            "Nunca pollo en la comida y en la cena del mismo día. Solomillos de pollo, no contramuslos.",
        ]),
        ("Cenas", [
            "Ligeras: cremas de la Mambo, sándwiches, tortilla o tomates rellenos.",
            "Kebab, fajitas, tacos o pizza, el día que a mediodía hay legumbre; hamburguesa, alguna vez.",
            "Un día a la semana, la ensalada cremosa de huevo y gambas: es la excepción a no repetir plato ni marisco de una semana a otra.",
            "Viernes y sábado, cena fuera: ahí van las 3 cervezas de la semana.",
        ]),
        ("Pescado", [
            "Siempre a mediodía y cocinado el mismo día. El que va al horno (lubina y dorada a la sal, salmón en papillote, lenguado o gallos), los lunes; se compra el sábado y se guarda en la parte más fría de la nevera, dos días como mucho, o congelado y a la nevera el domingo por la noche. Los guisos, el arroz con gambones y el salmón a la plancha, los domingos. Lo que ya viene cocido (el pulpo de los martes y las gambas de la ensalada), cualquier día.",
            "En cada vuelta de 5 semanas: salmón 2 semanas, y dorada a la sal y lubina a la sal, una vez cada una. Los guisos y marmitakos se quedan.",
            "Merluza, siempre rebozada. Entre merluza y bacalao, una semana sin ninguno; y ningún pescado dos semanas seguidas.",
        ]),
        ("Lo que nunca entra", [
            "Pavo (tampoco en fiambre), atún, calabacín, lechuga y espinacas (en su lugar, canónigos o rúcula), champiñón, pepino, escarola, col, espárragos, alcachofa, hinojo y rábano.",
            "Almendras, nueces y avellanas; quesos curados, grasos o de oveja, y mantequilla; alubias (las judías verdes, sí); caballa, sardinas y almejas.",
            "Pre-entrenos y bebidas energéticas. El café, solo con filtro de papel, mejor descafeinado y por la mañana. Los guisantes con jamón no cuentan como plato principal.",
            "Con moderación: ajo, tomate, patata, berenjena y cacao (este, solo en natillas o porridge).",
        ]),
        ("Batch y compra", [
            "Compra el sábado y batch cooking el domingo, en dos tandas: la de mediodía (táperes) y la de cenas.",
            "En los fuegos, como mucho 2 ollas y 1 sartén a la vez; la Mambo, el horno y la airfryer van en paralelo.",
            "Táperes de lunes a miércoles, a la nevera; los de jueves y viernes, al congelador, y a la nevera la noche antes.",
            "Al repartir: 3 de cada 5 cazos para Guillermo y 2 para Indi.",
            "Navidad: la cena del 24 y el día 25, libres. Nochevieja y Año Nuevo, igual.",
        ]),
    ]
