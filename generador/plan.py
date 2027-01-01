from recetas_base import R as R0
from recetas_lentejas import R as R1
from recetas_lara_comidas import R as R2
from recetas_lara_cenas import R as R3
from recetas_pescado import R as R4
from recetas_cecotec import R as R5
from recetas_ciclo import R as R6
from datetime import date, timedelta
from lib import macros_receta
from batch import TOFU_HOY, CERSAL_HOY, BROCOLI_HOY
R = {**R0, **R1, **R2, **R3, **R4, **R5, **R6}
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
TIPO = ["E", "E", "D", "E", "E", "D", "D"]
FUERA = "FUERA"
LIBRE = "LIBRE"   # comida o cena sin plan (día libre)
NO_PLATO = (FUERA, LIBRE)
def semana(num, inicio, mes_ini, filas, prep):
    return dict(num=num, inicio=inicio, filas=filas, prep=prep)
SEMANAS = [
 dict(num=3, titulo="26 oct – 1 nov", fechas=["2026-10-26","2026-10-27","2026-10-28","2026-10-29","2026-10-30","2026-10-31","2026-11-01"],
   filas=[("D4L","LENT1","ME_E","FCE"), ("D1","LENT1","ME_E","PZA"), ("D2","PILPIL","ME_D","FAJ"), ("D3","TOFU","ME_E","KEB"),
          ("D4","GUIS_T","ME_E",FUERA), ("D4S","BBQ","ME_D",FUERA), ("D2","FISHCHIPS","ME_D","FIN")]),
 dict(num=4, titulo="2 – 8 nov", fechas=["2026-11-02","2026-11-03","2026-11-04","2026-11-05","2026-11-06","2026-11-07","2026-11-08"],
   filas=[("D3","LENT2","ME_E","TAC"), ("D4L","LENT2","ME_E","TERESC"), ("D2","POTG","ME_D","TOM"), ("D1","GUIS_T","ME_E","CRI"),
          ("D3","GUIS_T","ME_E",FUERA), ("D4S","MERTAC","ME_D",FUERA), ("D4L","BURR","ME_D","CREMCAL")]),
 dict(num=5, titulo="9 – 15 nov", fechas=["2026-11-09","2026-11-10","2026-11-11","2026-11-12","2026-11-13","2026-11-14","2026-11-15"],
   filas=[("D4L","LENTJ","ME_E","PZA"), ("D1","LENTJ","ME_E","RISOT"), ("D2","CURRY","ME_D","TOR"), ("D3","ALBON","ME_E","CRI"),
          ("D4","VIZCA_A","ME_E",FUERA), ("D4S","BBQ","ME_D",FUERA), ("D2","ARRGAMB","ME_D","FIN")]),
 dict(num=6, titulo="16 – 22 nov", fechas=["2026-11-16","2026-11-17","2026-11-18","2026-11-19","2026-11-20","2026-11-21","2026-11-22"],
   filas=[("D3","LENT2","ME_E","KEB"), ("D4L","LENT2","ME_E","TAC"), ("D2","JARD","ME_D","FAJ"), ("D1","ARRPOL","ME_E","PZA"),
          ("D3","TOFU","ME_E",FUERA), ("D4S","FISHCHIPS","ME_D",FUERA), ("D4L","BURR","ME_D","CREMZAN")]),
 dict(num=7, titulo="23 – 29 nov", fechas=["2026-11-23","2026-11-24","2026-11-25","2026-11-26","2026-11-27","2026-11-28","2026-11-29"],
   filas=[("D4L","LENT1","ME_E","CREMVER"), ("D3","PULPO","ME_E","CENAV"), ("D2","CURRY","ME_D","CREMCAL"), ("D3","CARNEG","ME_E","CRI"),
          ("D4","TERI","ME_E",FUERA), ("D4S","RODA","ME_D",FUERA), ("D2",LIBRE,"ME_D",LIBRE)]),
 dict(num=8, titulo="30 nov – 6 dic", fechas=["2026-11-30","2026-12-01","2026-12-02","2026-12-03","2026-12-04","2026-12-05","2026-12-06"],
   filas=[("D1","SOLPIQ","ME_E","FAJ"), ("D4","ALBON","ME_E","SOPA"), ("D2","BBQ","ME_D","ENSHUEVO"), ("D1","POTG","ME_E","KEB"),
          ("D4","ARRPOL","ME_E",FUERA), ("D4S","DORSAL","ME_D",FUERA), ("D2","ARRGAMB","ME_D","CASTA")]),
]
def total_dia(fila):
    k = p = 0
    for clave in fila:
        if clave not in NO_PLATO:
            kc, pr, _, _ = macros_receta(R[clave]); k += kc; p += pr
    return k, p
