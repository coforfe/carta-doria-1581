"""Aplica la tabla a la copia, renglón por renglón, y cuenta palabras. Uso: python3 -I analisis/leer_carta.py ."""
import collections, json, sys; sys.dont_write_bytecode = True
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); from tabla_genova_1577 import lee, PALABRA, NUEVAS, NULO
# Palabras que no se cuentan como seguras: (renglón, palabra copiada) -> motivo
HUECO = {("2.15", "20o_·23+^·6o"): "escribe «possando»; el sentido pide «passando», como en 1.07",
         ("2.17", "28"): "escribe «y mismo»; el sentido pide «yo mismo»",
         ("3.08", "33+=^·6."): "escribe «Flande»; falta la s",
         ("3.09", "23_³·23·36+·8u·22·g"): "escribe «Straburg»; falta una s, y delante hay un signo anulado",
         ("3.21", "15o'"): "escribe «lol»; el sentido pide «los»",
         ("3.16", "6x"): "escribe «pero»; el sentido pide «persona»",
         ("2.20", "8+·u·6i·13.·r"): "nombre propio sin identificar; el segundo signo podría ser «bu»",
         ("3.16", "7+·15i·n+·16"): "nombre propio sin identificar («Calinam»)"}
fila, palabras, signos, anul, abierta, usados = [], [], [], [], None, set()
for l in (R / "transcripcion/carta_v1.txt").read_text(encoding="utf8").splitlines():
    if not l or l[0] == "#": continue
    n, t = l.split(" ", 1); sal = []
    while "{" in t:
        a, r = t.split("{", 1); c, z = r.split("}", 1); t = a + "\x00" + c.replace(" ", "\x01") + z
    for w in t.split():
        if w[0] == "\x00": sal.append("[" + w[1:].replace("\x01", " ") + "]"); continue
        sigue = w.endswith("·"); gs = [g for g in w.split("·") if g]; signos += gs
        anul += [g for g in gs if any(c in g for c in NULO)]
        s = "".join(lee(g) for g in gs)
        if not s: sal.append("(anulado: " + " ".join(gs) + ")"); continue
        sal.append(s + ("-" if sigue else ""))
        d = HUECO.get((n, w)) if (n, w) not in usados else None
        if d: usados.add((n, w))
        if abierta: palabras[-1]["texto"] += s; palabras[-1]["hueco"] = palabras[-1]["hueco"] or d
        else: palabras.append(dict(renglon=n, texto=s, hueco=d))
        abierta = sigue
    fila.append(n + " " + " ".join(sal))
assert set(HUECO) == usados, set(HUECO) - usados
(R / "resultados/renglones.txt").write_text("\n".join(fila) + "\n", encoding="utf8")
h = [p for p in palabras if p["hueco"]]
r = dict(renglones_de_cifra=70, signos=len(signos), signos_distintos=len(set(signos)), signos_anulados=anul, palabras_en_cifra=len(palabras), seguras=len(palabras) - len(h),
         porcentaje=round(100 * (len(palabras) - len(h)) / len(palabras), 1), no_seguras=h, palabras_en_codigo=dict(collections.Counter(g for g in signos if g in PALABRA)),
         valores_nuevos={g: signos.count(g) for g in NUEVAS}, numeros_con_lazo=[g for g in signos if g.endswith("~")])
(R / "resultados/recuento.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
print("\n".join(fila)); print(json.dumps(r, ensure_ascii=False))
