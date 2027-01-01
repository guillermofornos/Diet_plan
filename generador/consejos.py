"""Consejos de salud para tener presentes cada día (31 de diciembre de 2026).

Un solo sitio para lo que mejora la salud a largo plazo (colesterol, grasa, sueño, tensión, moverse y cabeza), para los dos.
De aquí salen:
  - la pestaña «Salud» de la página, el recuadro «Hoy, por tu salud» del menú y la línea verde de cada plato (`gen_page.py`);
  - la parte generada de `TIPS_Y_HABITOS.md` (`gen_md.py`);
  - la primera línea de los eventos del calendario (se pasa a mano con el conector: `evento()` da el texto).

Casi todo sale de los vídeos del endocrino (`endocrino/SINTESIS.md`) y, desde el 1 de enero de 2027, de los del canal «Dr. Veller» (`veller/SINTESIS.md`). Lo que no, lleva su fuente en FUENTES o lo dice NOTA.
No cambia cantidades, recetas ni suplementos: son recordatorios.
"""
import datetime as dt
from rutina import _f, REPO

# ---------- Por objetivo: (titular corto, por qué o cómo) ----------
METAS = [
    dict(id="colesterol", corto="Colesterol", h="Colesterol y arterias",
         intro="El LDL baja con fibra soluble, menos grasa saturada y perdiendo peso. Cocinando en casa, de media un 13 %.",
         items=[
             ("Café, siempre con filtro de papel", "De goteo, de V60 o soluble. El de prensa, el de puchero y el de muchas máquinas de oficina llevan cafestol, que sube el LDL; el filtro de papel lo retiene casi todo. El espresso, la cápsula y la italiana se quedan a medio camino. El descafeinado también lleva cafestol: el filtro hace falta igual. Sin azúcar ni nata; un chorrito de leche no estorba. Guillermo, mejor descafeinado, porque la cafeína le sale alta en el test."),
             ("Nada frito: freidora de aire u horno", "Queda crujiente con una cucharadita de aceite en vez de una sartén llena. Así van las albóndigas, los fingers, el crispy y las patatas del kebab."),
             ("Avena o legumbre, todos los días", "Llevan la fibra que ayuda al hígado a retirar LDL. El día que el menú no ponga ninguna, una manzana con piel."),
             ("Aceite de oliva, medido con cuchara", "Virgen extra y como única grasa de cocina: ni mantequilla, ni nata, ni aceite de coco. Medido, porque cada cucharada son unas 90 kcal."),
             ("Guiso frío: fuera la grasa de arriba", "En la nevera, el estofado, las carrilleras y los caldos sueltan una capa blanca. Es la grasa saturada: se quita con una cuchara antes de calentar."),
             ("Jamón y embutido, solo de vez en cuando", "Es carne curada: cada 50 g al día se asocian a un 18 % más de cáncer de colon. En el menú queda la mitad que antes. Mejor huevo, pollo, pescado o legumbre."),
             ("El pan: lo primero, «harina integral»", "Es la primera palabra que tiene que salir en los ingredientes. Si pone «harina de trigo», es pan blanco con salvado, aunque sea oscuro."),
             ("Tomate, cocinado y con aceite de oliva", "Así se aprovecha su licopeno mucho mejor que en crudo: la boloñesa, las albóndigas y el pisto ya van así."),
             ("Un puñado de pistachos o cacahuetes", "Naturales, sin freír y sin sal, unos 20 g. Nueces, almendras y avellanas no, por el test de Guillermo."),
             ("Cena fuera: ni fritos ni quesos", "Proteína a la plancha o al horno, con verdura. Los fritos y la tabla de quesos, para compartir o para otro día."),
         ], fuentes=_f("6vy9dPQYcFY", "O9f8i9H5gzE", "sQWhdpdV5YQ", "75rfVTXeeJY", "n-2rkycFjLw", "MVU4uS77qNc", "HoKQz96fBN8")),
    dict(id="grasa", corto="Grasa", h="Menos grasa",
         intro="La que más pesa es la de dentro del abdomen, la que mide la cintura. Baja con lo mismo que cuida el hígado.",
         items=[
             ("Cero azúcar líquido", "Refrescos, zumos (también los naturales) y batidos comprados: es lo que más grasa mete en el hígado. La fruta, entera."),
             ("15 minutos andando después de comer", "Y otros 15 después de cenar: el azúcar en sangre sube mucho menos."),
             ("Primero la verdura; el pan, al final", "Ensalada o verdura, luego la proteína, y el arroz, la patata o el pan para acabar: el azúcar en sangre sube menos. Son estudios pequeños, pero no cuesta nada."),
             ("Fuera de casa, medio plato de verdura", "Un cuarto de proteína y otro cuarto de patata, arroz o pan. Es la regla para cuando no hay nada pesado."),
             ("Comer en 20 minutos y sin móvil", "Sentado y dejando el tenedor entre bocado y bocado. Se come hasta un 10 % menos sin notarlo."),
             ("Servir el plato y guardar la olla", "Lo que se queda en la mesa se acaba comiendo."),
             ("Después de cenar, cocina cerrada", "Nada hasta la primera toma del día siguiente: son 11 horas o más sin comer. Ese es el ayuno que cuenta, y no hace falta alargarlo."),
             ("Proteína en cada comida", "Unos 30 g por toma: es lo que más sacia y lo que protege el músculo mientras se pierde grasa."),
             ("Cerveza, con comida y agua al lado", "Las 3 de la semana, repartidas en dos días. Mientras el hígado elimina el alcohol, no quema grasa."),
             ("Antes de picar: ¿me comería un brócoli?", "Si la respuesta es que no, no es hambre: es aburrimiento, sed o sueño."),
         ], fuentes=_f("sQWhdpdV5YQ", "DJ0wgkmRISQ", "SnBzC_kcT60", "SR0BMLd87QI", "DNps3U9TiW4", "oXQXUpMoPF8", "XvafFTOKGOk", "L6m3pKudhoU")),
    dict(id="dormir", corto="Dormir", h="Dormir mejor",
         intro="Es lo primero de la lista: durmiendo 2 horas menos se pierde músculo en vez de grasa, y al día siguiente se come más.",
         items=[
             ("Luz de día antes de las 9:00", "Una ventana, el balcón o la calle. La luz de la mañana pone en hora el sueño de la noche."),
             ("Último vaso de agua, con la cena", "Levantarse al baño es de lo que más corta el sueño."),
             ("Ducha caliente a las 21:00", "Unos 15 minutos y dos horas antes de apagar la luz: al salir baja la temperatura del cuerpo, y esa es la señal de sueño."),
             ("El móvil duerme fuera del dormitorio", "Cargando en el salón desde las 21:45. Si hace falta despertador, uno de los de siempre."),
             ("Lo pendiente, en papel y no en la cabeza", "Cinco minutos apuntándolo antes de la serie: lo que está escrito no se repasa en la cama."),
             ("Luz apagada a las 23:00", "Habitación a 18–19 °C, a oscuras y con tapones. Ocho horas en la cama para dormir siete y media."),
             ("Café o té, solo por la mañana", "Para quien los tome: una taza o dos, como mucho. La cafeína de la tarde sigue ahí a la hora de dormir."),
             ("Levantarse siempre a la misma hora", "El fin de semana, como mucho una hora más tarde. La regularidad pesa más que la duración."),
         ], fuentes=_f("P72Vxlxyzqw", "OPQvgJTS_Ik", "y7_qy76qVms", "IU47_6mH41E", "gQ687j1SB_8")),
    dict(id="cocina", corto="Cocina", h="En la cocina: tensión e intestino",
         intro="La tensión alta no avisa y es el primer factor del ictus. Casi toda la sal del día viene ya dentro de la comida.",
         items=[
             ("Dorado, no marrón", "Patatas, pan y rebozados: lo tostado de más forma acrilamida, también en la freidora de aire. Patata o boniato, 15–30 minutos en remojo y bien secos. Hervidos no la forman."),
             ("Freidora de aire: media cesta y dos sacudidas", "Llena y sin mover, unas esquinas se queman y otras quedan blancas. El boniato, un par de minutos menos: tiene más azúcar y se tuesta antes."),
             ("Campana encendida siempre que se cocine", "También con la freidora de aire, o la ventana abierta: en la cocina quedan más de 10 veces menos partículas en el aire."),
             ("Freidora de aire por dentro, cada dos semanas", "Fría y desenchufada, dale la vuelta y limpia la resistencia de arriba con un paño húmedo bien escurrido. Con más de 70 usos, la grasa pegada ahí soltaba más del triple de partículas que de nueva, y eso vacía."),
             ("Especias antes que sal", "Pimentón, laurel, limón, orégano o mostaza. Para cocinar queda media cucharadita de sal por persona y día: el 70–80 % ya viene en el pan, el jamón, los caldos y las salsas."),
             ("La legumbre de bote, bien enjuagada", "Bajo el grifo hasta que deje de hacer espuma: se va buena parte de la sal."),
             ("El táper, a un plato antes de calentar", "Nada de plástico en el microondas: plato o vidrio."),
             ("Arroz, pasta y patata, del día antes", "Cocidos y enfriados en la nevera forman almidón resistente, que alimenta a la flora intestinal. Recalentados siguen valiendo."),
             ("Arroz suelto: lavar, mucha agua y escurrir", "Lávalo 2 o 3 veces en agua fría: se va el almidón suelto de fuera. Cuécelo como la pasta, con 6 partes de agua o más por una de arroz, y tira esa agua: con ella se va entre un tercio y la mitad del arsénico. Después, a enfriar y a la nevera antes de 2 horas. Los melosos y caldosos, no: ahí el caldo se come y el almidón es la crema."),
             ("Ajo picado, 10 minutos de reposo", "Antes de que toque la sartén: así se forma su compuesto bueno y aguanta mejor el calor. La cantidad, la de siempre."),
             ("La carne, sin partes negras", "Plancha caliente pero sin quemar, y lo chamuscado se quita."),
             ("Brócoli al vapor, 3–5 minutos", "Y mostaza al servir: con ella se absorbe unas cuatro veces más de su compuesto bueno. Ya va en dos comidas de cada semana."),
             ("Verdura en la comida y en la cena", "Cuantas más plantas distintas, mejor: la meta son 30 a la semana, y cuentan especias, legumbres y semillas."),
         ], fuentes=_f("5ZT418KIGcA", "JIbl3pQpHgI", "SR0BMLd87QI", "35YX6Pq8e6Y", "dhnYDJ4Vz8g", "8ESeboDxslc", "28o-5mfDP2s", "HoKQz96fBN8", "L6m3pKudhoU", "d2b7ysfPt8k", "d7drqKYmlR8")),
    dict(id="moverse", corto="Moverse", h="Moverse todo el día",
         intro="Una hora de gimnasio no compensa ocho sentado. Y el músculo es el seguro para los 80 años.",
         items=[
             ("De pie cada 45 minutos", "Dos o tres minutos: 15 sentadillas, un tramo de escaleras o un paseo por casa."),
             ("Sentado, talones arriba y abajo", "Con la punta en el suelo y las rodillas dobladas, 5–10 minutos mientras estudias, trabajas o ves la serie. Ayuda a la circulación y algo al azúcar; no sustituye al paseo."),
             ("Escaleras en vez de ascensor", "Entre 3 y 6 pisos al día. Más de 150 escalones diarios ya no suman: las rodillas también cuentan."),
             ("La fuerza no se salta", "Es lo que mantiene músculo y hueso con los años. Si un día vas justo, la mitad de series, pero vas."),
             ("Tres paseos cortos valen por uno largo", "Al levantarte, después de comer y después de cenar. Con 7.000 pasos ya se gana casi todo; los 10.000 de Guillermo son por gastar más."),
             ("Levántate de la silla deprisa, 3 × 5", "La potencia es lo primero que se pierde con la edad, y casi nadie la entrena."),
             ("El paseo, mejor entre árboles", "Veinte minutos por un sitio verde bajan más el estrés que los mismos veinte por una avenida."),
             ("Tras una mala noche, nada a tope", "Con menos de 6 horas de sueño: técnica, poco peso o andar."),
         ], fuentes=_f("i24pOqZbVUw", "74Sl_6IlrZ4", "r_qn1LmtffY", "tNwmrucgCVI", "Jnuc7E_xCvU", "C0fIEiYo2MA")),
    dict(id="vivir", corto="Vivir más", h="Cabeza y años por delante",
         intro="Contra el estrés crónico, lo que mejor funciona no se compra: ejercicio, sueño y gente, en ese orden.",
         items=[
             ("Un plan con gente esta semana", "Además del pádel. En su lista contra el estrés va por delante de cualquier suplemento."),
             ("Hilo dental todas las noches", "Quien lo usa tiene menos ictus por coágulos del corazón. Es un estudio de observación, sin publicar: no lo prueba. Las encías lo agradecen igual."),
             ("Dos minutos en la cama, antes del móvil", "Mueve tobillos y pantorrillas y respira: 4 segundos al coger aire, 2 de pausa y 6 al soltarlo. El móvil, después."),
             ("Un minuto de respiración lenta antes de comer", "Cinco segundos al coger aire y cinco al soltarlo. Baja las revoluciones y se come más despacio."),
             ("Leer en papel, sin móvil cerca", "Es el gimnasio de la concentración: de 10 minutos a una hora."),
             ("Una sola cosa cada vez", "Sin atención no se graba el recuerdo. Cierra las pestañas que no toquen."),
             ("Hoy, algo de memoria", "Una ruta sin GPS o la compra sin mirar la lista hasta el final. Lo que no se usa se desentrena."),
             ("La tensión, una mañana a la semana", "Sentado y tranquilo; la primera toma no se apunta. Por debajo de 130/80 es la meta; con 140/90 o más, al médico. De paso, el pulso en la muñeca durante un minuto: si va a saltos, también."),
             ("Crema solar si hay más de media hora de sol", "Dos dedos de crema para cara, cuello y orejas. También en el pádel de mediodía."),
             ("Dentista y analítica, una vez al año", "Las encías inflamadas suben el riesgo de ictus, y el colesterol y la tensión no dan síntomas."),
         ], fuentes=_f("Jnuc7E_xCvU", "gQ687j1SB_8", "lanLeBjaF8w", "e_hP7lkrag8", "5ZT418KIGcA", "oHdxRoq3lws", "tpr0OqT68Pc", "JYV4ZWtaf3I")),
]

