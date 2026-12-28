"""Produz um lote de Reels com 1 único áudio do Dark Planner. Roteiros em roteiros/<LOTE>a.py, <LOTE>b.py... (ver dsl.py)

  python scripts/lote.py roteiros LOTE      # confere tudo e grava roteiros/LOTE/NN-nome.json
  python scripts/lote.py narrar LOTE        # 1 áudio com todos (gasta 1 da cota; não repete se já existir)
  python scripts/lote.py cortar LOTE        # 1 mp3 por reel + início de cada cena (pelas pausas)
  python scripts/lote.py ouvir LOTE         # Whisper local: tempo de cada palavra e conferência da fala
  python scripts/lote.py capas LOTE         # só as capas (opcional; o render também faz as que faltam)
  python scripts/lote.py render LOTE [NN,NN] # (com números, refaz esses) vídeo + capa + legenda em postagem/fila/LOTE (retomável)
"""
import json
import re
import subprocess
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DARKPLANNER = "C:/Users/Wallison/.claude/darkplanner/darkplanner.py"
VOZ = "430558c8-10b3-46d9-804f-e0c14afdd431"  # Roberta
FPS, ANTECIPA, FIM = 30, 0.15, 1.5
ANTES, DEPOIS, VAO = 0.08, 0.15, 0.22
PAUSA_CENA, PAUSA_VIDEO = ' <break time="1.2s"/> ', ' <break time="3s"/> '
NPX = "npx.cmd" if sys.platform == "win32" else "npx"
CTAS = ["💾 Salva pra treinar depois e manda pra quem precisa ver isto.", "📲 Manda pra alguém que vive no sofá e salva pra não perder.", "💚 Segue a @treinonasala_ pra treinar em casa todo dia."]

# Regra do usuário (26/12/2026): do lote03 em diante, todo reel cita o ebook na fala, na tela e na legenda
EBOOK = ["📗 O plano completo está no ebook 30 Dias Contra o Sofá. Clique no link da bio!", "📗 Quer um treino pronto para cada dia? Ebook 30 Dias Contra o Sofá: clique no link da bio!",
         "📗 Comece hoje com o ebook 30 Dias Contra o Sofá: clique no link da bio!", "📗 Uns 15 minutos por dia, sem aparelho: ebook 30 Dias Contra o Sofá. Clique no link da bio!"]

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def ler(a): return json.loads(a.read_text(encoding="utf-8"))
def gravar(a, r): a.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
def receitas(lote): return sorted((RAIZ / "roteiros" / lote).glob("*.json"))
def normal(t): return re.sub(r"\W", "", t.lower())
def liso(t): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", t.lower()))


