# Treino na Sala (@treinonasala_)

Agente de uma página do Instagram em português do Brasil sobre treinos em casa: 5 Reels por dia, 100% feitos pelo Claude Code,
narração do Dark Planner (skill `darkplanner`), postagem automática na nuvem (skill `instagram-nuvem`).
Objetivo: crescer e vender infoprodutos (ebook).

- **Não produzir reels nem gerar áudio antes da autorização do usuário.**
- **Regra do usuário (26/12/2026): todo vídeo novo cita o ebook "30 Dias Contra o Sofá" e manda clicar no link da bio.** Vale do lote03 em diante, sem exceção:
  - na narração, na cena final (`F`), curto e ligado ao tema do vídeo (ex.: "Quer o plano completo? O ebook 30 Dias Contra o Sofá está no link da bio!"), variando a frase entre os reels;
  - na tela, a mesma chamada na cena final ("LINK NA BIO"); e também na legenda, que termina com a chamada para o link da bio.
  - Nunca citar preço nem prometer resultado ou emagrecimento. Conferir reel por reel antes de gerar o áudio.
- Referência principal: @prof.amarelo. Modelar estrutura, gancho e ritmo; nunca copiar personagem, texto, nome ou visual.
- Pesquisa e formatos: `pesquisa/PESQUISA-VIRAIS.md`.
- Técnica prevista: Remotion com boneco articulado em SVG. Projetos irmãos para reaproveitar: `../Cão Explicado` (`historias.py`,
  personagem com poses, lote com 1 áudio só) e `../Airfryer Todo Dia`.
- Cuidados de saúde: movimento correto, sem promessa de emagrecimento, sem diagnóstico, estudos conferidos.

## Postagem na nuvem (skill `instagram-nuvem`)
- Robô `scripts/postar_ig.py`, relógio `scripts/relogio.py` + `.github/workflows/relogio.yml`: 8h, 11h30, 14h, 18h e 21h (Brasília).
- Fila: `postagem/fila/<lote>/NN-nome.mp4` + `.txt` (legenda) + `.png` (capa). Depois `python scripts/postar_ig.py nuvem`.
- App da Meta reaproveitado: "Airfryer Todo Dia Publicador" (id 1667018381777844).
- Segredos só no `.env` (o usuário cola) e nos segredos do GitHub. Nunca mostrar nem commitar.
- @treinonasala (sem o _) é outra página de treinos; não confundir nas legendas e artes.

## Personagens e vídeo (Remotion) — aprovados pelo usuário em 17/12/2026
- **Nina**, treinadora: pele morena, coque cacheado, faixa verde-limão, top coral, calça violeta. **Sofazão**, o sofá folgado que tenta fazer desistir.
- Código: `src/Nina.tsx` (NinaLado para exercícios, NinaFrente para falas), `src/Sofazao.tsx`, `src/Sala.tsx`, `src/exercicios.ts`
  (poses: flexão e agachamento; cada exercício novo entra aqui), `src/corpo.tsx` (articulações e músculo aceso), `src/Artes.tsx` (Capa, Perfil, Folha, Teste).
- Capa nunca com fundo violeta (a calça da Nina some).
- Voz da Nina no Dark Planner: `430558c8-10b3-46d9-804f-e0c14afdd431` "Roberta - Casual, Engaging and Clear".
- Reel: `roteiros/<nome>.json` (narracao, legenda) -> 1 áudio com `--srt` em `public/audio/<nome>.mp3` -> `python scripts/sincronizar.py roteiros/<nome>.json`
  -> `npx remotion render src/index.ts Desafio out/bruto.mp4` -> ffmpeg com loudnorm -14 e yuv420p. Cenas do piloto em `src/Desafio.tsx`.
- Artes prontas em `identidade/` (foto-perfil, modelo-capa, personagens, teste-movimento, bio.txt).

## Lotes com 1 áudio só (padrão desde o lote 02)
- Roteiros em `roteiros/<lote>a.py`, `<lote>b.py` na linguagem de `roteiros/dsl.py`; motor em `src/Reel.tsx` (composições Reel e CapaReel),
  exercícios em `src/biblioteca.ts`, partes do corpo falantes em `src/Corpinho.tsx`.