# ---------- Plato a plato: (para qué, consejo). Con varios, van rotando según el día de la semana ----------
PLATOS = {
    # Desayunos y meriendas
    "D1": ("Colesterol", "Avena y fruta entera, triturada y no en zumo: la fibra se queda dentro."),
    "D2": ("Colesterol", "Claras y un solo huevo, con el aceite medido: proteína sin sumar yemas."),
    "D4": ("Colesterol", "Aguacate en lugar de mantequilla: cambias grasa saturada por grasa buena."),
    "D4S": ("Colesterol", "Aguacate en lugar de mantequilla: cambias grasa saturada por grasa buena."),
    "ME_E": ("Colesterol", "Las pipas, al natural: ni fritas ni saladas."),
    "ME_D": ("Colesterol", "Las pipas, al natural: ni fritas ni saladas. El kiwi, entero."),
    "ME_BE": ("Grasa", "Proteína a media tarde para llegar a la cena con menos hambre."),
    "ME_BD": ("Grasa", "Proteína a media tarde para llegar a la cena con menos hambre. El kiwi, entero."),
    # Comidas
    "LENTJ": ("Colesterol", "Legumbre: la fibra que ayuda a bajar el LDL. Si queda soso, pimentón y laurel antes que sal: el jamón, la mitad que antes, ya pone la suya."),
    "POTG": ("Colesterol", "Garbanzos: la fibra que ayuda a bajar el LDL. Enjuágalos bien y se va buena parte de la sal del bote."),
    "ARR3D": ("Colesterol", "Día de tofu: cambiar carne por soja baja un poco el LDL. Empieza por el brócoli con mostaza y deja el arroz para el final: el azúcar sube menos. El arroz, lavado, cocido en mucha agua y escurrido."),
    "BOLO": ("Colesterol", "Carne magra, sin nata ni queso curado. Y tomate cocinado con aceite de oliva, que es como mejor se aprovecha su licopeno."),
    "ESTOF": ("Colesterol", "Del táper frío, quita con una cuchara la grasa blanca de arriba antes de calentarlo: es la saturada."),
    "CARRI": ("Colesterol", "Al enfriarse, la salsa suelta una capa de grasa: fuera con una cuchara antes de calentar. La gelatina se queda. Empieza por el brócoli; el puré y el pan, al final."),
    "MISO": ("Tensión", "La soja y el miso ya son la sal del plato: no añadas más. Las judías verdes, lo primero; el arroz, al final: va lavado, cocido en mucha agua y escurrido."),
    "TERESC": ("Colesterol", "Carne cocida en su caldo, sin freír: la grasa que suba al enfriarse, fuera. Empieza por los canónigos y deja la patata para el final."),
    "CERSAL": ("Tensión", "Prueba antes de echar sal: el caldo y el pan ya la llevan. El brócoli con mostaza, lo primero, y la patata, al final."),
    "TOFUTOR": ("Colesterol", "Tofu en lugar de carne: cambiar proteína animal por soja baja un poco el LDL. Al horno y sin freír, con la salsa de yogur y no de mayonesa. Dorado, no marrón."),
    "ALBON": ("Colesterol", "Albóndigas a la freidora de aire o al horno, nunca fritas, y doradas, no marrones. El brócoli con mostaza, lo primero; el arroz, al final: va lavado, cocido en mucha agua y escurrido."),
    "PASTEL": ("Colesterol", "Puré sin mantequilla y gratinado con mozzarella light. Dorado por arriba, no marrón. El brócoli con mostaza, lo primero."),
    "PULPO": ("Tensión", "De sal gruesa, una pizca, y que el sabor lo ponga el pimentón. El brócoli con mostaza, lo primero: se absorbe mucho mejor su compuesto bueno."),
    "RISOT": ("Colesterol", "La crema la da el arroz al removerlo: ni mantequilla ni parmesano."),
    "CURRY": ("Colesterol", "Gratinado al horno o en la freidora de aire, y sin nata. Dorado, no marrón, y con la campana encendida. La ensalada, lo primero."),
    "BBQ": ("Colesterol", "Pollo a la freidora de aire, sin freír ni echarle aceite, y con la campana encendida. Y la granada, en granos: con su fibra, no en zumo."),
    "ARRPOL": ("Grasa", "Sirve el plato y guarda la olla: repetir es por donde se escapa la semana."),
    "ARRSEC": ("Colesterol", "El secreto es el corte más graso del ciclo, y solo sale una vez en cinco semanas. Deja en la olla la grasa que suelte de más y, después, un paseo largo."),
    "ARRGAMB": ("Tensión", "El caldo sale de las cabezas y las cáscaras: sabor sin pastilla, que es casi todo sal."),
    "RAPE": ("Colesterol", "Pescado blanco con aceite de oliva, de lo más ligero del ciclo. Caldo bajo en sal."),
    "SEPIA": ("Grasa", "Mucha proteína y muy poca grasa: sacia con pocas calorías."),
    "GCAL": ("Grasa", "Mucha proteína y muy poca grasa: sacia con pocas calorías. El calamar, guisado y no a la romana."),
    "LENG": ("Colesterol", "Pescado al horno en vez de frito, con el aceite medido. El brócoli con mostaza, lo primero, y la patata, al final."),
    "DORSAL": ("Tensión", "Quita la costra y la piel enteras antes de servir: así el pescado casi no coge sal."),
    "LUBSAL": ("Tensión", "Quita la costra y la piel enteras antes de servir: así el pescado casi no coge sal."),
    "SALM1": ("Colesterol", "El omega 3 de la semana, en el plato. A la plancha, 1–2 minutos por lado: hecho, no chamuscado. El brócoli con mostaza, lo primero."),
    "SALM2": ("Colesterol", "El omega 3 de la semana, en el plato. El papillote es de lo que mejor guarda el omega 3, y no se quema nada. El brócoli con mostaza, lo primero."),
    # Cenas
    "CENAC": [
        ("Colesterol", "La avena lleva betaglucano, la fibra que baja el LDL: con unos 3 g al día ya funciona, y esta cena casi los pone sola."),
        ("Dormir", "Los hidratos de la cena ayudan a dormirse. Al acabar, 15 minutos andando, y a las 21:00, ducha caliente."),
        ("Grasa", "Después de esto, hilo dental y cocina cerrada hasta mañana: el intestino descansa 11 horas o más."),
        ("Dormir", "El último vaso de agua, con la cena: levantarse al baño es de lo que más corta el sueño."),
        ("Colesterol", "La canela, de Ceilán: la normal (cassia) lleva cumarina, que a diario no le va bien al hígado. Y el cacao, puro y sin azúcar."),
        ("Dormir", "Cenar a las 20:00 todos los días: la hora fija también pone en hora el sueño."),
        ("Grasa", "Come despacio, sentado y sin móvil. Luego, 15 minutos andando: el azúcar en sangre sube menos."),
    ],
    "ENSHUEVO": ("Colesterol", "La mayonesa es de yogur, no de aceite. Ya lleva los huevos de media semana: el resto, los del menú y ninguno más."),
    "TAC": ("Colesterol", "La zanahoria hace de tortilla y el pollo va al horno: nada frito y una verdura más en el día."),
    "FAJ": ("Grasa", "El pan es de huevo y claras: mucha proteína. La grasa buena la pone el aguacate, no hace falta más aceite."),
    "KEB": ("Colesterol", "Patatas en la freidora de aire: 30 minutos de remojo, bien secas, media cesta y dos sacudidas. Doradas, no marrones."),
    "CRI": ("Colesterol", "Rebozado en la freidora de aire, con una cucharadita de aceite en vez de una sartén llena. Sin amontonar y fuera en cuanto esté dorado."),
    "FIN": ("Colesterol", "Fingers en la freidora de aire, con una cucharadita de aceite en vez de una sartén llena. Sin amontonar y fuera en cuanto estén dorados."),
    "FF2": ("Colesterol", "Patatas al horno y carne magra: mucha menos grasa que la de fuera."),
    "CREMCAL": ("Colesterol", "Cremosa sin nata ni mantequilla: la textura la da la patata. Las pipas, al natural."),
    "CREMZAN2": ("Colesterol", "Cremosa sin nata: la textura la da la patata. El jamón, la mitad que antes: es carne curada."),
    "CASTA": ("Grasa", "Mucha proteína y poca grasa. El huevo, pochado y no frito."),
}