def roteiros(lote):
    sys.path.insert(0, str(RAIZ / "roteiros"))
    import dsl
    for a in sorted((RAIZ / "roteiros").glob(f"{lote}?.py")):
        __import__(a.stem)
    bib = (RAIZ / "src/biblioteca.ts").read_text(encoding="utf-8")
    exs = set(re.findall(r"^\s{2}(\w+): \{", bib, re.M)) or set(re.findall(r"(\w+): \{ nome", bib))
    partes = {"joelho", "coracao", "musculo", "gluteo", "coluna", "cerebro", "barriga", "panturrilha", "osso", "ombro", "pulmao"}
    humores = {"feliz", "triste", "bravo", "dor", "sono"}
    erros = []
    pasta = RAIZ / "roteiros" / lote
    pasta.mkdir(exist_ok=True)
    tam = []
    for n, r in enumerate(dsl.REELS, 1):
        for k, c in enumerate(r["cenas"]):
            onde = f"{n:02d}-{r['nome']} cena {k + 1}"
            ps = [liso(p) for p in c["n"].split()]
            for chave in ["em", "bem", "em2"]:
                if c.get(chave) and not any(p.startswith(liso(c[chave])) for p in ps):
                    erros.append(f"{onde}: {chave}={c[chave]!r} não está na fala")
            for e in c.get("ems", []):
                if not any(p.startswith(liso(e)) for p in ps):
                    erros.append(f"{onde}: ems={e!r} não está na fala")
            if c.get("ems") and len(c["ems"]) != len(c["itens"]):
                erros.append(f"{onde}: {len(c['ems'])} palavras para {len(c['itens'])} itens")
            for e in [c.get("ex"), c.get("ex2"), (c.get("a") or [0])[0], (c.get("b") or [0])[0]]:
                if e and e not in exs:
                    erros.append(f"{onde}: exercício {e}")
            if c.get("parte") and (c["parte"] not in partes or c.get("humor", "feliz") not in humores or c.get("humor2", "feliz") not in humores):
                erros.append(f"{onde}: parte/humor")
            if c["t"] in ("ex", "nina", "parte") and not (c.get("top") or c.get("semana")):
                erros.append(f"{onde}: sem título na tela")
            if re.search(r"\d", c["n"]):
                erros.append(f"{onde}: número em algarismo na fala")
            if c.get("balao") and not c.get("bem"):
                erros.append(f"{onde}: balão sem hora")
            if len(c["n"]) > 135:
                erros.append(f"{onde}: fala longa ({len(c['n'])})")
        if r["cenas"][-1]["t"] != "fim":
            erros.append(f"{r['nome']}: sem cena final")
        if lote >= "lote03":
            f = r["cenas"][-1]
            for trecho in ("ebook", "Trinta Dias Contra o Sofá", "link", "bio"):
                if trecho not in f["n"]:
                    erros.append(f"{r['nome']}: cena final sem {trecho!r}")
            if not f.get("ebook"):
                erros.append(f"{r['nome']}: cena final sem o ebook na tela")
            tudo = " ".join(c["n"] for c in r["cenas"]) + r["legenda"]
            if re.search(r"R\$|preço|desconto|emagre[cç]|perder peso|perca|quilos a menos|garanti", tudo, re.I):
                erros.append(f"{r['nome']}: preço ou promessa proibida")
        cp = dict(r["capa"])
        cp["fundo"] = "azul" if cp["fundo"] == "violeta" else cp["fundo"]  # regra: capa nunca violeta
        if cp.get("ex") and cp["ex"] not in exs:
            erros.append(f"{r['nome']}: capa {cp['ex']}")
        arq = pasta / f"{n:02d}-{r['nome']}.json"
        novo = {**r, "capa": cp, "tema": (n - 1) % 5, "musica": f"musica/trilha-0{(n - 1) % 4 + 1}.mp3",
                "legenda": f"{r['legenda']}\n\n{CTAS[n % 3]}\n\n" + (EBOOK[n % 4] + "\n\n" if lote >= "lote03" else "") + r["tags"]}
        if arq.exists():  # não perde os tempos se a fala não mudou
            v = ler(arq)
            if [c["n"] for c in v["cenas"]] == [c["n"] for c in novo["cenas"]]:
                novo.update({k: v[k] for k in ("audio", "falas", "inicios", "total", "palavras") if k in v})
        gravar(arq, novo)
        tam.append((sum(len(c["n"]) for c in r["cenas"]), r["nome"], len(r["cenas"])))
    print(len(tam), "roteiros |", sum(t[0] for t in tam), "letras | menor", min(tam), "| maior", max(tam))
    nomes = [t[1] for t in tam]
    if len(set(nomes)) != len(nomes):
        erros.append("nome repetido")
    print("\n".join(erros) or "Nenhum erro.")


def narrar(lote):
    mp3 = RAIZ / "public/audio" / f"{lote}.mp3"
    if mp3.exists():
        return print("Áudio já existe:", mp3)
    texto = PAUSA_VIDEO.join(PAUSA_CENA.join(c["n"] for c in ler(a)["cenas"]) for a in receitas(lote))
    txt = mp3.with_suffix(".txt")
    txt.write_text(texto, encoding="utf-8")
    print(len(texto), "caracteres")
    subprocess.run([sys.executable, DARKPLANNER, "gerar", str(txt), str(mp3), VOZ, "--srt"], check=True)


def seg(t): return sum(float(x) * m for x, m in zip(t.strip().replace(",", ".").split(":"), (3600, 60, 1)))


