"""¿Podría salir castellano por azar? Nota de la lectura (secuencias de cuatro letras del Quijote) con la tabla y con 1.000 tablas de valores barajados.
Se barajan entre sí las consonantes, las vocales, las marcas de detrás y los rasgos de encima. Medida hecha después de leer la carta.
Uso: python3 -I analisis/control_barajado.py . RUTA_QUIJOTE.txt"""
import collections, json, math, random, re, sys, unicodedata; sys.dont_write_bytecode = True
from pathlib import Path
SEED = 20280102; R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); import tabla_genova_1577 as T
norm = lambda s: re.sub("[^a-zñ]", "", "".join(c if c == "ñ" else unicodedata.normalize("NFD", c)[0] for c in s.lower()).replace("v", "u").replace("j", "i").replace("y", "i"))
q = norm(Path(sys.argv[2]).read_text(encoding="utf8")); C4 = collections.Counter(q[i:i+4] for i in range(len(q) - 3)); C3 = collections.Counter(q[i:i+3] for i in range(len(q) - 2))
sg = []
for l in (R / "transcripcion/carta_v1.txt").read_text(encoding="utf8").splitlines():
    if l and l[0] != "#": sg += [g for w in re.sub(r"\{.*?\}", "", l).split()[1:] for g in w.split("·") if g and g != "/" and not any(c in g for c in T.NULO) and g[-1] != "~" and g[-1] != "?" and g not in T.PALABRA]
def nota():
    x = norm("".join(T.lee(g) for g in sg)); return sum(math.log((C4[x[i:i+4]] + .1) / (C3[x[i:i+3]] + 2.7)) for i in range(len(x) - 3)) / (len(x) - 3)
real = nota(); rnd = random.Random(SEED); az = []; orig = {k: dict(getattr(T, k)) for k in ("BASE", "VOCAL", "MARCA", "SOBRE")}
for _ in range(1000):
    for k, d in orig.items():
        v = list(d.values()); rnd.shuffle(v); getattr(T, k).update(zip(d, v))
    az.append(nota())
r = dict(semilla=SEED, signos=len(sg), nota_tabla=round(real, 3), nota_barajadas_media=round(sum(az) / 1000, 3), nota_barajadas_mejor=round(max(az), 3), barajadas_iguales_o_mejores=sum(a >= real for a in az))
(R / "resultados/control_barajado.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); print(json.dumps(r, ensure_ascii=False))