# ---------- Mientras se compra y se cocina ----------
COMPRA = [
    "Café molido descafeinado que ponga «tueste natural» y filtros de papel. El torrefacto y el «mezcla» llevan azúcar quemado. Si no hay cafetera de goteo, basta un cono (V60) o un soluble que sea 100 % café.",
    "Compara la sal en la etiqueta del pan, los caldos, el jamón cocido y las salsas: con 1,25 g o más por cada 100 g ya es mucha.",
    "Fruta entera, no zumo; yogur natural sin azúcar; pan con «harina integral» como primer ingrediente.",
    "Canela de Ceilán («Cinnamomum verum» en la etiqueta), no cassia. Arándanos congelados sin azúcar: valen igual que los frescos y cuestan menos.",
    "Lista de ingredientes corta. Si lleva E-466 (carboximetilcelulosa) o E-433 (polisorbato 80), mejor otro.",
    "Lo que no entra en casa no se pica: ni bollería, ni patatas fritas, ni refrescos.",
]
BATCH_SALUD = [
    "Nada frito: freidora de aire u horno, sin amontonar, y dorado, no marrón.",
    "Campana encendida mientras se cocina, también con la freidora de aire.",
    "El aceite, con cuchara. La sal, al final y después de probar.",
    "Los guisos, a la nevera en cuanto templen (menos de 2 horas). Al día siguiente, la grasa blanca de arriba se quita con una cuchara.",
    "Arroz, pasta y patata, cocidos hoy y fríos: mejor para el intestino que recién hechos. El arroz suelto, lavado 2 o 3 veces, en mucha agua y escurrido.",
    "El ajo, lo primero que se pica: 10 minutos de reposo antes de la sartén. También el que se trocea en el robot.",
]

