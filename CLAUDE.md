# Treino na Sala (@treinonasala_)

Agente de uma página do Instagram em português do Brasil sobre treinos em casa: 5 Reels por dia, 100% feitos pelo Claude Code,
narração do Dark Planner (skill `darkplanner`), postagem automática na nuvem (skill `instagram-nuvem`).
Objetivo: crescer e vender infoprodutos (ebook).

- **Não produzir reels nem gerar áudio antes da autorização do usuário.**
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

## Status
- [x] 17/12/2026: pasta criada e pesquisa de virais feita
- [x] Nome e @: Treino na Sala, @treinonasala_; o usuário informou que ligou a Página do Facebook (falta confirmar pela API)
- [x] Robô instalado e testado com a fila vazia
- [ ] Usuário: entrar no Facebook no navegador do app e colocar FB_APP_SECRET no `.env`
- [ ] Token da Página: gerar no Explorer, `configurar treinonasala_`, `verificar`
- [x] Repositório público `canalbobproctor2025-hub/treino-na-sala` criado (17/12/2026)
- [ ] Segredos IG_USER_ID e IG_TOKEN no GitHub
- [ ] Testes `verificar`/`simular` na nuvem e ligar o relógio
- [ ] Personagem e identidade visual, voz do Dark Planner, 1 reel piloto aprovado
- [ ] Primeiro lote, ebook e página de venda
