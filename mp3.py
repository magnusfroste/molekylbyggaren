#!/usr/bin/env python3
"""mp3.py – röstfiler till Molekylbyggaren. Röst: omni (Shipholm).

Spelar in de repliker som saknar fil och lägger till dem i public/ljud/lines.js;
rader som redan har en fil lämnas orörda. Filnamn: sha1("omni|" + text)[:10].
Formler läses bokstav för bokstav ("H₂O" -> "H två O"); texten på skärmen och
nyckeln i lines.js är oförändrade.

Kör: python3 mp3.py   (omni.py med speak(text, path) ska finnas på PYTHONPATH)
"""
import hashlib, json, os, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from omni import speak

HERE = os.path.dirname(os.path.abspath(__file__))
LJUD = os.path.join(HERE, "public", "ljud")
LINES = os.path.join(LJUD, "lines.js")

MOL = json.loads(subprocess.check_output(["node", "-e", r"""
const s = require('fs').readFileSync('public/app.js', 'utf8');
const a = s.indexOf('var MOLEKYLER = ['), b = s.indexOf('\n  ];', a);
process.stdout.write(JSON.stringify(eval(s.slice(a + 'var MOLEKYLER = '.length, b + 4))));
"""], cwd=HERE).decode())

SIFFROR = "₀₁₂₃₄₅₆₇₈₉"
ORD = ["noll", "ett", "två", "tre", "fyra", "fem", "sex", "sju", "åtta", "nio"]


def formel_text(f):  # som formelText() i app.js
    return re.sub(r"([A-Z][a-z]?)(\d*)", lambda m: m[1] + (SIFFROR[int(m[2])] if m[2] else ""), f)


def formel_tal(f):  # så som rösten ska läsa den
    delar = []
    for el, d in re.findall(r"([A-Z][a-z]?)(\d*)", f):
        delar.append(" ".join(el.upper()))
        if d:
            delar.append(ORD[int(d)])
    return " ".join(delar)


# text på skärmen -> text som läses (samma om inget annat sägs)
rader = {"Klart!": "Klart!"}
for m in MOL:
    rader["Läs formeln: " + formel_text(m["formel"]) + ". Tryck på rätt grundämne i lådan."] = \
        "Läs formeln: " + formel_tal(m["formel"]) + ". Tryck på rätt grundämne i lådan."

src = open(LINES, encoding="utf-8").read()
huvud = src[:src.index("window.__ROST")]
mapp = json.loads(src[src.index("{"):src.rindex("}") + 1])


def synth(par):
    text, tal = par
    fid = hashlib.sha1(("omni|" + text).encode("utf-8")).hexdigest()[:10]
    path = os.path.join(LJUD, fid + ".mp3")
    if os.path.exists(path) and os.path.getsize(path) > 400:
        return text, fid
    return (text, fid) if speak(tal, path) else (text, None)


nya = [(t, s) for t, s in rader.items() if t not in mapp]
with ThreadPoolExecutor(max_workers=4) as ex:
    res = list(ex.map(synth, nya))
for t, f in res:
    if f:
        mapp[t] = f
open(LINES, "w", encoding="utf-8").write(
    huvud + "window.__ROST = " + json.dumps(mapp, ensure_ascii=False, indent=1) + ";\n")
saknas = [t for t, f in res if not f]
print(f"{len(res) - len(saknas)} nya repliker med mp3, {len(saknas)} saknas, {len(mapp)} i lines.js")
for t in saknas:
    print("  SAKNAS:", t)