# ---------- Lo que acompaña a cada evento de la rutina en el calendario ----------
# Desde el 31 de diciembre de 2026 el café entra en su plan (antes ponía «si tomas café»): manda el filtro, no la marca.
CAFE = "<b>Tu café:</b> con filtro de papel (goteo o V60) o soluble, y mejor descafeinado. Una taza, dos como mucho, y solo por la mañana. De prensa, de puchero o de la máquina de la oficina, no: sube el LDL."
CAFE_CORTO = "Café con filtro de papel o soluble, mejor descafeinado: una taza, dos como mucho, y solo por la mañana."
MOMENTOS = {
    "pecho": ("Vivir más", "La fuerza es lo que mantiene músculo y hueso con los años. No hace falta llegar al fallo: hace falta no saltárselo."),
    "pierna": ("Vivir más", "Las piernas fuertes son las que te mantienen ágil a los 80. Y la cuesta del final cuida el corazón y baja la grasa de la cintura."),
    "espalda": ("Vivir más", "No te saltes el bloque de potencia: es lo primero que se pierde con la edad. Si has dormido menos de 6 horas, hoy nada a tope. Desde abril, al acabar, intervalos 4 × 4 en vez de cinta: lo que mejor cuida el corazón."),
    "gluteo": ("Vivir más", "Si vas justo de tiempo, la mitad de series, pero ve: la fuerza es lo único que no se salta."),
    "padel": ("Vivir más", "Ejercicio y gente a la vez: dos de las tres cosas que más bajan el estrés. Medio litro de agua antes y, si hay sol, crema."),
    "intervalos": ("Vivir más", "Los ratos fuertes cuidan el corazón y la grasa de la cintura. Mejor en cuesta que en escaleras, por las rodillas."),
    "duolingo": ("Dormir", "Hazlo junto a una ventana o en el balcón: la luz de la mañana es la que pone en hora el sueño de la noche."),
    "estudio": ("Vivir más", "Antes de sentarte, 15 sentadillas o un tramo de escaleras: lo que hace daño es el rato seguido en la silla."),
    "estudio2": ("Moverse", "Mientras estudias, sube y baja los talones con la punta en el suelo, 5–10 minutos: activa la circulación de las piernas. Y de pie al acabar."),
    "casa": ("Grasa", "Estos 25 minutos de pie también cuentan como pasos. Abre las ventanas mientras tanto."),
    "lectura": ("Vivir más", "Leer en papel entrena la concentración, y el rato sin pantalla baja el estrés del trabajo."),
    "preparar": ("Dormir", "Lo que apuntas en papel no lo repasas en la cama. Hilo dental ahora, luces bajas y el dormitorio a 18–19 °C."),
    "serie": ("Dormir", "Con luz baja, sin móvil y con las piernas en alto. Durmiendo 7 horas y media se pierde grasa; con 2 menos, músculo. Tapones, y a las 23:00, apagado."),
    "tostada_padel": ("Colesterol", "Con medio plátano en vez de jamón: menos sal y carne curada, y energía para jugar. La proteína la pone el cazo."),
    "suplementos": ("Vivir más", "Cuenta más no saltarse ningún día que la hora exacta. Con la comida, porque la vitamina D y el omega 3 se absorben mejor con algo de grasa. En el omega 3 cuenta la suma de EPA y DHA: 300 mg por cápsula."),
    "cazo": ("Colesterol", "El kiwi, entero y no en zumo: la fibra va dentro."),
    "mercadona": ("Colesterol", "Avena, legumbre, brócoli, arándanos congelados, fruta entera y pescado. Pan con «harina integral» lo primero. Café descafeinado de tueste natural y filtros de papel. Fuera del carro: bollería, refrescos, zumos y embutido."),
}