# ---------------------------------------------------------------------------------------------------------------------
# CICLO DE 5 SEMANAS (28 de noviembre): desde la semana 9 (lunes 7 de diciembre) el menú son estas 5 semanas, que se
# repiten. Las normas de no repetir valen también de la semana 5 a la 1 (comprobar_ciclo). Para generar más semanas,
# sube ULTIMA_SEMANA: la 14 vuelve a ser la 1 del ciclo.
CICLO_SEMANA, CICLO_LUNES = 9, date(2026, 12, 7)
ULTIMA_SEMANA = 16
# 5 semanas de 7 filas (desayuno, comida, merienda, cena), de lunes a domingo. Desde el 27 de diciembre, el día que la
# comida lleva pollo, ternera o cerdo, la cena es la avena con leche y cacao (comprobar_avena, más abajo).
# 1 de enero de 2027 (por la noche), a petición de Guillermo: su kebab de tofu (TOFUTOR) va los viernes a mediodía, que esa noche cenan
# fuera, y sustituye también al arroz tres delicias con tofu, que sale del ciclo; y todo el pescado que va al horno (a la sal, en
# papillote o con patatas), los lunes (comprobar_dias_fijos, más abajo). Los viernes de la semana 4 siguen con el magro, porque esa semana
# el martes ya hay kebab de pollo (PARECIDOS). Lo que había esos días pasa al martes, al jueves o al fin de semana.
CICLO = [
 [("D4", "LUBSAL", "ME_E", "ENSHUEVO"), ("D1", "LENTJ", "ME_E", "TAC"), ("D2", "ESTOF", "ME_D", "CENAC"), ("D1", "BOLO", "ME_E", "CENAC"),
  ("D4", "TOFUTOR", "ME_E", FUERA), ("D4S", "CERSAL", "ME_D", FUERA), ("D4S", "SALM1", "ME_D", "FIN")],
 [("D1", "CARRI", "ME_E", "CENAC"), ("D1", "PULPO", "ME_E", "ENSHUEVO"), ("D4S", "POTG", "ME_D", "CRI"), ("D1", "ARRPOL", "ME_E", "CENAC"),
  ("D4", "TOFUTOR", "ME_E", FUERA), ("D4S", "ARRSEC", "ME_D", FUERA), ("D2", "RAPE", "ME_D", "CREMZAN2")],
 [("D1", "SALM2", "ME_E", "CREMCAL"), ("D4", "LENTJ", "ME_E", "FAJ"), ("D4S", "TERESC", "ME_D", "CENAC"), ("D1", "PASTEL", "ME_E", "CENAC"),
  ("D4", "TOFUTOR", "ME_E", FUERA), ("D4S", "BBQ", "ME_D", FUERA), ("D2", "SEPIA", "ME_D", "ENSHUEVO")],
 [("D1", "DORSAL", "ME_E", "CENAC"), ("D1", "PULPO", "ME_E", "KEB"), ("D4S", "ESTOF", "ME_D", "CENAC"), ("D1", "BOLO", "ME_E", "CENAC"),
  ("D4", "CERSAL", "ME_E", FUERA), ("D4S", "RISOT", "ME_D", FUERA), ("D2", "GCAL", "ME_D", "ENSHUEVO")],
 [("D1", "LENG", "ME_E", "CENAC"), ("D1", "ALBON", "ME_E", "CENAC"), ("D2", "MISO", "ME_D", "CENAC"), ("D1", "POTG", "ME_E", "ENSHUEVO"),
  ("D4", "TOFUTOR", "ME_E", FUERA), ("D4S", "CURRY", "ME_D", FUERA), ("D2", "ARRGAMB", "ME_D", "CASTA")],
]
# Las semanas 9 a 11 (7 a 27 de diciembre) ya pasaron cuando llegó la norma de la avena (27 de diciembre): se quedan con
# las cenas que tuvieron, las del ciclo de entonces. Y la 12 (28 de diciembre a 3 de enero) estaba en marcha cuando llegaron el
# kebab de tofu de los viernes y el pescado de horno de los lunes (1 de enero): se queda como se compró.
CICLO_ANTES = {
 9: [("D4", "LENTJ", "ME_E", "TAC"), ("D1", "BOLO", "ME_E", "FIN"), ("D2", "ESTOF", "ME_D", "CREMCAL"), ("D1", "ARR3D", "ME_E", "ENSHUEVO"),
      ("D4", "CERSAL", "ME_E", FUERA), ("D4S", "SALM2", "ME_D", FUERA), ("D4S", "LUBSAL", "ME_D", "CREMVER")],
 10: [("D1", "CARRI", "ME_E", "ENSHUEVO"), ("D1", "PULPO", "ME_E", "PZA"), ("D4S", "POTG", "ME_D", "KEB"), ("D1", "ALBON", "ME_E", "TOR"),
      ("D4", "ARRPOL", "ME_E", FUERA), ("D4S", "ARRSEC", "ME_D", FUERA), ("D2", "RAPE", "ME_D", "CREMZAN2")],
 11: [("D1", "LENTJ", "ME_E", "FAJ"), ("D4", "PASTAF", "ME_E", "FF2"), ("D4S", "TERESC", "ME_D", "SOPA"), ("D1", "ARR3D", "ME_E", "CREMCAL"),
      ("D4", "PASTEL", "ME_E", FUERA), ("D4S", "SALM1", "ME_D", FUERA), ("D2", "SEPIA", "ME_D", "ENSHUEVO")],
 12: [("D1", "RISOT", "ME_E", "CENAC"), ("D1", "PULPO", "ME_E", "CRI"), ("D4S", "ESTOF", "ME_D", "CENAC"), ("D1", "BOLO", "ME_E", "CENAC"),
      ("D4", "CERSAL", "ME_E", FUERA), ("D4S", "DORSAL", "ME_D", FUERA), ("D2", "GCAL", "ME_D", "ENSHUEVO")],
}
# Días sueltos que fueron distintos de lo que dice ahora su semana del ciclo: {semana: {día (0 = lunes): fila}}
COMO_FUE = {}
# Festivos: comida o cena que quedan libres, aviso para ese día y si cierran las tiendas (las compras pasan a la víspera)
FESTIVOS = {
 date(2026, 12, 24): dict(cena=LIBRE, aviso="Nochebuena: cena libre."),
 date(2026, 12, 25): dict(comida=LIBRE, cena=LIBRE, aviso="Navidad: comida y cena libres.", cerrado=True),
 date(2026, 12, 31): dict(cena=LIBRE, aviso="Nochevieja: cena libre."),
 date(2027, 1, 1): dict(comida=LIBRE, cena=LIBRE, aviso="Año Nuevo: comida y cena libres.", cerrado=True),
 # Cumpleaños (30 de diciembre): la cena de ese día es libre. Son de todos los años: al generar esas semanas, añadir la fecha.
 date(2027, 1, 11): dict(cena=LIBRE, aviso="Cumpleaños: cena libre."),
 date(2027, 5, 19): dict(cena=LIBRE, aviso="Cumpleaños: cena libre."),
}
# Semanas partidas (30 de diciembre): el batch del domingo solo puede llevar los primeros días y el resto se cocina entre
# semana. `filas` cambia días enteros (0 = lunes); `fuera_batch` son los platos que no entran en las tandas del domingo;
# `sin_aviso`, los que pierden los recordatorios de su plantilla porque van otro día; `avisos`, los que los sustituyen.
PARTIDAS = {
 14: dict(filas={1: ("D1", "BOLO", "ME_E", "CENAC"), 2: ("D2", "LENTJ", "ME_D", "ENSHUEVO"), 3: ("D1", "ESTOF", "ME_E", "CENAC")},
          fuera_batch={"LENTJ", "ESTOF", "TOFUTOR", "CERSAL", "ENSHUEVO", "FIN"}, sin_aviso={"BOLO", "ENSHUEVO", "TOFUTOR", "CERSAL"},
          duracion=["1 h 10 min, aproximadamente, para la boloñesa; después, el arroz meloso con gambones de la comida (unos 50 minutos)", None],
          avisos=[
   (2, "mañana", "Compra a las 9:00: todo lo que queda de la lista (de hoy al domingo). Los solomillos de los fingers del domingo, al congelador al llegar; las gambas cocidas, a la nevera."),
   (2, "", "Comida: lentejas con jamón, al momento (45 minutos): el sofrito en la olla a presión 8–10 minutos; las lentejas, el jamón, la patata, el caldo y las especias, 12–15 minutos desde que suba la válvula. De paso, cuece 8 huevos: 2 para las lentejas y 6 para la ensalada de esta noche. Antes de comer, deja el tofu del viernes en su adobo."),
   (2, "", "Por la tarde, cocina para el resto de la semana: el estofado del jueves en la Le Creuset (2 h 30 min, casi solo), el tofu del kebab del viernes en el horno (20 minutos a 200 °C) y el magro del sábado en el robot (1 hora). Todo, a la nevera."),
   (2, "", "Cena: ensalada de huevo y gambas (10 minutos): pela los huevos y machácalos con el yogur y las mostazas; añade las gambas escurridas, el apio y la cebolla morada. Con el pan tostado."),
   (4, "", TOFU_HOY),
   (5, "", CERSAL_HOY),
   (5, "", BROCOLI_HOY),
  ]),
}
MES_CORTO = ["", "ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
# Norma del 28 de noviembre: cuando a un día le falta proteína, la merienda por defecto es un batido de proteínas. Cuenta
# como «falta» no llegar a UMBRAL_PROTEINA g por persona (lo que pone cada día del menú, a partes iguales): con eso,
# Guillermo llega a sus ≈170 g con sus cazos de siempre. Los días con la cena fuera o libre no se miran.
UMBRAL_PROTEINA = 120
MERIENDA_BATIDO = {"ME_E": "ME_BE", "ME_D": "ME_BD"}
def con_batido(fila):
    d, c, m, ce = fila
    if c in NO_PLATO or ce in NO_PLATO or m not in MERIENDA_BATIDO: return fila
    return (d, c, MERIENDA_BATIDO[m], ce) if total_dia(fila)[1] < UMBRAL_PROTEINA else fila
# Y cuando falta una receta de cena, la cena por defecto es la avena con leche y cacao (CENAC).
CENA_POR_DEFECTO = "CENAC"
def semana_ciclo(num):
    """La semana `num` del calendario, sacada del ciclo: con sus fechas y con los festivos ya libres."""
    k = (num - CICLO_SEMANA) % len(CICLO); lunes = CICLO_LUNES + timedelta(weeks=num - CICLO_SEMANA); dom = lunes + timedelta(days=6)
    titulo = f"{lunes.day} – {dom.day} {MES_CORTO[dom.month]}" if lunes.month == dom.month else f"{lunes.day} {MES_CORTO[lunes.month]} – {dom.day} {MES_CORTO[dom.month]}"
    filas = []
    base = list(CICLO_ANTES.get(num, CICLO[k]))
    for i, fila in {**COMO_FUE.get(num, {}), **PARTIDAS.get(num, {}).get("filas", {})}.items(): base[i] = fila
    for i, (d, c, m, ce) in enumerate(base):
        f = FESTIVOS.get(lunes + timedelta(days=i), {})
        filas.append(con_batido((d, f.get("comida", c), m, f.get("cena", ce))))
    return dict(num=num, ciclo=k + 1, titulo=titulo, fechas=[(lunes + timedelta(days=i)).isoformat() for i in range(7)], filas=filas)
def montar_ciclo():
    """Quita de SEMANAS las semanas del ciclo y las vuelve a generar (se llama al final del módulo, con CICLO ya escrito)."""
    SEMANAS[:] = [s for s in SEMANAS if s["num"] < CICLO_SEMANA] + ([semana_ciclo(n) for n in range(CICLO_SEMANA, ULTIMA_SEMANA + 1)] if CICLO else [])
montar_ciclo()
PESCADOS = {"merluza": "merluza", "bacalao": "bacalao", "gambas": "gambas", "gambas_coc": "gambas", "gambones": "gambas", "calamar": "calamar",
            "sepia": "sepia", "pulpo": "pulpo", "dorada": "dorada", "rape": "rape", "rodaballo": "rodaballo", "lenguado": "lenguado o gallo", "salmon": "salmón", "lubina": "lubina", "dorada_sal": "dorada", "atun": "atún", "atun_fresco": "atún"}
PLATOS = ("comida", "cena")
# Cenas fijas, una por semana (la ensalada de huevo y gambas, pedida el 25 de noviembre): no cuentan en la norma
# de no repetir ni en la rotación de pescado
SEMANALES = {"ENSHUEVO"}
# Tampoco cuenta para no repetir la cena por defecto (la avena con leche y cacao): desde el 27 de diciembre va todos
# los días de carne a mediodía, varias veces por semana
# Y tampoco el kebab de tofu de los viernes: lo pidió así el 1 de enero de 2027 (4 de cada 5 viernes)
VIERNES = "TOFUTOR"
REPETIBLES = SEMANALES | {CENA_POR_DEFECTO, VIERNES}
def pescados_semana(s, sin=()):
    out = set()
    for fila in s["filas"]:
        for clave in fila:
            if clave not in NO_PLATO and clave not in sin:
                out |= {PESCADOS[c] for _, ings in R[clave]["grupos"] for c, _q, _t in ings if c in PESCADOS}
    return out
def comprobar_pescados():
    """Errores de la norma: merluza y bacalao nunca en la misma semana, y entre una y otra, al menos una semana sin ninguna de las dos; ningún pescado ni marisco dos semanas seguidas."""
    errores, previa = [], None
    for s in SEMANAS:
        p = pescados_semana(s, SEMANALES)
        if {"merluza", "bacalao"} <= p: errores.append(f"Semana {s['num']}: merluza y bacalao en la misma semana")
        if previa is not None and p & previa: errores.append(f"Semanas {s['num'] - 1} y {s['num']}: {', '.join(sorted(p & previa))} dos semanas seguidas")
        mb = {"merluza", "bacalao"}
        if previa is not None and p & mb and previa & mb and not (p & previa & mb):
            errores.append(f"Semanas {s['num'] - 1} y {s['num']}: merluza y bacalao sin una semana de por medio")
        previa = p
    return errores
# Familias: platos distintos que cuentan como el mismo para no repetir (norma del 28 de noviembre, cuando salieron
# lentejas tres semanas seguidas con recetas distintas): entre dos de la misma familia, una semana de por medio, y nunca
# dos en la misma semana. Si te parece que dos platos son el mismo, se añaden aquí.
FAMILIAS = {
 "lentejas": {"LENT1", "LENT2", "LENTJ"},
 "garbanzos": {"POTG", "GARBAC"},
 "guiso de ternera": {"ESTOF", "CARNEG", "JARD"},
 "crema de zanahoria": {"CREMZAN", "CREMZAN2"},
 "sopa de pollo": {"SOPA", "SOPAV"},
 "avena con leche": {"CENAV", "CENAC"},
 "pasta boloñesa": {"TOFU", "TOFU_D", "BOLO"},
 "guisantes con jamón": {"GUIS", "GUIS_D", "GUIS_T"},
 "bacalao a la vizcaína": {"VIZCA", "VIZCA_A"},
}
# Platos que no son el mismo pero se parecen tanto que no van en la misma semana (1 de enero): el kebab de tofu y el de pollo llevan el
# mismo adobo, la misma salsa de yogur y el mismo relleno.
PARECIDOS = [{"TOFUTOR", "KEB"}]
def familia(c):
    return next((f for f, cs in FAMILIAS.items() if c in cs), c)
def nombre_familia(f):
    return f if f in FAMILIAS else R[f]["nombre"]
def platos_semana(s):
    """Comidas y cenas de una semana (sin desayunos ni meriendas, que se repiten a propósito)."""
    return {c for fila in s["filas"] for c in fila if c not in NO_PLATO and R[c]["tipo"] in PLATOS}
def comprobar_repeticiones(desde=6):
    """Desde la semana `desde`: ninguna comida ni cena se repite de una semana a la siguiente; desde la 7 a la 8, tampoco
       otro plato de la misma familia (FAMILIAS: lentejas, garbanzos, guiso de ternera...), con una semana de por medio.
       El pescado lo vigila comprobar_pescados (nunca el mismo dos semanas seguidas)."""
    errores = []
    for a, b in zip(SEMANAS, SEMANAS[1:]):
        if a["num"] < desde: continue
        clave = familia if a["num"] >= 7 else (lambda c: c)
        rep = {clave(c) for c in platos_semana(a) - REPETIBLES} & {clave(c) for c in platos_semana(b) - REPETIBLES}
        if rep: errores.append(f"Semanas {a['num']} y {b['num']}: se repite {', '.join(nombre_familia(f) for f in sorted(rep))}"
                               " (entre los dos, una semana de por medio)")
    # Desde la semana 8: cenas ligeras (cremas, sándwiches, tortilla...). Kebab, fajitas, tacos, pizza o hamburguesa,
    # el día que la comida es de legumbre; si no, como mucho una vez a la semana. Nada de pescado de cena (23 de noviembre)
    for s in SEMANAS:
        if s["num"] < 8: continue
        sueltas = 0
        for i, f in enumerate(s["filas"]):
            comida, cena = f[1], f[3]
            if cena in NO_PLATO: continue
            if cena not in CENAS_LIGERAS | CENAS_RAPIDAS:
                errores.append(f"Semana {s['num']}, {DIAS[i].lower()}: {R[cena]['nombre']} no es una cena ligera")
            elif cena in CENAS_RAPIDAS and comida not in LEGUMBRES:
                sueltas += 1
        if sueltas > 1: errores.append(f"Semana {s['num']}: {sueltas} cenas tipo kebab o hamburguesa sin legumbre a mediodía (como mucho, una)")
    # Desde la semana 7: ningún plato, ni otro de su familia, se repite dentro de la misma semana (las lentejas, un solo
    # día; 22 de noviembre)
    for s in SEMANAS:
        if s["num"] >= 7:
            vistos = [familia(c) for f in s["filas"] for c in (f[1], f[3]) if c not in NO_PLATO and c != CENA_POR_DEFECTO]
            rep = sorted({c for c in vistos if vistos.count(c) > 1})
            if rep: errores.append(f"Semana {s['num']}: se repite dentro de la semana: {', '.join(nombre_familia(c) for c in rep)}")
    # Desde la semana 8: cada cena fija semanal, una vez a la semana (si un festivo deja libre esa cena, ninguna)
    for s in SEMANAS:
        if s["num"] >= 8:
            for k in sorted(SEMANALES):
                n = sum(f[3] == k for f in s["filas"])
                festivo = "ciclo" in s and any(f[3] == k for f in CICLO[s["ciclo"] - 1])
                if n != 1 and not (n == 0 and festivo): errores.append(f"Semana {s['num']}: {R[k]['nombre']} va una vez a la semana de cena (va {n})")
    # Desde la semana 7: los guisantes con jamón no son plato principal (fuera del plan, 21 de noviembre)
    for s in SEMANAS:
        if s["num"] >= 7 and {"GUIS", "GUIS_D", "GUIS_T"} & platos_semana(s):
            errores.append(f"Semana {s['num']}: guisantes con jamón (no es plato principal)")
    # Desde la semana 7: nada de pavo, ni en comidas ni en cenas (21 de noviembre)
    for s in SEMANAS:
        if s["num"] >= 7:
            con = [R[c]["nombre"] for f in s["filas"] for c in f if c not in NO_PLATO
                   and any(i in ("pavo", "pavo_fiambre") for _, ings in R[c]["grupos"] for i, _q, _t in ings)]
            if con: errores.append(f"Semana {s['num']}: lleva pavo: {', '.join(sorted(set(con)))}")
    # Lo de «una vez al mes» (arroz con secreto, dorada y lubina a la sal, 2 semanas de salmón) va ahora por vuelta del ciclo: comprobar_ciclo
    return errores
MENSUALES = ["ARRSEC", "DORSAL", "LUBSAL"]
CENAS_LIGERAS = {"CREMCAL", "CREMZAN", "CREMZAN2", "CREMVER", "SOPA", "SOPAV", "CASTA", "CENAV", "CENAC", "TOR", "TOM", "SANDTOR", "SANDMIX", "SANDPOL", "ENSHUEVO"}
CENAS_RAPIDAS = {"KEB", "FAJ", "TAC", "CRI", "FIN", "FF2", "BEX", "FPZ", "PZA"}
LEGUMBRES = {"LENT1", "LENT2", "LENTJ", "POTG"}
# Recetas que ha pasado Guillermo (enlaces, fotos del libro, capturas o texto). Norma del 25 de noviembre: tienen prioridad
# sobre las demás; para hacer sitio a un plato o resolver un choque de normas, sale una que no esté aquí. Cada receta
# nueva suya se añade a esta lista.
PROPIAS = {"CRI", "FF2", "TAC", "FAJ", "FIN", "KEB",                        # vídeos, 6 de octubre
           "LENTJ", "ARRPOL", "TERESC", "RISOT", "JARD", "POTG", "ALBON",   # fotos del libro del robot, 25 de octubre
           "CREMCAL", "CREMZAN", "CREMZAN2",                                # enlaces de Cecotec, 26 de octubre
           "SOPA", "CASTA", "ARRSEC", "ESTOF", "ENSHUEVO",                  # 15 a 25 de noviembre
           "SOPAV", "CENAC", "MISO",                                        # 28 de noviembre: sopa casera, su cena por defecto y la ternera al miso
           "CARRI",                                                         # 3 de diciembre: carrilleras al Pedro Ximénez (de ternera)
           "TOFUTOR"}                                                       # 1 de enero de 2027: kebab de tofu especiado con salsa de yogur
# Guisos largos que van en la Le Creuset a fuego mínimo durante el batch: como solo hay una, nunca dos la misma semana.
# No son de la misma familia (no cuentan para no repetir tipo de plato de una semana a otra): son platos distintos.
LE_CREUSET = {"ESTOF", "MISO", "CARRI"}
# Platos con frecuencia fija en cada vuelta del ciclo: el estofado, «cada dos semanas» (22 de noviembre), y la pasta
# boloñesa con carne picada, «al menos cada par de semanas» (28 de noviembre). Con 5 semanas, dos veces: cada 2 o 3 semanas.
FRECUENCIA_CICLO = {"ESTOF": 2, "BOLO": 2}
# Recetas suyas que no entran en el ciclo, con el motivo (comprobar_ciclo avisa si falta alguna que no esté aquí)
PROPIAS_FUERA = {
 "JARD": "es el mismo guiso que su estofado, que es el que pidió como habitual (22 de noviembre)",
 "CREMZAN": "llevaba calamar y el pescado no va de cena: entra como CREMZAN2, con tosta de jamón y mozzarella",
 "SOPA": "con la avena de cena los días de carne a mediodía (27 de diciembre) quedaban 15 cenas por vuelta para 16: sus 11 cenas y la "
         "ensalada de huevo de cada semana. Salió esta por ser de la misma familia que su sopa casera (SOPAV)",
 # 29 de diciembre: no quiso la ensaladilla de pasta (PASTAF) y, al preguntarle, eligió platos con carne en su sitio (BBQ y CURRY)
 # sabiendo que salían del ciclo estas dos cenas suyas. Desde el 1 de enero esos dos platos van en sábado, pero las cenas de diario
 # que quedan sin receta (los lunes de dorada y de lenguado) siguen con la avena: las dos sopas llevan pollo y esas semanas ya tienen sus
 # 2 platos, y la Big Mac sumaría otra ración de carne roja en la semana que más lleva (albóndigas y ternera al miso)
 "FF2": "es carne roja y la única semana con sitio (la 5) ya lleva albóndigas y ternera al miso. Sigue como opción para los sábados que "
        "cenen en casa",
 "SOPAV": "lleva pollo, y las semanas con una cena libre (la 4 y la 5) ya tienen sus 2 platos de pollo",
}
POLLO = {"pechuga", "solomillo"}
def lleva_pollo(c):
    return c not in NO_PLATO and any(i in POLLO for _, ings in R[c]["grupos"] for i, _q, _t in ings)
def comprobar_pollo(desde=CICLO_SEMANA):
    """Desde el ciclo (28 de noviembre): como mucho 2 platos con pollo a la semana, contando comidas y cenas y cualquier plato
       que lo lleve (también sopas, cremas y arroces). Y nunca pollo en la comida y en la cena del mismo día."""
    errores = []
    for s in SEMANAS:
        if s["num"] < desde: continue
        con = [R[c]["nombre"] for f in s["filas"] for c in (f[1], f[3]) if lleva_pollo(c)]
        if len(con) > 2: errores.append(f"Semana {s['num']}: {len(con)} platos con pollo (como mucho, 2): {', '.join(con)}")
        for i, f in enumerate(s["filas"]):
            if lleva_pollo(f[1]) and lleva_pollo(f[3]): errores.append(f"Semana {s['num']}, {DIAS[i].lower()}: pollo en la comida y en la cena")
    return errores
# Norma del 27 de diciembre: el día que a mediodía hay pollo o algo con carne de ternera o de cerdo, la cena es la avena
# con leche y una cucharada de cacao (CENA_POR_DEFECTO). Cuenta la carne como tal, entera o picada; el jamón que llevan
# las lentejas o el arroz tres delicias no cuenta (si contara, casi todas las cenas serían avena).
# Las cenas fuera o libres no se tocan. Vale desde la semana 12 (28 de diciembre).
AVENA_SEMANA = 12
CARNE = POLLO | {"ternera", "ternera_guiso", "ternera_pieza", "carrillera", "picada_mixta", "magro_cerdo", "solomillo_cerdo", "secreto"}
def lleva_carne(c):
    return c not in NO_PLATO and any(i in CARNE for _, ings in R[c]["grupos"] for i, _q, _t in ings)
def comprobar_avena(desde=AVENA_SEMANA):
    errores = []
    semanas = [(f"Semana {s['num']}", s["filas"]) for s in SEMANAS if s["num"] >= desde] + [(f"Ciclo, semana {i + 1}", f) for i, f in enumerate(CICLO)]
    for nombre, filas in semanas:
        for i, f in enumerate(filas):
            if lleva_carne(f[1]) and f[3] not in NO_PLATO and f[3] != CENA_POR_DEFECTO:
                errores.append(f"{nombre}, {DIAS[i].lower()}: {R[f[1]]['nombre']} a mediodía y {R[f[3]]['nombre']} de cena (con carne a mediodía, la cena es la avena con leche y cacao)")
    return errores
# Días fijos, pedidos el 1 de enero de 2027: el pescado que va al horno, los lunes; el kebab de tofu, los viernes. Desde la semana 13.
DIAS_FIJOS_SEMANA = 13
PESCADO_HORNO = {"LUBSAL", "DORSAL", "LENG", "SALM2", "DORADA", "RODA", "FISHCHIPS"}
def comprobar_dias_fijos():
    errores = []
    semanas = [(f"Semana {s['num']}", s["filas"]) for s in SEMANAS if s["num"] >= DIAS_FIJOS_SEMANA] + [(f"Ciclo, semana {i + 1}", f) for i, f in enumerate(CICLO)]
    for nombre, filas in semanas:
        for i, f in enumerate(filas):
            if f[1] in PESCADO_HORNO and i != 0: errores.append(f"{nombre}, {DIAS[i].lower()}: {R[f[1]]['nombre']} (el pescado de horno va los lunes)")
            if f[1] == VIERNES and i != 4: errores.append(f"{nombre}, {DIAS[i].lower()}: {R[f[1]]['nombre']} (va los viernes)")
    return errores
# El yogur de la avena (1 de enero de 2027): los días de gimnasio (lunes, martes, jueves y viernes) que la cena es la avena, un yogur
# +Proteínas natural, sin sabor, para cada uno: eran los días con menos proteína. Los miércoles no: ese día el segundo cazo va de postre.
YOGUR_SEMANA, YOGUR_DIAS = 13, {0, 1, 3, 4}
def con_yogur(s, i):
    """¿Lleva yogur la cena del día `i` (0 = lunes) de la semana `s`?"""
    return s["num"] >= YOGUR_SEMANA and i in YOGUR_DIAS and s["filas"][i][3] == CENA_POR_DEFECTO
def comprobar_ciclo():
    """La vuelta del ciclo: de la semana 5 a la 1 no se repite ningún plato (ni otro de su familia) ni ningún pescado, y
       merluza y bacalao guardan su semana de por medio. En cada vuelta entran el arroz con secreto, la dorada y la lubina a
       la sal y 2 semanas de salmón, la cena fija de cada semana y todas las recetas de Guillermo menos las de PROPIAS_FUERA."""
    errores = []
    if not CICLO: return errores
    sem = [dict(num=i + 1, filas=f) for i, f in enumerate(CICLO)]
    for i, a in enumerate(sem):
        b = sem[(i + 1) % len(sem)]
        rep = {familia(c) for c in platos_semana(a) - REPETIBLES} & {familia(c) for c in platos_semana(b) - REPETIBLES}
        if rep: errores.append(f"Ciclo, semanas {a['num']} y {b['num']}: se repite {', '.join(nombre_familia(f) for f in sorted(rep))}")
        pa, pb = pescados_semana(a, SEMANALES), pescados_semana(b, SEMANALES)
        if pa & pb: errores.append(f"Ciclo, semanas {a['num']} y {b['num']}: {', '.join(sorted(pa & pb))} dos semanas seguidas")
        mb = {"merluza", "bacalao"}
        if pa & mb and pb & mb and not (pa & pb & mb): errores.append(f"Ciclo, semanas {a['num']} y {b['num']}: merluza y bacalao sin una semana de por medio")
        for k in sorted(SEMANALES):
            n = sum(f[3] == k for f in a["filas"])
            if n != 1: errores.append(f"Ciclo, semana {a['num']}: {R[k]['nombre']} va una vez a la semana de cena (va {n})")
        con = [c for f in a["filas"] for c in (f[1], f[3]) if lleva_pollo(c)]
        if len(con) > 2: errores.append(f"Ciclo, semana {a['num']}: {len(con)} platos con pollo")
        for par in PARECIDOS:
            if par <= platos_semana(a): errores.append(f"Ciclo, semana {a['num']}: {' y '.join(R[c]['nombre'] for c in sorted(par))} la misma semana (se parecen demasiado)")
    platos = set().union(*(platos_semana(s) for s in sem))
    for k in MENSUALES:
        if k not in platos: errores.append(f"Ciclo: falta {R[k]['nombre']} (una vez en cada vuelta)")
    for k, n in FRECUENCIA_CICLO.items():
        hay = sum(f[1] == k or f[3] == k for s in sem for f in s["filas"])
        if hay != n: errores.append(f"Ciclo: {R[k]['nombre']} va {hay} veces en cada vuelta (tienen que ser {n})")
    for s in sem:
        lc = sorted(LE_CREUSET & platos_semana(s))
        if len(lc) > 1: errores.append(f"Ciclo, semana {s['num']}: {', '.join(R[c]['nombre'] for c in lc)} la misma semana (todos van en la Le Creuset)")
    ns = sum("salmón" in pescados_semana(s) for s in sem)
    if ns != 2: errores.append(f"Ciclo: salmón en {ns} semana(s); tienen que ser 2")
    for k in sorted(PROPIAS - platos - set(PROPIAS_FUERA)):
        errores.append(f"Ciclo: falta {R[k]['nombre']}, que es receta de Guillermo (o apúntala en PROPIAS_FUERA con el motivo)")
    return errores
def comprobar_todo():
    from batch import comprobar_fuegos
    from consejos import comprobar as comprobar_salud
    return comprobar_pescados() + comprobar_repeticiones() + comprobar_pollo() + comprobar_avena() + comprobar_ciclo() + comprobar_dias_fijos() + comprobar_brocoli() + comprobar_fuegos(BATCH) + comprobar_salud({c for s in CICLO for f in s for c in f if c not in NO_PLATO})
CAMBIOS = {
 "LENT1": "Solomillos en vez de contramuslo, mucho menos aceite y sin chorizo; pimiento rojo en vez de calabacín; la patata es el extra para días de entreno.",
 "LENT2": "Huevo cocido añadido para la proteína (la original es vegana) y 80 g de lentejas en vez de 150; el arroz es el extra para días de entreno.",
 "GARBAC": "Tomate triturado natural en vez de tomate frito; versión sin espinacas.",
 "VIZCA": "Sin vino ni coñac, la mitad de ajo, aceite medido y sofrito tapado para gastar menos aceite.",
 "FISHCHIPS": "Merluza rebozada al horno o airfryer en vez de frita con cerveza; tártara de yogur con alcaparras (sin pepinillos); guisantes con AOVE en vez de mantequilla.",
 "MERTAC": "Rebozado al horno en vez de frito; yogur en vez de queso fresco; canónigos en vez de col.",
 "TOFU": "Tomate triturado natural en vez de frito; mozzarella fresca en vez de rallada.",
 "TOFU_D": "Tomate triturado natural en vez de frito; mozzarella fresca en vez de rallada.",
 "GUIS": "Tosta de atún en vez de salmón ahumado con queso crema; huevo añadido para más proteína.",
 "GUIS_D": "Huevo añadido para más proteína.",
 "BBQ": "Solomillos en vez de alitas; mozzarella en vez de queso de cabra; granada en vez de higos.",
 "CURRY": "Mozzarella fresca en vez de rallada; sin nata ni leche de coco.",
 "BURR": "Canónigos en vez de lechuga, tomate triturado en vez de frito y aguacate en vez de guacamole.",
 "TOR": "Más claras y algo menos de patata para subir la proteína.",
 "PZA": "Yogur +Proteínas y mozzarella light; jamón cocido extra en vez del bonito del vídeo (no queréis atún); masa algo más pequeña.",
 "TAT": "Atún en vez de salmón (el salmón sale alto en tu test).",
 "FCE": "Jamón cocido en vez de pavo; yogur +Proteínas en vez de cottage, un huevo cambiado por claras y sin calabacín (más pimiento).",
 "TOM": "Mozzarella light en vez de queso rallado; más huevo y pollo para llegar a la proteína.",
 "FPZ": "Mozzarella light en vez de queso rallado y brie; tomate triturado; pollo añadido.",
 "BEX": "Canónigos en vez de lechuga; pollo en vez de carne picada sobrante.",
 "VIZCA_A": "Sin vino ni coñac, la mitad de ajo, aceite medido y sofrito tapado para gastar menos aceite; arroz integral en vez de patata para que el táper aguante y se pueda congelar.",
 "GUIS_T": "Huevo cocido para más proteína y patata en dados para que sea un plato completo de táper.",
 "LENTJ": "Más lenteja y verdura por persona y la mitad de ajo; caldo bajo en sal en vez de la pastilla; huevo duro y patata para que sea un plato completo. El libro es para 6, y en la foto no se ve la temperatura del sofrito: 120 °C.",
 "POTG": "Garbanzos de bote y más cantidad; acelgas en vez de espinacas (41 en tu test); medio diente de ajo por persona; caldo de verduras bajo en sal.",
 "JARD": "Sin vino (alcohol 51 en tu test), con más caldo; la mitad de aceite y de jamón; algo menos de carne y de patata por persona.",
 "ARRPOL": "Solomillos en dados en vez de pollo deshuesado picado; menos arroz y aceite; caldo bajo en sal. El libro lo deja hasta 1 hora: con solomillos basta con que hierva antes de echar el arroz. Judías verdes: no salen en tu test y las has aceptado, aunque son de la misma planta que las alubias (47).",
 "TERESC": "Caldo y un poco de balsámico en vez del vino tinto (alcohol 51 en tu test); la verdura del escalfado, triturada, hace de salsa; patata y canónigos de guarnición.",
 "ALBON": "Al horno o en la airfryer en vez de rebozadas en harina y fritas; pan integral en vez de pan de molde; menos ajo; con salsa de tomate y verduras y arroz integral para que sea un plato completo. La ternera y el cerdo magros salen bien en tu test.",
 "RIOJ": "Sin azúcar; la mitad de ajo y el aceite medido; una sola cebolla, en la salsa (Arguiñano rehoga otra aparte); con patata para que sea un plato completo de táper.",
 "PILPIL": "Menos aceite en la salsa (el que sobra, colado, sirve para cocinar), un diente de ajo por persona que puedes no comerte, y patata cocida y pimiento asado de guarnición, como lo sirve Arguiñano pero sin freír los pimientos.",
 "CREMCAL": "AOVE en vez de mantequilla (45 en tu test); pipas de calabaza por encima y una tortilla de claras con jamón cocido de segundo para llegar a la proteína. La web no dice raciones: cantidades calculadas para 4 y pasadas a 2.",
 "CREMZAN": "Leche normal en vez de evaporada; caldo bajo en sal; calamar a la plancha por encima para llegar a la proteína (en vez de gambas, que ya hay el domingo anterior). La web no dice raciones: cantidades calculadas para 4 y pasadas a 2.",
 "CREMZAN2": "Leche normal en vez de evaporada; caldo bajo en sal; tosta de jamón y mozzarella y un yogur +Proteínas para llegar a la proteína (antes llevaba calamar a la plancha, pero el pescado no va de cena). La web no dice raciones: cantidades calculadas para 4 y pasadas a 2.",
 "ARRGAMB": "Gambones enteros en vez de colas peladas, para hacer el fumet con sus cabezas (lo que propone la receta si no tienes caldo); 70 g de arroz por persona en vez de 100 y el aceite medido.",
 "GCAL": "Sin vermut (alcohol 51 en tu test): un poco más de agua; carne de choricero de bote en vez de choriceros y ñoras en remojo (valen si los tienes); 2 ajos frescos por persona en vez de 3 (ajo 43) y el aceite medido; algo más de calamar y de patata para que sea un plato completo. La receta es para 4: cantidades pasadas a 2.",
 "PULPO": "Con pulpo ya cocido (envasado) en vez de cocer uno entero: 25 minutos en total; el aceite, medido. La receta es para 4: cantidades pasadas a 2.",
 "SEPIA": "Sin vino; tomate triturado natural en vez de salsa de tomate; la mitad de aceite y de ajo. La receta es para 4: cantidades pasadas a 2.",
 "DORADA": "Agua o caldo de pescado en vez del vino blanco; una dorada de ración por persona y más patata (la receta pone 500 g de dorada para los dos); la mitad de aceite y de ajo.",
 "RAPE": "Rape limpio congelado y caldo de pescado de brik (la receta hace el caldo con la cabeza y la espina); el aceite, medido, y la mitad de ajo. La receta es para 4: cantidades pasadas a 2.",
 "LUBSAL": "Pisto sin calabacín (te sienta mal): con cebolla, pimientos y tomate, y el aceite medido; patata cocida para que sea un plato completo; una lubina de ración por persona. La receta es para 4: cantidades pasadas a 2.",
 "DORSAL": "Doradas de ración (una por persona) en vez de una pieza de 2 kg, a 190 °C como recomienda la receta para piezas pequeñas; sin mayonesa ni alioli: patata cocida con AOVE y una ensalada de tomate para que sea un plato completo.",
 "SALM1": "Medio diente de ajo por persona en vez de uno y medio (ajo 43 en tu test) y el aceite medido. Salmón: 45 en tu test, lo comes con moderación (decisión tuya del 15 de noviembre). La receta es para 4: cantidades pasadas a 2.",
 "SALM2": "Zanahoria en tiras en vez de calabacín y medio diente de ajo; el salmón, pesado (150 g por persona; la receta no lo dice). Salmón: 45 en tu test, con moderación. La receta es para 1: cantidades pasadas a 2.",
 "CASTA": "Boniato en vez de castañas (se encuentra todo el año en Mercadona y da la misma crema dulce y espesa, con menos kcal); menos agua (2 L para dos no caben en el vaso del robot); un huevo pochado por persona en vez de uno para los dos. El boniato no sale en tu test.",
 "TERI": "Sin mirin ni sake (alcohol 51 en tu test): agua y un chorrito de limón; miel medida (una cucharadita por persona) en vez de azúcar; soja baja en sal; solomillos en vez de pechuga o muslo; con judías verdes, zanahoria y pimiento salteados para que sea un plato completo de táper, y el arroz medido.",
 "ESTOF": "Sin vino tinto (alcohol 51 en tu test): una cucharadita de balsámico; 340 g de carne para los dos en vez de 650 y algo menos de patata, para que cuadre con las kcal del día; un diente de ajo en vez de tres (ajo 43); el aceite, medido.",
 "SOLPIQ": "La salsa, solo con cebolla, piquillos y caldo (sin nata ni vino); el aceite, medido; con patata y pan para que sea un plato completo de táper.",
 "CARNEG": "Sin vino (alcohol 51 en tu test): caldo de carne; el aceite, medido; ternera de guisar magra. Cantidades para 2.",
 "CREMVER": "Judías verdes y zanahoria en vez del calabacín (te sienta mal); caldo de verduras; jamón crujiente como en la receta y huevos cocidos de segundo para que sea una cena completa. La receta es para 4: cantidades pasadas a 2.",
 "LENG": "Con cama de patata, cebolla y pimiento verde para que sea un plato completo; el aceite, medido (12 ml por persona: el vídeo de los gallos pone 100 ml para tres) y medio diente de ajo por persona (ajo 43 en tu test). Ni el lenguado ni el gallo salen en tu test. La misma receta vale para los dos: comprad el que haya ese día.",
 "RODA": "Sin vino blanco (alcohol 51 en tu test): caldo de pescado; el aceite, medido (la receta pone un buen chorro); un solo diente de ajo para los dos (ajo 43). Rodaballo: verde en tu test.",
 "ARRSEC": "Secreto ibérico en vez de carrilleras (en tiras y dorado al principio, así no necesita 1 hora); sin Pedro Ximénez ni vino tinto (alcohol 51 en tu test): caldo y un poco de balsámico; 70 g de arroz por persona en vez de 90 y el aceite medido; la mitad de ajos tiernos (ajo 43).",
 "ENSHUEVO": "Apio en vez de pepino (45 en tu test), yogur +Proteínas en vez de griego ligero y 40 g de pan integral tostado para que la cena no se quede corta. Cantidades de la receta, por persona. La receta dice 390 kcal y 46 g de proteína por ración; con el pan, ≈473 kcal y 49 g.",
 "SOPA": "Pasada a vuestra Mambo (la original se hace en una olla); un huevo pochado por persona en vez de uno para los dos; la pechuga, pesada (unos 180 g por persona) y las especias, concretadas.",
 "SOPAV": "La receta es para 4 raciones de primero: como cena única, la receta entera para los dos (150 g de pollo por persona). 1 cucharada de aceite para los dos en vez de 3 y 1 diente de ajo en vez de 2 (ajo 43 en tu test). Pasada a vuestra Mambo (también vale en la olla, como la original); el pan, como dice la receta.",
 "MISO": "En la Le Creuset a fuego mínimo (no tenéis olla lenta), 2 h 30 a 3 horas; medio diente de ajo por persona en vez de uno y pico (ajo 43 en tu test); soja baja en sal; 170 g de carne por persona; con judías verdes para que sea un plato completo de táper. La receta, en inglés, no dice raciones: cantidades calculadas para 2.",
 "BOLO": "Sin vino tinto (alcohol 51 en tu test): caldo de carne; sin panceta y con algo más de ternera magra (150 g por persona); mozzarella en vez del parmesano (queso curado 55); sin apio; 80 g de pasta por persona en vez de 100 y el aceite medido. La receta es para 4: cantidades pasadas a 2.",
 "RISOT": "Con pollo; sin mantequilla (45) ni parmesano (queso curado 55): un poco de mozzarella fresca al final; sin vino; más puerro y setas (no champiñón, 43 en tu test); menos jamón y caldo bajo en sal.",
 "CERSAL": "Magro sin grasa en vez de cabeza de lomo, y 170 g por persona (la receta pone 1 kg para 3 o 4); caldo en vez del vino blanco, como ofrece la propia receta (alcohol 51 en tu test); medio diente de ajo por persona en vez de uno; el aceite, medido; con patata y pan para que sea un plato completo de táper.",
 "ARR3D": "Cantidades pesadas (el vídeo no las da): 60 g de arroz y 150 g de tofu por persona; con zanahoria, como el tres delicias del segundo vídeo; sin gambas.",
 "PASTEL": "Carne picada magra, 150 g por persona; mozzarella light en vez de queso rallado y tomate triturado natural en vez de frito; medio huevo en el puré, como hace Arguiñano en el suyo de patata, para que aguante el táper y el congelador; sin vino.",
 "CARRI": "De ternera, como dijiste; sin Pedro Ximénez (alcohol 51 en tu test): dos cucharaditas de balsámico y una de miel por persona le dan el punto dulce, y la cocción es igual de lenta; 180 g de carne por persona (la receta pone 1 kg sin decir para cuántos); el aceite, medido; el pimentón y el tomate, que salen en los pasos pero no en los ingredientes, van en la lista; con puré de patata y pan para mojar, para que sea un plato completo de táper.",
 "TOFUTOR": "Es tu receta, con tus especias y tus medidas para los dos. He puesto yo lo que no decías: un bloque de tofu de 400 g, 180 g de yogur para la salsa, 5 tortitas y 2 tomates. Con yogur +Proteínas y no con queso batido, que es queso fresco (45 en tu test). La cucharadita de ajo en polvo es la tuya; el ajo te sale 43: si un día te sienta pesado, la mitad. La canela, de Ceilán.",
 "PASTAF": "Con huevo duro (la original no lleva) y mahonesa proteica de huevo cocido y yogur en vez de la de huevo crudo, que no aguanta 3 días en el táper; 80 g de jamón por persona y algo menos de pasta; carne de choricero de bote en vez de cocer los pimientos.",
}
# 1 de enero de 2027, tras los vídeos del canal «Dr. Veller» (`veller/SINTESIS.md`): brócoli en dos comidas de cada semana del ciclo
# (ya se aconsejaba y ningún plato lo llevaba), la mitad de jamón, y arándanos y canela en la avena de la cena.
CON_BROCOLI = ["ARR3D", "CERSAL", "PULPO", "CARRI", "SALM1", "SALM2", "SOLPIQ", "LENG", "ALBON", "PASTEL"]
MITAD_JAMON = ["LENTJ", "ARR3D", "CREMCAL", "CREMZAN2"]
CAMBIOS.setdefault("CENAC", "Desde el 1 de enero lleva arándanos (fibra y polifenoles) y canela de Ceilán. El cacao, puro y el mismo de siempre. Los días de gimnasio, además, un yogur +Proteínas natural, sin sabor, para llegar a la proteína.")
for _k in MITAD_JAMON: CAMBIOS[_k] = (CAMBIOS.get(_k, "") + " Desde el 1 de enero, la mitad de jamón: es carne curada.").strip()
for _k in CON_BROCOLI: CAMBIOS[_k] = (CAMBIOS.get(_k, "") + " El brócoli con mostaza lo he puesto yo el 1 de enero; no es de la receta." + (" A cambio, menos pan, para que las calorías no suban." if _k in ("PULPO", "SOLPIQ", "CERSAL") else "")).strip()
def comprobar_brocoli():
    """Brócoli en dos comidas de cada semana del ciclo, como mínimo."""
    return [f"Ciclo, semana {i + 1}: brócoli en {n} comida(s)" for i, s in enumerate(CICLO) if (n := sum(f[1] in CON_BROCOLI for f in s)) < 2]
from batch import BATCH as _BATCH_FIJOS, CICLO_BATCH, NORMAS, instanciar, AVENA_HOY, AVENA_YOGUR
from batch_antes import CICLO_BATCH_ANTES   # las semanas 9 a 12, como fueron
def _batch_ciclo(s):
    """El batch de una semana del ciclo: la plantilla de su semana, con fechas, sin lo que un festivo deja libre."""
    ant = SEMANAS[SEMANAS.index(s) - 1]; lunes = date.fromisoformat(s["fechas"][0])
    presentes = {c for f in s["filas"] for c in (f[1], f[3])} | {ant["filas"][6][1], ant["filas"][6][3]}
    dias = [lunes + timedelta(days=i) for i in range(-1, 7)]
    avisos = [(d, FESTIVOS[d]["aviso"]) for d in dias if d in FESTIVOS]
    avisos += [(lunes + timedelta(days=i), AVENA_YOGUR if con_yogur(s, i) else AVENA_HOY) for i, f in enumerate(s["filas"]) if f[3] == CENA_POR_DEFECTO]
    tpl = (CICLO_BATCH_ANTES if s["num"] in CICLO_ANTES else CICLO_BATCH)[s["ciclo"]]
    cerrado = {d for d in dias if FESTIVOS.get(d, {}).get("cerrado")}
    partida = PARTIDAS.get(s["num"])
    if not partida: return instanciar(tpl, lunes, presentes, avisos, cerrado)
    # Semana partida: las tandas, sin lo que se cocina entre semana; los recordatorios, sin los de los platos movidos y con los suyos
    b = instanciar(tpl, lunes, presentes - partida["fuera_batch"], (), cerrado)
    rec = instanciar(tpl, lunes, presentes - partida["sin_aviso"], avisos, cerrado, extra=[(lunes + timedelta(days=i), m, t) for i, m, t in partida["avisos"]])
    b["recordatorios"] = rec["recordatorios"]
    for t, d in zip(b["tandas"], partida.get("duracion", ())):
        if d: t["duracion"] = d
    return b
BATCH = {**{n: b for n, b in _BATCH_FIJOS.items() if n < CICLO_SEMANA}, **{s["num"]: _batch_ciclo(s) for s in SEMANAS if "ciclo" in s}}
# Notas de la compra: las de cada semana del ciclo y, delante, las de las semanas con festivos
NOTA_CICLO = {
 1: "Las 2 lubinas de la comida del lunes se hacen a la sal: enteras y sin escamar. Frescas, a la parte más fría de la nevera (dos días como mucho); congeladas, a la nevera el domingo por la noche. El salmón de la comida del domingo no lo compréis hoy, sino el sábado que viene, con la compra de la semana siguiente (o congelado).",
 2: "Las carrilleras de ternera (carrillada de vacuno) son para el batch de mañana: si las compráis congeladas, a la nevera en cuanto lleguéis a casa. El secreto ibérico del arroz del sábado va al congelador en el batch de mañana. El pulpo del martes viene cocido y envasado: mirad la fecha.",
 3: "El salmón del lunes va al horno, en papillote: fresco, a la parte más fría de la nevera; congelado, a la nevera el domingo por la noche. La carne picada del pastel se cocina en el batch de mañana, y los solomillos de la barbacoa del sábado van al congelador, ya en su adobo. La granada de la ensalada del sábado, entera (se desgrana al momento). La sepia del domingo, congelada.",
 4: "Las 2 doradas de la comida del lunes se hacen a la sal: enteras y sin escamar. Frescas, a la parte más fría de la nevera (dos días como mucho); congeladas, a la nevera el domingo por la noche. El pulpo del martes viene cocido y envasado: mirad la fecha. La pechuga del risotto del sábado va al congelador en el batch de mañana. El calamar del domingo, congelado.",
 5: "Los lenguados o gallos son para la comida del lunes: frescos, el que haya hoy, y a la parte más fría de la nevera (dos días como mucho); congelados, a la nevera el domingo por la noche. Los gambones del arroz del domingo, congelados. Los solomillos del gratinado del sábado y la pechuga de la crema del domingo van al congelador en el batch de mañana.",
}
# Las notas de las semanas 9 a 12, las que tuvieron
NOTA_CICLO_ANTES = {
 1: "Las 2 lubinas de la comida del domingo se hacen a la sal: enteras y sin escamar. Mejor frescas: no las compréis hoy, sino el sábado que viene, con la compra de la semana siguiente. El salmón de la comida del sábado, fresco el viernes (o congelado, y a la nevera la noche antes).",
 2: "Las carrilleras de ternera (carrillada de vacuno) son para el batch de mañana: si las compráis congeladas, a la nevera en cuanto lleguéis a casa. El secreto ibérico del arroz del sábado va al congelador en el batch de mañana. El pulpo del martes viene cocido y envasado: mirad la fecha.",
 3: "La carne picada de la Big Mac del martes va al congelador en el batch de mañana, y la del pastel se cocina ese día. El salmón de la comida del sábado, fresco el viernes (o congelado, y a la nevera la noche antes). La sepia del domingo, congelada.",
 4: "Las 2 doradas de la comida del sábado se hacen a la sal: enteras y sin escamar. Mejor frescas, compradas el viernes o el mismo sábado; si no, congeladas enteras, y a la nevera la noche antes. El pulpo del martes viene cocido y envasado: mirad la fecha. El calamar del domingo, congelado.",
}
# Lo que añade a esas notas el ciclo del 27 de diciembre (las semanas de antes no lo llevan)
NOTA_AVENA = {
 1: "Los solomillos de pollo de los fingers son para la cena del domingo: van al congelador en el batch de mañana.",
}
NOTA_FESTIVOS = {
 11: "Semana de Navidad: la cena del jueves 24 (Nochebuena) y la comida y la cena del viernes 25 quedan libres y no están en la lista. El salmón de la comida del sábado 26, compradlo el jueves 24 (el 25 cierran las tiendas), o congelado y a la nevera la noche antes.",
 14: "Semana partida: el sábado 9 comprad solo las 2 lubinas (comida del lunes), lo de la boloñesa (comida del martes) y el pisto y la patata de las lubinas; en el batch del domingo 10, solo la boloñesa. El resto de la lista, el miércoles 13 a las 9:00; ese día se hacen las lentejas al momento y se cocina lo de jueves, viernes y sábado. La cena del lunes 11 es libre y no está en la lista.",
 12: "Semana de Año Nuevo: la cena del jueves 31 (Nochevieja) y la comida y la cena del viernes 1 quedan libres y no están en la lista. Las doradas de la comida del sábado 2, compradlas el jueves 31 (el 1 cierran las tiendas), o congeladas y a la nevera la noche antes.",
}
NOTA_COMPRA = {
 3: "La compra de esta semana ya está hecha (sábado 24). Con los cambios solo falta: 140 g de jamón cocido extra para la pizza del martes, un pimiento rojo para el pil pil y la fajicesta y una guindilla o cayena si no tenéis. Os sobran 2 latas de atún y 400 g de garbanzos (los garbanzos, para el potaje del miércoles 4).",
 4: "No compréis los garbanzos: os sobran de la semana pasada (ya no los lleva el bacalao).",
 5: "La compra de esta semana ya está hecha. El domingo 15 ya no hay tacos de merluza, sino arroz meloso con gambones: el sábado 14, con la compra de la semana 6, añadid 500 g de gambones crudos congelados (unos 12), 140 g de arroz bomba (o redondo, si os queda), 60 g más de pimiento rojo y 30 g de verde, media cebolla, un trozo de puerro (40 g), 120 g de tomate triturado y azafrán si no tenéis. Si ya comprasteis la merluza (340 g), dejadla en el congelador para el fish & chips del sábado 21; las tortillas de maíz, la piña y la lima os sobran.",
 6: "Si comprasteis la merluza de los tacos de la semana pasada (340 g), no compréis más: os vale para el fish & chips del sábado 21.",
 7: "Si ya habéis hecho la compra con la lista anterior: os sobran los guisantes, el jamón, el secreto (al congelador, para el arroz del sábado 19 de diciembre), el pavo, el salmón (congelado, para el miércoles 2), la carne picada de las albóndigas y la mitad de las lentejas. Lo nuevo está en la lista: ternera para guisar, judías verdes, arroz basmati, miel, jengibre, copos de maíz y yogures +Proteínas. El pulpo cocido, compradlo ya (es para el martes 24: mirad la fecha). El rodaballo (1 de 1–1,2 kg), mejor fresco: el viernes 27 o el mismo sábado 28.",
 8: "Las 2 doradas de la comida del sábado 5 se hacen a la sal: enteras y sin escamar. Mejor frescas, compradas el viernes 4 o el mismo sábado; si no, congeladas enteras, y a la nevera la noche antes.",
}
for _s in SEMANAS:
    if "ciclo" in _s:
        NOTA_COMPRA[_s["num"]] = " ".join(x for x in (NOTA_FESTIVOS.get(_s["num"]), (NOTA_CICLO_ANTES if _s["num"] in CICLO_ANTES else {}).get(_s["ciclo"], NOTA_CICLO[_s["ciclo"]]), NOTA_AVENA.get(_s["ciclo"]) if _s["num"] >= AVENA_SEMANA and _s["num"] not in PARTIDAS else None) if x)
PREP = {n: b['recordatorios'] for n, b in BATCH.items()}
if __name__ == "__main__":
    for s in SEMANAS: print(f"Semana {s['num']}: {', '.join(sorted(pescados_semana(s))) or '—'}")
    for e in comprobar_todo(): print("  NORMA:", e)
    for s in SEMANAS:
        print(f"\nSemana {s['num']} ({s['titulo']})")
        for i, fila in enumerate(s["filas"]):
            k, p = total_dia(fila)
            obj = 1950 if TIPO[i] == "E" else 1600
            nota = "  + cena fuera" if fila[3] == FUERA else ("  + comida y cena libres" if fila[1] == LIBRE else "  + cena libre") if fila[3] == LIBRE else f"  ({k-obj:+.0f} vs {obj})"
            print(f"  {DIAS[i]:10s} {TIPO[i]}  {k:5.0f} kcal  {p:5.0f} g prot  {' / '.join(fila)}{nota}")