def cortar(lote):
    mp3 = RAIZ / "public/audio" / f"{lote}.mp3"
    arqs = receitas(lote)
    dados = [ler(a) for a in arqs]
    letras, tempos = [], []
    for b in re.split(r"\n\s*\n", mp3.with_suffix(".srt").read_text(encoding="utf-8-sig").strip()):
        l = b.splitlines()
        a, z = map(seg, l[1].split("-->"))
        t = normal(re.sub(r"<[^>]*>", "", " ".join(l[2:])))
        letras.append(t)
        tempos += [a + (z - a) * i / max(1, len(t)) for i in range(len(t))]
    srt = "".join(letras)
    r = subprocess.run(["ffmpeg", "-i", str(mp3), "-af", "silencedetect=n=-35dB:d=0.2", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    sil = list(zip([float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r.stderr)], [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]))
    total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)], capture_output=True, text=True, check=True).stdout)
    pos, marcos = 0, []
    for v, d in enumerate(dados):
        for c, cena in enumerate(d["cenas"]):
            alvo = normal(cena["n"])
            achou = srt.find(alvo[:12], max(0, pos - 30), pos + 250)
            if achou < 0:
                sys.exit(f"não achei no SRT: {arqs[v].stem} cena {c + 1}: {cena['n']}")
            pos = achou + len(alvo)
            if not marcos:
                marcos.append((0.0, sil[0][1] if sil and sil[0][0] < 0.05 else 0.0))
                continue
            t, minimo = tempos[achou], 2.0 if c == 0 else 0.7
            cand = [s for s in sil if s[1] - s[0] >= minimo and abs(s[1] - t) < 2.5 and s[1] > marcos[-1][1]]
            if not cand:
                sys.exit(f"sem pausa perto de {t:.1f}s: {arqs[v].stem} cena {c + 1}; por perto: {[s for s in sil if abs(s[1] - t) < 4]}")
            marcos.append(min(cand, key=lambda s: abs(s[1] - t)))
    saida = RAIZ / "public/audio" / lote
    saida.mkdir(exist_ok=True)
    k, rel = 0, []
    for arq, d in zip(arqs, dados):
        n = len(d["cenas"])
        ini = max(0.0, marcos[k][1] - ANTES)
        fim = marcos[k + n][0] + 0.25 if k + n < len(marcos) else total
        # cola as cenas com ~0,45 s entre elas: a pausa de 1,2 s só serve para cortar e deixaria o reel lento
        brutas = [(marcos[k + i][1], marcos[k + i + 1][0] if k + i + 1 < len(marcos) else total) for i in range(n)]
        falas, t, filtro = [], 0.0, ""
        for i, (a, z) in enumerate(brutas):
            a0, z0 = max(0.0, a - ANTES), min(total, z + DEPOIS)
            falas.append([t + a - a0, t + z - a0])
            filtro += f"[0:a]atrim={a0 - ini:.3f}:{z0 - ini:.3f},asetpts=PTS-STARTPTS,apad=pad_dur={VAO}[s{i}];"
            t += z0 - a0 + VAO
        filtro += "".join(f"[s{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[o]"
        for (a, z), c in zip(falas, d["cenas"]):
            rel.append((len(normal(c["n"])) / (z - a), arq.stem, c["n"][:50]))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-t", f"{fim - ini:.3f}", "-i", str(mp3), "-filter_complex", filtro, "-map", "[o]", "-b:a", "160k", str(saida / f"{arq.stem}.mp3")], check=True)
        d.update(audio=f"audio/{lote}/{arq.stem}.mp3", falas=falas, total=round((falas[-1][1] + FIM) * FPS),
                 inicios=[0] + [round((a - ANTECIPA) * FPS) for a, _ in falas[1:]])
        d.pop("palavras", None)
        gravar(arq, d)
        k += n
    durs = sorted((ler(a)["total"] / FPS, a.stem) for a in arqs)
    print(f"{len(arqs)} cortes de {total / 60:.1f} min | de {durs[0]} a {durs[-1]}")
    rel.sort()
    for x in rel[:5] + rel[-5:]:
        print(f"  {x[0]:.1f} letras/s  {x[1]}  {x[2]}")


def ouvir(lote, parte="1/1"):  # parte "1/3", "2/3"... divide os reels para rodar em paralelo
    import difflib
    import numpy as np
    from faster_whisper import WhisperModel
    modelo = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=8 if parte == "1/1" else 5)
    k, n = map(int, parte.split("/"))
    for arq in receitas(lote)[k - 1::n]:
        d = ler(arq)
        if d.get("palavras"):
            continue
        cru = subprocess.run(["ffmpeg", "-v", "error", "-i", str(RAIZ / "public" / d["audio"]), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
        segs, _ = modelo.transcribe(np.frombuffer(cru, dtype=np.float32), language="pt", word_timestamps=True)
        ouv = [w for s in segs for w in s.words]
        ps, lim = [], []  # estimativa: reparte cada cena pelas letras; a cena em si já está certa pelas pausas
        for (a, z), c in zip(d["falas"], d["cenas"]):
            w = c["n"].split()
            tot, t = sum(len(p) + 1.5 for p in w), a
            for p in w:
                dt = (z - a) * (len(p) + 1.5) / tot
                ps.append([p, t, t + dt])
                lim.append((a, z))
                t += dt
        certo = {}
        for b in difflib.SequenceMatcher(None, [liso(p[0]) for p in ps], [liso(w.word) for w in ouv], autojunk=False).get_matching_blocks():
            for j in range(b.size):
                w, i = ouv[b.b + j], b.a + j
                if abs(w.start - ps[i][1]) < 1.5 and lim[i][0] - 0.3 <= w.start <= lim[i][1]:
                    certo[i] = (max(float(w.start), lim[i][0]), min(float(w.end), lim[i][1] + 0.1))
        ult = -1.0
        for i in sorted(certo):  # descarta tempo que ande para trás
            if certo[i][0] < ult:
                del certo[i]
            else:
                ult = certo[i][0]
        i = 0
        while i < len(ps):
            if i in certo:
                ps[i][1:3] = certo[i]
                i += 1
                continue
            z = i
            while z < len(ps) and z not in certo and lim[z] == lim[i]:
                z += 1
            a = max(lim[i][0], ps[i - 1][2] if i and lim[i - 1] == lim[i] else lim[i][0])
            b = certo[z][0] if z < len(ps) and z in certo and lim[z] == lim[i] else lim[i][1]
            b = max(a + 0.05, b)
            for j in range(i, z):
                ps[j][1:3] = [a + (b - a) * (j - i) / (z - i), a + (b - a) * (j - i + 1) / (z - i)]
            i = z
        d["palavras"] = [[p, round(a * FPS), max(round(a * FPS) + 1, round(b * FPS))] for p, a, b in ps]
        assert all(x[1] <= y[1] for x, y in zip(d["palavras"], d["palavras"][1:])), arq.stem
        gravar(arq, d)
        faltou = " ".join(ps[i][0] for i in range(len(ps)) if i not in certo)
        print(f"{arq.stem}: {len(certo)}/{len(ps)} | {faltou}", flush=True)


def rodar(cmd):
    for n in range(3):
        r = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode == 0:
            return
        print(f"falhou (tentativa {n + 1}):", (r.stderr or r.stdout)[-1200:], flush=True)
    raise RuntimeError("desisti: " + " ".join(map(str, cmd))[:200])


PACOTE = RAIZ / "out/pacote"  # projeto empacotado 1 vez por rodada: cada reel reaproveita


def um(lote, arq, refazer=False):
    fila, tmp = RAIZ / "postagem/fila" / lote, RAIZ / "out" / lote
    mp4, png = fila / f"{arq.stem}.mp4", fila / f"{arq.stem}.png"
    (fila / f"{arq.stem}.txt").write_text(ler(arq)["legenda"], encoding="utf-8")
    if not png.exists():
        rodar([NPX, "remotion", "still", str(PACOTE), "CapaReel", str(png), f"--props={arq}", "--log=error"])
    if refazer or not mp4.exists():
        bruto, final = tmp / f"{arq.stem}.bruto.mp4", tmp / f"{arq.stem}.mp4"
        rodar([NPX, "remotion", "render", str(PACOTE), "Reel", str(bruto), f"--props={arq}", "--log=error"])
        rodar(["ffmpeg", "-v", "error", "-y", "-i", str(bruto), "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "2800k", "-bufsize", "5600k", "-pix_fmt", "yuv420p", "-profile:v", "high",
               "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(final)])
        bruto.unlink()
        final.replace(mp4)
    print("pronto", arq.stem, flush=True)


def capas(lote):
    """Só as capas, para conferir antes dos vídeos."""
    (RAIZ / "postagem/fila" / lote).mkdir(parents=True, exist_ok=True)
    rodar([NPX, "remotion", "bundle", "src/index.ts", f"--out-dir={PACOTE}", "--log=error"])
    with ThreadPoolExecutor(4) as p:
        list(p.map(lambda a: rodar([NPX, "remotion", "still", str(PACOTE), "CapaReel", str(RAIZ / "postagem/fila" / lote / f"{a.stem}.png"), f"--props={a}", "--log=error"]), receitas(lote)))
    print("CAPAS PRONTAS")


def render(lote, so=None):
    rodar([NPX, "remotion", "bundle", "src/index.ts", f"--out-dir={PACOTE}", "--log=error"])
    (RAIZ / "postagem/fila" / lote).mkdir(parents=True, exist_ok=True)
    (RAIZ / "out" / lote).mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(2) as p:
        list(p.map(lambda a: um(lote, a, bool(so)), [a for a in receitas(lote) if not so or a.stem[:2] in so.split(",")]))
    print("TUDO PRONTO")


if __name__ == "__main__":
    {"roteiros": roteiros, "narrar": narrar, "cortar": cortar, "ouvir": ouvir, "capas": capas, "render": render}[sys.argv[1]](*sys.argv[2:])
