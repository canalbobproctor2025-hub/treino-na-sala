"""Lê a narração (.srt por frase) e grava no JSON do roteiro: audio, inicio de cada cena e tempo de cada palavra (em frames).
Uso: python scripts/sincronizar.py roteiros/<nome>.json   (não gasta cota)"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FPS, ANTECIPA, FIM = 30, 0.15, 1.6
arq = Path(sys.argv[1])
r = json.loads(arq.read_text(encoding="utf-8"))
srt = (RAIZ / "public/audio" / f"{r['nome']}.srt").read_text(encoding="utf-8-sig")
seg = lambda t: sum(float(x) * m for x, m in zip(t.replace(",", ".").split(":"), (3600, 60, 1)))
palavras = []
for b in re.split(r"\n\s*\n", srt.strip()):
    l = b.splitlines()
    a, z = [seg(x.strip()) for x in l[1].split("-->")]
    ps = " ".join(l[2:]).split()
    tot = sum(len(p) + 1.5 for p in ps)
    for p in ps:
        d = (z - a) * (len(p) + 1.5) / tot
        ini = palavras[-1][2] if palavras and palavras[-1][3] is b else a
        palavras.append([p, ini, ini + d, b])
roteiro = " ".join(r["narracao"]).split()
if [p[0] for p in palavras] != roteiro:
    dif = next((i for i, (x, y) in enumerate(zip([p[0] for p in palavras], roteiro)) if x != y), "fim")
    sys.exit(f"Narração e roteiro não batem na palavra {dif}.")
inicios, i = [], 0
for k, frase in enumerate(r["narracao"]):
    inicios.append(0 if k == 0 else round((palavras[i][1] - ANTECIPA) * FPS))
    i += len(frase.split())
r.update(audio=f"audio/{r['nome']}.mp3", inicios=inicios, total=round((palavras[-1][2] + FIM) * FPS),
         palavras=[[p, round(a * FPS), round(z * FPS)] for p, a, z, _ in palavras])
arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
print("inicios (s):", [round(x / FPS, 1) for x in inicios], "| total", r["total"] / FPS, "s |", len(palavras), "palavras")
