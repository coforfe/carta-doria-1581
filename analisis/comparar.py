"""Compara la lectura de la cifra con la descifrada de la época, palabra por palabra. Uso: python3 -I analisis/comparar.py .
Se igualan solo las grafías: u/v, i/j/y, ç/z/c, x/j no; letras dobles; h muda; «sc» ante e, i; números en cifra o en letra; palabras juntas o separadas."""
import difflib, json, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]).resolve()
NUM = {"2": "dos", "3": "tres", "4": "quatro", "6": "seys", "8": "ocho"}
def norm(w):
    w = NUM.get(w, w).lower().replace("ñ", "\x00").replace("ch", "\x01"); w = "".join(unicodedata.normalize("NFD", c)[0] for c in w).replace(".", "")
    w = re.sub("sc(?=[ei])", "c", w).replace("v", "u").replace("j", "i").replace("y", "i").replace("z", "c").replace("h", "")
    return re.sub(r"(.)\1", r"\1", w).replace("\x00", "ñ").replace("\x01", "ch")
lec = re.sub(r"\[[^\]]*\]|\(anulado[^)]*\)", "", "\n".join(l.split(" ", 1)[1] for l in (R / "resultados/renglones.txt").read_text(encoding="utf8").splitlines())); lec = re.sub(r"-\s*\n", "", lec).split()
des = " ".join(l for l in (R / "transcripcion/descifrada_1415_75.txt").read_text(encoding="utf8").splitlines() if l and l[0] != "#").split()
a, b = [norm(w) for w in lec], [norm(w) for w in des]; dif, ig = [], 0
for t, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if t == "equal" or "".join(a[i:j]) == "".join(b[k:l]): ig += j - i; continue
    dif.append([" ".join(lec[i:j]), " ".join(des[k:l])])
A, B = "".join(a), "".join(b); m = difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks()
r = dict(palabras_lectura=len(a), palabras_descifrada=len(b), palabras_iguales=ig, porcentaje=round(100 * ig / len(a), 1), parecido_letras=round(2 * sum(x.size for x in m) / (len(A) + len(B)), 4), diferencias=dif)
(R / "resultados/comparacion.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); print(json.dumps({k: v for k, v in r.items() if k != "diferencias"})); print("\n".join(" | ".join(d) for d in dif))
