"""Linguagem curta dos roteiros. R = reel; cenas: N nina, X exercício, P parte do corpo, D errado x certo,
NU número, B barras, L lista, F final. Opções das cenas: ver o tipo Cena em src/Reel.tsx."""
REELS = []


def _c(t, n, k):
    return {"t": t, "n": " ".join(n.split()), **{a: b for a, b in k.items() if b is not None and b is not False}}


def N(n, **k): return _c("nina", n, k)
def X(ex, n, **k): return _c("ex", n, {"ex": ex, **k})
def P(parte, n, **k): return _c("parte", n, {"parte": parte, **k})
def D(a, b, n, top, em2, **k): return _c("duo", n, {"a": a, "b": b, "top": top, "em2": em2, **k})
def NU(n, top, num, txt, fonte, em, **k): return _c("numero", n, {"top": top, "num": num, "txt": txt, "fonte": fonte, "em": em, **k})
def B(n, top, itens, fonte, ems, **k): return _c("barras", n, {"top": top, "itens": itens, "fonte": fonte, "ems": ems, **k})
def L(n, top, itens, ems, **k): return _c("lista", n, {"top": top, "itens": itens, "ems": ems, **k})
def F(n, **k):
    if "ebook" in n:  # cena final com a capa do ebook e LINK NA BIO na tela
        k = {"em": "ebook", "bem": "ebook", "ebook": True, "gesto": "forte", **k}
    return _c("fim", n, k)


def R(slug, capa, cenas, legenda, tags, **k):
    selo, l1, l2, quem, fundo = capa
    c = {"selo": selo, "l1": l1, "l2": l2, "fundo": fundo}
    if quem.startswith("@"):
        c["parte"], c["humor"] = quem[1:].split(":")
    else:
        c["ex"] = quem
    REELS.append({"nome": slug, "capa": c, "cenas": cenas, "legenda": legenda, "tags": tags, **k})
