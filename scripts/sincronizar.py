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


def ajustar_pelo_som():
    """O .srt só dá o tempo por frase; aqui o Whisper (local, grátis) ouve o mp3 e acerta o início de cada palavra."""
    import difflib
    import subprocess
    import numpy as np
    from faster_whisper import WhisperModel
    mp3 = RAIZ / "public/audio" / f"{r['nome']}.mp3"
    cru = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(np.frombuffer(cru, dtype=np.float32), language="pt", word_timestamps=True)
    ouvidas = [w for s in segs for w in s.words]
    n = lambda t: re.sub(r"\W", "", t.lower())
    blocos = difflib.SequenceMatcher(None, [n(p[0]) for p in palavras], [n(w.word) for w in ouvidas], autojunk=False).get_matching_blocks()
    certo = {}
    for b in blocos:
        for k in range(b.size):
            w = ouvidas[b.b + k]
            if abs(w.start - palavras[b.a + k][1]) < 0.9:
                certo[b.a + k] = (float(w.start), float(w.end))
    for k, (x, y) in certo.items():
        palavras[k][1:3] = [x, y]
    k = 0
    while k < len(palavras):  # palavras que o Whisper escreveu diferente: reparte o espaço entre as vizinhas certas
        if k in certo:
            k += 1
            continue
        z = k
        while z < len(palavras) and z not in certo:
            z += 1
        ini = palavras[k - 1][2] if k else palavras[0][1]
        fim = palavras[z][1] if z < len(palavras) else palavras[-1][2]
        ini = max(ini, palavras[k][1] - 0.3) if palavras[k][1] - 0.3 < fim else ini
        for j in range(k, z):
            palavras[j][1:3] = [ini + (fim - ini) * (j - k) / (z - k), ini + (fim - ini) * (j - k + 1) / (z - k)]
        k = z
    print(f"som: {len(certo)} de {len(palavras)} palavras acertadas")
    if any(palavras[j][1] < palavras[j - 1][1] for j in range(1, len(palavras))):
        sys.exit("Tempos fora de ordem.")


ajustar_pelo_som()
inicios, i = [], 0
for k, frase in enumerate(r["narracao"]):
    inicios.append(0 if k == 0 else round((palavras[i][1] - ANTECIPA) * FPS))
    i += len(frase.split())
r.update(audio=f"audio/{r['nome']}.mp3", inicios=inicios, total=round((palavras[-1][2] + FIM) * FPS),
         palavras=[[p, round(a * FPS), round(z * FPS)] for p, a, z, _ in palavras])
arq.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
print("inicios (s):", [round(x / FPS, 1) for x in inicios], "| total", r["total"] / FPS, "s |", len(palavras), "palavras")
