"""Exporta los datos del plan a JSON y genera la página del mes."""
import json, re
from pathlib import Path
from plan import R, SEMANAS, DIAS, TIPO, FUERA, LIBRE, NO_PLATO, CAMBIOS, PREP, BATCH, NORMAS, NOTA_COMPRA, total_dia, con_yogur
from shop import lista, opcional_bigmac
from lib import macros_receta
from yo import dia_yo, plan_yo, miles, reglas, BATIDO, PREPADEL, YOGUR
from rutina import rutina
from consejos import PLATOS, salud, comprobar as comprobar_salud
from plan import pescados_semana, UMBRAL_PROTEINA

MESES = {"01": "ene", "02": "feb", "03": "mar", "04": "abr", "05": "may", "06": "jun", "07": "jul", "08": "ago", "09": "sep", "10": "oct", "11": "nov", "12": "dic"}
MES_LARGO = {"01": "enero", "02": "febrero", "03": "marzo", "04": "abril", "05": "mayo", "06": "junio", "07": "julio", "08": "agosto", "09": "septiembre", "10": "octubre", "11": "noviembre", "12": "diciembre"}
# La página lleva la semana en curso y la primera vuelta del ciclo de 5 semanas: así el enlace de Indi sirve siempre (se publica en la misma URL).
PAGINA = [12, 13, 14, 15, 16]
SEMANAS = [s for s in SEMANAS if s["num"] in PAGINA]
usadas = set()
for s in SEMANAS:
    for fila in s["filas"]: usadas |= {c for c in fila if c not in NO_PLATO}
usadas.add("FF2")
recetas = {}
if comprobar_salud(usadas): raise SystemExit("\n".join(comprobar_salud(usadas)))
MENORES = {"aove", "caldo_pollo", "caldo_carne", "caldo_verd", "caldo_pesc", "balsamico", "soja", "mostaza", "miel", "bbq0", "guindilla"}
def corto(t):
    """Versión corta de un ingrediente para la línea de cantidades del menú: sin paréntesis (salvo «en seco» o «en crudo»),
       hasta la primera coma y sin «por persona»."""
    t = re.sub(r"\s*\((?![^)]*(?:seco|crudo))[^)]*\)", "", t)
    return t.split(", ")[0].replace(" por persona", "").strip()
for k in sorted(usadas):
    r = R[k]; kc, p, g, h = macros_receta(r)
    recetas[k] = dict(nombre=r["nombre"], tipo=r["tipo"], fuente=r.get("fuente"), url=r.get("url"), url2=r.get("url2"), robot=r.get("robot"), libro=r.get("libro"),
                      kcal=round(kc), prot=round(p), hc=round(h), grasa=round(g), tupper=r.get("tupper"), batch=r.get("batch"), nota=r.get("nota"),
                      corto=[corto(t) for _gh, ings in r["grupos"] for c, _q, t in ings if c and not c.startswith("x:") and c not in MENORES],
                      salud=PLATOS[k] if isinstance(PLATOS[k], list) else [PLATOS[k]],
                      cambios=CAMBIOS.get(k), grupos=[[gh, [t for _c, _q, t in ings]] for gh, ings in r["grupos"]], pasos=r["pasos"])
semanas = []
for s in SEMANAS:
    nums = [int(f.split("-")[2]) for f in s["fechas"]]
    prep_dia = {i: [] for i in range(7)}; antes = []
    for etiqueta, txt in PREP[s["num"]]:
        n = int(re.search(r"\d+", etiqueta).group())
        momento = "Por la noche: " if "noche" in etiqueta else "Por la mañana: " if "mañana" in etiqueta else ""
        if n in nums: prep_dia[nums.index(n)].append(momento + (txt[0].lower() + txt[1:] if momento else txt))
        else: antes.append(f"{etiqueta}: {txt}")
    dias = []
    for i, fila in enumerate(s["filas"]):
        kc, p = total_dia(fila); _, m, d = s["fechas"][i].split("-")
        yogur = con_yogur(s, i)      # la avena de los días de gimnasio, con su yogur para cada uno
        if yogur: kc += YOGUR[0]; p += YOGUR[1]
        yo = None
        if not (fila[1] in NO_PLATO and fila[3] in NO_PLATO):
            y = dia_yo(fila, con_yogur(s, i))
            yo = {k: y[k] for k in ("base", "base_p", "des", "des_p", "indi", "indi_p", "wm")}
        dias.append(dict(nombre=DIAS[i], fecha=s["fechas"][i], n=int(d), mes=MESES[m], tipo=TIPO[i], kcal=round(kc), prot=round(p),
                         fuera=fila[3] == FUERA, libre=("comida y cena libres" if fila[1] == LIBRE else "cena libre") if fila[3] == LIBRE else "", yogur=yogur, comidas=[["Desayuno", fila[0]], ["Comida", fila[1]], ["Merienda", fila[2]], ["Cena", fila[3]]],
                         prep=prep_dia[i], yo=yo))
    compra = [dict(h=sec, items=items) for sec, items in lista(s).items()]
    bigmac = not any("FF2" in fila for fila in s["filas"])      # si la Big Mac ya está en el menú de la semana, no se ofrece el sábado
    semanas.append(dict(num=s["num"], ciclo=s.get("ciclo"), bigmac=bigmac, titulo=s["titulo"], corto=f"{dias[0]['n']} {dias[0]['mes']}", inicio=s["fechas"][0], fin=s["fechas"][-1],
                        antes=antes, dias=dias, compra=compra, salmon="salmón" in pescados_semana(s), opcional=opcional_bigmac(), batch=BATCH[s["num"]], nota_compra=NOTA_COMPRA.get(s["num"])))
yo_plan = plan_yo([s for s in SEMANAS if s["num"] >= 8]); yo_plan.update(batido=list(BATIDO), pre=list(PREPADEL), yogur=list(YOGUR), umbral=UMBRAL_PROTEINA)
data = dict(recetas=recetas, semanas=semanas, normas=NORMAS, yo=yo_plan, reglas=reglas(), rutina=rutina(), salud=salud())
AQUI = Path(__file__).resolve().parent
plantilla = (AQUI / "plantilla.html").read_text()
def largo(f): _, m, d = f.split("-"); return f"{int(d)} de {MES_LARGO[m]}"
ini, fin = SEMANAS[0]["fechas"][0], SEMANAS[-1]["fechas"][-1]
html = (plantilla.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False))
        .replace("__EYEBROW__", "Ciclo de 5 semanas, que se repite · Objetivo: 14 % de grasa en marzo")
        .replace("__TITULO__", f"Del {largo(ini)} al {largo(fin)}")
        .replace("__INICIO__", str(int(ini.split("-")[2]))))
SALIDA = AQUI / "salida"; SALIDA.mkdir(exist_ok=True)
(SALIDA / "menu_mes.html").write_text(html)
print("OK", len(recetas), "recetas,", sum(len(s["dias"]) for s in semanas), "días,", len(html.encode()) // 1024, "KB")