FUENTES = [
    ("Café hervido, con y sin filtro de papel (ensayo)", "https://pubmed.ncbi.nlm.nih.gov/2029499/"),
    ("Cafestol según cómo se hace el café, también en el descafeinado", "https://doi.org/10.1021/jf00056a039"),
    ("Café de las máquinas de oficina", "https://research.chalmers.se/publication/545621/file/545621_Fulltext.pdf"),
    ("Lo que suelta al aire una freidora de aire, nueva y con 70 usos", "https://doi.org/10.1021/acsestair.5c00363"),
    ("Patatas en freidora de aire, horno y sartén", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10808661/"),
    ("Brócoli cocinado con mostaza, en personas (ensayo)", "https://doi.org/10.1002/mnfr.201700980"),
    ("Arsénico del arroz según el agua de cocción", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6025416/"),
    ("Lavar el arroz: qué quita y qué no", "https://theconversation.com/should-you-wash-your-rice-before-cooking-heres-the-science-204692"),
    ("Soja en lugar de proteína animal y colesterol (46 ensayos)", "https://pubmed.ncbi.nlm.nih.gov/31006811/"),
    ("Ajo: machacarlo antes de cocinarlo (laboratorio)", "https://pubmed.ncbi.nlm.nih.gov/17256959/"),
    ("Orden de la comida y azúcar en sangre (ensayo en prediabetes)", "https://doi.org/10.1111/dom.13503"),
    ("Carne procesada y cáncer de colon (metaanálisis)", "https://doi.org/10.1371/journal.pone.0020456"),
    ("Sóleo sentado: el estudio original", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9404652"),
    ("Hilo dental e ictus (resumen de congreso)", "https://newsroom.heart.org/news/regular-dental-flossing-may-lower-risk-of-stroke-from-blood-clots-irregular-heartbeats"),
    ("Acrilamida: «Elige dorado, elige salud» (AESAN)", "https://www.aesan.gob.es/AECOSAN/web/seguridad_alimentaria/campanyas/acrilamida.htm"),
]
NOTA = ("La freidora de aire gana por la grasa, no por la acrilamida: en eso los estudios no coinciden, y por eso lo de dorado y no marrón. "
        "Lavar el arroz lo ha pedido Guillermo: los vídeos dicen cocerlo en mucha agua y enfriarlo, y en los estudios lavarlo cambia poco la textura. "
        "Quitar la grasa de los guisos fríos, enjuagar la legumbre y mirar la sal en las etiquetas no sale de los vídeos: es recomendación general. "
        "Son hábitos, no un tratamiento: si una analítica o la tensión salen altas, manda el médico.")


def plato(k, fecha=None):
    """(para qué, consejo) de un plato. Si tiene varios, el que toca ese día de la semana."""
    v = PLATOS.get(k)
    if isinstance(v, list):
        v = v[dt.date.fromisoformat(fecha).weekday() % len(v)] if fecha else v[0]
    return v


def evento(par, cafe=False):
    """La primera línea del evento del calendario."""
    a, b = par
    return f"💚 <b>{a}:</b> {b}" + (f"<br>☕ {CAFE}" if cafe else "") + "<br><br>"


def salud():
    """Lo que necesita la página."""
    return dict(metas=METAS, compra=COMPRA, batch=BATCH_SALUD, cafe=CAFE_CORTO, nota=NOTA, fuentes=FUENTES, doc=REPO + "TIPS_Y_HABITOS.md")


def salud_md(nombres):
    """La parte generada de TIPS_Y_HABITOS.md. `nombres`: {clave: nombre del plato}."""
    enl = lambda fs: " · ".join(f"[{n}]({u})" for n, u in fs)
    out = ["## Para vivir más: lo de cada día, por objetivo", "",
           "*Para los dos. Lo mismo está en la pestaña «Salud» de la página del mes, cada día salen tres encima del menú, y la primera línea de los eventos del calendario lleva el que toca. Se cambia en `generador/consejos.py`.*", ""]
    for m in METAS:
        out += [f"### {m['h']}", "", m["intro"], ""] + [f"- **{a}.** {b}" for a, b in m["items"]] + ["", f"*Vídeos: {enl(m['fuentes'])}.*", ""]
    out += ["### En la compra", ""] + [f"- {t}" for t in COMPRA] + ["", "### Mientras se cocina", ""] + [f"- {t}" for t in BATCH_SALUD]
    out += ["", "### Plato a plato", "", "| Plato | Para qué | Consejo |", "| :--- | :--- | :--- |"]
    for k, v in PLATOS.items():
        for a, b in (v if isinstance(v, list) else [v]):
            out.append(f"| {nombres[k]} | {a} | {b} |")
    out += ["", f"*{NOTA}*", "", f"*Fuentes aparte de los vídeos: {enl(FUENTES)}.*"]
    return "\n".join(out)


def comprobar(usados):
    """Errores: platos del menú sin consejo, claves que sobran o titulares que no caben en una línea del móvil."""
    from plan import R
    mal = [f"Sin consejo de salud: {k}" for k in sorted(usados) if k not in PLATOS]
    mal += [f"Consejo de un plato que no existe: {k}" for k in PLATOS if k not in R]
    mal += [f"Titular largo ({len(a)}): {a}" for m in METAS for a, _ in m["items"] if len(a) > 46]
    return mal
