"""Tabla de Génova de 1577 (Cp.30), la parte que usa esta carta. NO ES NUESTRA.
Fuentes: Cyphersolver, targets/genova1580/idiaquez1577 y sus carpetas doria1577 y doria1581 (Brice Dudout), targets/genova1580/key.tsv y mendoza1581 (Andrew Aymeloglu),
S. Tomokiyo y J. P. Devos (Cp.30), con valores de WAINUT y de coforfe (avisos 5492 y 5632).
NUEVO en esta carta, sacado de ella misma y por eso no probado aparte: 41x qual, xul hombre, 51 año (ver resultados/valores_nuevos.md)."""
import re
BASE = {"5": "d", "6": "d", "7": "c", ".7": "ch", "8": "b", "0": "b", "11": "g", "12": "h", "13": "j", "14": "j", "15": "l", "16": "m", "17": "n", "20": "p", "21": "qu", "22": "r", "23": "s", "24": "t",
        "25": "v", "27": "x", "28": "y", "29": "z", "2": "f", "30": "br", "31": "cr", "32": "dr", "33": "fr", "34": "gr", "35": "pr", "36": "tr", "37": "vr", **{c: c for c in "bcdfghlmnprstuvxyz"}, "q": "qu"}
VOCAL = {"10": "a", "9": "a", "4": "e", "3": "e", "18": "o", "19": "o", "a": "a", "e": "e", "o": "o"}
MARCA = {"+": "a", ".": "e", "i": "i", "o": "o", "u": "u"}
SOBRE = {"^": "n", "_": "s", "v": "r", "'": "l", "`": "m", "v_": "rs"}
NUEVAS = {"41x": "qual", "xul": "hombre", "xul_": "hombres", "51_": "años"}
PALABRA = {"Zom": "para", "Lo": "cosa", "6x": "pero", "21x": "porque", "46": "alli", "62": "assi", "65+": "auisa", "67": "aunque", "79+": "buena", "87x": "señor", "89x": "seruicio",
           "92x": "siempre", "113x": "tambien", "145x": "V.Magestad", "qua": "dicho", "qua_": "dichos", "fum": "lugar", "pam_": "muchos", "pel": "Francia", "quol_": "galeras",
           "til": "guerra", "yum_": "otros", **NUEVAS}
NULO = "²³⁴"

def lee(g):
    """Valor de un signo; «» si está anulado; un número con lazo (~) es ese número."""
    if any(c in g for c in NULO): return ""
    if g.endswith("~"): return g[:-1]
    if g in PALABRA: return PALABRA[g]
    m = re.fullmatch(r"(\.?\d+|[A-Za-z])(:?)([+.iou]?)(=?)(v_|[\^_v'`]?)", g)
    if not m: raise ValueError(g)
    b, dos, mar, raya, sob = m.groups()
    cola = SOBRE.get(sob, "")
    if b in VOCAL and not mar: return VOCAL[b] + cola
    c = BASE[b]
    if raya: c = c.replace("r", "l")
    if dos: c = "ñ" if b in ("17", "n") else c[0] + c
    v = MARCA.get(mar, "")
    if b in ("13", "14") and not v: c = "i"  # i larga sin vocal detrás: «Idiaquez», «séquito», «Guiena»
    return c + v + cola
