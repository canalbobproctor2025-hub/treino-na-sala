"""Folha de conferência: 1 quadro no fim de cada cena + capa. Uso: python scripts/folha.py saida.jpg receita.json video.mp4 capa.png [...]"""
import json, subprocess, sys, io
from PIL import Image
L, A = 216, 384
linhas = []
a = sys.argv[2:]
for rec, vid, capa in zip(a[::3], a[1::3], a[2::3]):
    r = json.load(open(rec, encoding="utf-8"))
    fr = [Image.open(capa).convert("RGB").resize((L, A))]
    for i, z in zip(r["inicios"], r["inicios"][1:] + [r["total"]]):
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str((i + (z - i) * .8) / 30), "-i", vid, "-frames:v", "1", "-vf", f"scale={L}:{A}", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
        fr.append(Image.open(io.BytesIO(b)).convert("RGB"))
    linhas.append(fr)
F = Image.new("RGB", (L * max(map(len, linhas)), A * len(linhas)), "white")
for y, l in enumerate(linhas):
    for x, im in enumerate(l): F.paste(im, (x * L, y * A))
F.save(sys.argv[1], quality=88)