- `python scripts/lote.py roteiros|narrar|cortar|ouvir|render <lote>` nesta ordem (explicação no topo do arquivo). `render <lote> 03,14` refaz só esses.
- `ouvir <lote> k/n` divide a conferência do Whisper em n processos; não rodar `roteiros` ao mesmo tempo (apaga marcações). `capas <lote>` refaz só as capas.
- Desde o lote 03 a cena final (`F`) com "ebook" na fala mostra o cartão do ebook + LINK NA BIO, e `roteiros` recusa reel sem essa chamada na fala, na tela e na legenda.
- `scripts/folha.py` monta a folha de conferência (1 quadro por cena). Conferir todos antes de subir.
- Subir: `python scripts/postar_ig.py nuvem`, commit, push. A fila segue a ordem `<lote>/NN`; não há data por reel, só a ordem (5 por dia).
  Temas com data (Natal, segunda-feira) dependem da posição certa na fila.
- O robô manda o vídeo por link público do Release (`video_url`); o envio direto (rupload) falha muito com ProcessingFailedError e ficou de reserva.

## Ebook "30 Dias Contra o Sofá"
- `python ebook/montar.py` gera `ebook/30-dias-contra-o-sofa.pdf` e `ebook/capa.png`; textos em `ebook/fonte/` (dias.ts, exercicios.ts, frente.tsx, depois.tsx).
- A pasta `ebook/` fica fora do git: o repositório é público e o ebook é produto pago. Nunca commitar nem subir em Release.
- Página de vendas: `python ebook/venda.py` gera as artes em `ebook/venda/` (`cel-1..3` celular, `comp-1..2` e `07-final` computador), textos em `ebook/fonte/Venda.tsx`.
  Montada no Checkout A da Kiwify (19/12/2026): https://pay.kiwify.com.br/apZ7kCi . Ao salvar no editor, esperar "Tudo certo!" antes de sair (o envio das imagens demora).
- Regras do usuário: nunca citar preço dentro do ebook; no máximo 70 páginas.

## Status
- [x] 17/12/2026: pasta criada e pesquisa de virais feita
- [x] Nome e @: Treino na Sala, @treinonasala_; o usuário informou que ligou a Página do Facebook (confirmado pela API)
- [x] Robô instalado e testado com a fila vazia
- [x] Login na Meta e FB_APP_SECRET no `.env`
- [x] Token da Página no `.env` (não expira; acesso aos dados até 03/2027) e `verificar` OK
- [x] Repositório público `canalbobproctor2025-hub/treino-na-sala` criado (17/12/2026)
- [x] Segredo IG_USER_ID no GitHub
- [x] Segredo IG_TOKEN no GitHub (o usuário cola; `COPIAR-TOKEN.cmd` copia do `.env`; repetir ao renovar o token)
- [x] Testes `verificar` e `simular` na nuvem OK
- [ ] Usuário: ativar 2FA no GitHub até 26/01/2027 (senão a conta de todos os canais fica restrita)
- [x] Personagens e identidade aprovados; roteiro do piloto em `roteiros/piloto-flexao.md`
- [x] Voz escolhida pelo usuário: Roberta
- [x] Reel piloto (`out/piloto-flexao.mp4`) aprovado pelo usuário em 17/12/2026: é o padrão de qualidade e entra no lote 1
- [x] Piloto publicado pela nuvem em 17/12/2026 (lote01), primeiro post real
- [x] Lote 02: 50 reels (18/12/2026 8h a 27/12/2026 21h), 1 áudio só; relógio ligado com INICIO no `relogio.yml`
- [x] Lote 03: 50 reels (29/12/2026 8h a 07/01/2027 21h), 1 áudio só, todos com o ebook; 28/12 ficou sem posts
- [ ] Próximo lote (lote04) na fila até 07/01/2027, começando pelo dia 08/01
- [x] 19/12/2026: ebook "30 Dias Contra o Sofá" pronto (69 páginas) e aprovado pelo usuário
- [ ] Revisão dos treinos por profissional com CREF (recomendada)
- [x] 19/12/2026: página de venda no ar na Kiwify
