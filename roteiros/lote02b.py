from dsl import D, F, L, N, NU, P, R, X

R("dor-no-dia-seguinte", ("MITO OU VERDADE", "DOEU NO DIA", "SEGUINTE?", "@musculo:dor", "coral"), [
 P("musculo", "Ai, ai, ai! Treinou ontem e hoje não consegue nem sentar? Fui eu!", humor="dor", top="DOEU HOJE?", balao="Ai, ai, ai!", bem="sentar"),
 N("Muita gente culpa o ácido lático. Mas ele some do músculo pouco tempo depois do treino.", top="ÁCIDO LÁTICO?", gesto="cintura", sofa="folgado", balao="Culpa do treino", bem="culpa"),
 P("musculo", "A dor do dia seguinte vem mais de pequenas lesões e da inflamação que aparece no conserto.", humor="dor", humor2="feliz", em2="conserto", top="É O CONSERTO"),
 NU("Ela costuma ser pior entre um e três dias depois do treino. Depois, vai embora.", "A dor costuma ser pior entre", "1 E 3 DIAS", "depois do treino", "Revisões sobre dor muscular tardia (Hotfiel e colegas, 2018)", "entre", ex="sentada"),
 X("caminhar", "O que ajuda? Movimento leve. Caminhe ou treine outra parte do corpo.", top="MOVIMENTO LEVE", nota="caminhe um pouco", em="caminhe", marca="certo"),
 N("E atenção: treino bom não precisa doer. Dor não é nota de prova!", top="DOR NÃO É NOTA", gesto="aponta", sofa="susto", balao="Então pode treinar?", bem="prova"),
 P("musculo", "Dor muito forte, inchaço ou urina escura? Corra pro médico.", humor="dor", top="SINAL DE ALERTA"),
 F("Mande pra quem está andando torto hoje e siga a Treino na Sala!", top="MANDE PRA ELE", em="mande", bem="siga")],
 "Você sabia que a dor do dia seguinte não é culpa do ácido lático? 😅\n\nEle some do músculo pouco depois do treino. A dor tardia vem mais de pequenas lesões e da inflamação do conserto, e costuma ser pior entre 1 e 3 dias.\n\nO que ajuda: movimento leve e treinar outra parte do corpo.\n\nDor muito forte, inchaço ou urina escura? Procure um médico na hora.", "#dormuscular #mitoouverdade #treinoemcasa #musculo #vocesabia")

R("ombro-fala", ("O OMBRO FALA", "ME USE", "DIREITO!", "@ombro:bravo", "violeta"), [
 P("ombro", "Oi, sou o seu ombro. Eu giro pra todo lado, e é por isso que reclamo tanto!", humor="bravo", top="SEU OMBRO", balao="Eu reclamo!", bem="reclamo"),
 P("ombro", "Sou a articulação mais solta do corpo. Quem me segura são os músculos em volta.", humor="feliz", sofa="folgado", balao="Deixa solto", bem="solta", top="BEM SOLTO"),
 X("lateral", "Pegue duas garrafas e abra os braços, só até a altura do ombro. Doze vezes.", top="ABRA OS BRAÇOS", num="12 x", nota="só até o ombro", em="altura"),
 X("desenvolver", "Depois, empurre pra cima. Dez vezes, sem dobrar as costas pra trás.", top="EMPURRE PRA CIMA", num="10 x"),
 X("toqueOmbro", "E termine com o toque no ombro: prancha alta, uma mão de cada vez. Oito de cada lado.", top="TOQUE NO OMBRO", num="8 CADA LADO"),
 P("ombro", "Comece leve! Eu prefiro uma garrafinha bem feita a um galão no sacrifício.", humor="feliz", top="COMECE LEVE", balao="Garrafinha!", bem="garrafinha"),
 P("ombro", "Dor à noite ou braço que não sobe? Aí é com médico ou fisioterapeuta.", humor="dor", top="NÃO IGNORE"),
 F("Salve o treino de ombro e siga a Treino na Sala!", em="salve", bem="siga", balao="Encosto serve?")],
 "Você sabia que o ombro é a articulação com mais movimento do corpo? 🤸\n\nPor isso, precisa de músculos fortes em volta.\n\nTreino com garrafas:\nAbrir os braços até a altura do ombro: 12\nEmpurrar pra cima: 10\nToque no ombro: 8 de cada lado\n\n2 a 3 voltas, começando leve. Dor à noite ou braço que não sobe? Procure um médico ou fisioterapeuta.", "#ombro #treinoemcasa #garrafa #exercicioemcasa #saude")

R("teste-da-cadeira", ("TESTE DE 30 SEGUNDOS", "QUANTAS VEZES", "VOCÊ LEVANTA?", "sentarLevantar", "petroleo"), [
 X("sentarLevantar", "Quantas vezes você consegue sentar e levantar em trinta segundos?", top="30 SEGUNDOS", conta=True, ciclo=40),
 N("Esse teste é usado por profissionais de saúde pra ver como anda a força das pernas.", top="TESTE DE VERDADE", gesto="aponta", sofa="susto", balao="Teste comigo?!", bem="teste"),
 X("sentarLevantar", "Use uma cadeira firme, encostada na parede. Braços cruzados no peito.", top="CADEIRA FIRME", nota="encostada na parede", em="encostada"),
 X("sentarLevantar", "Levante até ficar bem em pé e sente de novo. Conte só as completas.", top="SÓ AS COMPLETAS", conta=True, ciclo=40),
 X("agachamento", "O número foi baixo? Faça três séries de oito, três vezes por semana.", top="FOI BAIXO?", num="3 x 8"),
 X("sentarLevantar", "Anote hoje e repita daqui a trinta dias. A disputa é com você mesmo!", top="REPITA EM 30 DIAS", nota="anote o número", em="anote", marca="certo"),
 N("Se tiver tontura ou risco de queda, só faça com alguém do lado.", top="TONTURA? CUIDADO", gesto="cintura"),
 F("Comente o seu número e siga a Treino na Sala!", top="COMENTE SEU NÚMERO", em="comente", bem="siga", balao="Prefiro sentado")],
 "Você sabia que sentar e levantar por 30 segundos é um teste de força das pernas? 🪑\n\nComo fazer: cadeira firme encostada na parede, braços cruzados, e conte só as vezes completas.\n\nFoi baixo? Treine 3 x 8, 3 vezes por semana, e repita o teste em 30 dias.\n\nTem tontura ou risco de queda? Faça com alguém do lado.\n\nQual foi o seu número? 👇", "#teste #pernas #treinoemcasa #saude #desafio")

R("carga-leve", ("MITO OU VERDADE", "PESO LEVE", "FAZ CRESCER?", "@musculo:bravo", "coral"), [
 N("Dizem que sem peso pesado o músculo não cresce. Será?", top="SÓ COM MUITO PESO?", gesto="cintura", sofa="folgado", balao="Então nem tente", bem="cresce"),
 NU("Uma revisão comparou carga leve com carga pesada, em séries levadas até o limite.", "Carga leve x pesada", "ATÉ O LIMITE", "em vários estudos", "Schoenfeld e colegas, 2017, revisão de estudos", "limite", ex="rosca"),
 NU("Pra crescer, deu quase empate! Pra ganhar força máxima, a carga pesada ganhou.", "Pra fazer o músculo crescer, deu", "QUASE EMPATE", "pra força máxima, a pesada foi melhor", "Schoenfeld e colegas, 2017", "empate", parte="musculo"),
 P("musculo", "Eu não leio o número do halter. Eu sinto o esforço!", humor="bravo", humor2="feliz", em2="sinto", top="EU SINTO O ESFORÇO", balao="Esforço!", bem="esforco"),
 X("flexao", "Então, em casa, o segredo é chegar perto do limite, com a postura certa.", top="PERTO DO LIMITE", nota="postura certa", em="postura", marca="certo"),
 X("agachamento", "As últimas duas repetições têm que ser difíceis. Se sobrou muito, aumente ou desça mais devagar.", top="AS 2 ÚLTIMAS", nota="têm que ser difíceis", em="dificeis"),
 F("Mande pra quem só confia em academia e siga a Treino na Sala!", top="MANDE PRA ELE", em="mande", bem="siga", balao="Perdi a desculpa")],
 "Você sabia que peso leve também faz o músculo crescer? 🪶\n\nUma revisão de estudos de 2017 comparou cargas leves e pesadas em séries levadas até o limite. Pra crescer, foi parecido. Pra força máxima, a carga pesada ganhou.\n\nComo usar em casa: chegue perto do limite com boa postura. As 2 últimas repetições precisam ser difíceis.", "#hipertrofia #mitoouverdade #treinoemcasa #musculo #vocesabia")

R("cerebro-caminhada", ("O CÉREBRO FALA", "CAMINHAR", "ME FAZ BEM", "@cerebro:feliz", "violeta"), [
 P("cerebro", "Ei, eu sou o seu cérebro. Quando você caminha, quem ganha sou eu!", humor="feliz", top="SEU CÉREBRO", balao="Eba, caminhada!", bem="caminha"),
 NU("Num estudo, cento e vinte idosos foram divididos em dois grupos, por um ano.", "Participaram", "120 IDOSOS", "durante 1 ano", "Erickson e colegas, PNAS, 2011", "cento", ex="caminhar"),
 NU("Quem caminhou teve um aumento de dois por cento numa área ligada à memória. Quem só alongou teve queda.", "Hipocampo, área ligada à memória", "+2%", "em quem caminhou; no outro grupo, diminuiu", "Erickson e colegas, PNAS, 2011 (120 idosos)", "dois", parte="cerebro"),
 P("cerebro", "Parece pouco? Nessa idade, o normal é essa área diminuir um pouco a cada ano!", humor="feliz", sofa="susto", balao="Eu encolho?", bem="diminuir", top="PARECE POUCO?"),
 X("caminhar", "Eles caminhavam três vezes por semana. Comece com dez minutos e vá aumentando.", top="3x POR SEMANA", num="10 MINUTOS"),
 X("marcha", "Não dá pra sair? Marche na sala, ouvindo a sua música preferida.", top="OU NA SALA", nota="com música", em="musica"),
 F("Mande pra alguém que você quer ver bem por muitos anos. Siga a Treino na Sala!", top="MANDE PRA QUEM AMA", em="mande", bem="siga")],
 "Você sabia que caminhar também mexe com o cérebro? 🧠\n\nNum estudo com 120 idosos, quem caminhou 3 vezes por semana por 1 ano teve aumento de cerca de 2% no hipocampo, área ligada à memória. No grupo que só alongou, ela diminuiu.\n\nComo começar: 10 minutos, 3 vezes por semana, aumentando aos poucos. Vale marchar na sala.", "#cerebro #memoria #caminhada #treinoemcasa #vocesabia")

R("treino-antes-da-ceia", ("ANTES DA CEIA", "TREINO DE", "8 MINUTOS", "polichinelo", "coral"), [
 N("É véspera de Natal, a casa está cheia e você tem oito minutos. Bora?", top="VÉSPERA DE NATAL", gesto="oi", sofa="folgado", balao="Hoje não, né?", bem="bora"),
 X("marcha", "Comece marchando no lugar, um minuto, pra aquecer.", top="AQUEÇA", num="1 MINUTO"),
 X("agachamento", "Agora, quinze agachamentos. Dá pra fazer esperando o forno!", top="1. AGACHAMENTO", num="15 x"),
 X("flexaoSofa", "Dez flexões no sofá.", top="2. FLEXÃO NO SOFÁ", num="10 x", balao="Até no Natal?", bem="sofa"),
 X("ponte", "Quinze pontes de glúteo.", top="3. PONTE", num="15 x"),
 X("prancha", "E vinte segundos de prancha. Repita tudo mais uma vez.", top="4. PRANCHA", crono=True),
 N("Não é pra pagar a ceia. É pra você chegar nela com mais disposição!", top="NÃO É CASTIGO", gesto="vibra", sofa="derrotado", balao="Feliz Natal...", bem="disposicao"),
 F("Chame a família, salve este reel e siga a Treino na Sala. Feliz Natal!", top="CHAME A FAMÍLIA", em="chame", bem="siga")],
 "Você sabia que 8 minutos já quebram um dia inteiro parado? 🎄\n\nTreino antes da ceia:\nMarcha: 1 minuto\nAgachamento: 15\nFlexão no sofá: 10\nPonte: 15\nPrancha: 20 segundos\nRepita os 4 últimos mais uma vez.\n\nNão é castigo pela ceia. É disposição! Feliz Natal 🎁", "#natal #treinorapido #treinoemcasa #ceiadenatal #exercicioemcasa", festa=True)

R("caminhada-depois-da-ceia", ("DEPOIS DA CEIA", "LEVANTE POR", "5 MINUTOS", "caminhar", "petroleo"), [
 X("sentada", "Acabou de comer e já foi pro sofá? Espera aí!", top="JÁ FOI PRO SOFÁ?", balao="Vem, vem...", bem="espera"),
 P("coracao", "Depois da refeição, o açúcar no sangue sobe. É normal!", humor="feliz", top="DEPOIS DE COMER", nota="o açúcar sobe", em="sobe"),
 NU("Uma revisão de sete estudos viu que pausas curtas, com caminhada leve, ajudam a segurar essa subida.", "Caminhada leve, em pausas curtas", "AJUDA", "a segurar o açúcar depois de comer", "Buffey e colegas, Sports Medicine, 2022 (7 estudos)", "ajudam", ex="caminhar"),
 P("musculo", "Quando você anda, eu uso parte desse açúcar como combustível. Me leva pra passear!", humor="feliz", top="EU USO O AÇÚCAR", balao="Passear!", bem="passear"),
 X("caminhar", "Cinco minutinhos já valem. Dê uma volta no quarteirão ou pela casa.", top="5 MINUTOS", nota="sem pressa", em="volta"),
 N("Melhor ainda: chame a família toda pra ir junto. Dá até pra ver as luzes de Natal!", top="VÁ EM FAMÍLIA", gesto="oi", sofa="derrotado", balao="Fiquei sozinho", bem="junto"),
 N("Se você tem diabetes e usa insulina, siga a orientação do seu médico.", top="TEM DIABETES?", gesto="cintura"),
 F("Mande no grupo da família e siga a Treino na Sala!", top="MANDE NO GRUPO", em="mande", bem="siga")],
 "Você sabia que andar um pouco depois de comer ajuda a segurar o açúcar no sangue? 🎄🚶\n\nUma revisão de 7 estudos viu esse efeito com pausas curtas de caminhada leve.\n\nComo fazer: 5 minutos depois da ceia, sem pressa, de preferência em família.\n\nTem diabetes e usa insulina? Siga a orientação do seu médico.", "#natal #caminhada #glicose #treinoemcasa #saude", festa=True)

R("treino-silencioso", ("SEM BARULHO", "TREINO PRA", "APARTAMENTO", "ponteUni", "violeta"), [
 N("Mora em apartamento? Este treino não acorda nem o vizinho de baixo!", top="SEM BARULHO", gesto="cintura", sofa="bravo", balao="Shhh!", bem="vizinho", noite=True),
 X("agachamento", "Um: agachamento lento. Três segundos pra descer, doze vezes.", top="1. AGACHA LENTO", num="12 x", ciclo=100, noite=True),
 X("afundoTras", "Dois: afundo pra trás, pisando macio. Oito de cada lado.", top="2. AFUNDO", num="8 CADA LADO", noite=True),
 X("inseto", "Três: inseto morto. Oito de cada lado, sem tirar a lombar do chão.", top="3. INSETO MORTO", num="8 CADA LADO", noite=True),
 X("ponteUni", "Quatro: ponte com uma perna. Oito de cada lado.", top="4. PONTE", num="8 CADA LADO", noite=True),
 X("prancha", "Cinco: prancha, vinte e cinco segundos.", top="5. PRANCHA", crono=True, noite=True),
 N("Três voltas. Zero pulo. E devagar, fica até mais difícil!", top="3 VOLTAS, 0 PULO", gesto="forte", sofa="susto", balao="Nem ouvi!", bem="pulo", noite=True),
 F("Salve pra treinar à noite e mande pra quem mora em apartamento. Siga a Treino na Sala!", em="salve", bem="siga", noite=True)],
 "Você sabia que treinar devagar, sem pular, pode ser até mais difícil? 🤫\n\nTreino silencioso:\n1. Agachamento lento: 12\n2. Afundo pra trás: 8 de cada lado\n3. Inseto morto: 8 de cada lado\n4. Ponte com uma perna: 8 de cada lado\n5. Prancha: 25 segundos\n\n3 voltas, com 1 minuto de descanso.", "#apartamento #treinosilencioso #treinoemcasa #semimpacto #exercicioemcasa")

R("desafio-familia", ("DESAFIO EM FAMÍLIA", "QUEM", "AGUENTA MAIS?", "cadeirinha", "coral"), [
 N("Quem aguenta mais na sua família? Hoje a gente descobre!", top="DESAFIO EM FAMÍLIA", gesto="aponta", sofa="folgado", balao="Eu sou o juiz", bem="descobre"),
 X("cadeirinha", "Prova um: cadeirinha na parede. Costas coladas. Valendo!", top="PROVA 1: CADEIRINHA", crono=True),
 X("prancha", "Prova dois: prancha. O quadril caiu, está fora!", top="PROVA 2: PRANCHA", crono=True, balao="Caiu!", bem="fora"),
 X("equilibrio", "Prova três: um pé só, de olhos abertos. Encostou o outro no chão, perdeu.", top="PROVA 3: UM PÉ SÓ", crono=True),
 L("Cada prova vale um ponto. Empatou? Decide na cadeirinha de novo.", "O PLACAR", ["Cadeirinha: 1 ponto", "Prancha: 1 ponto", "Um pé só: 1 ponto", "Empate: cadeirinha"], ["cada", "prova", "ponto", "empatou"], sofa="folgado"),
 N("Quem perder lava a louça da ceia!", top="QUEM PERDER...", gesto="vibra", sofa="susto", balao="Eu nem tenho mão!", bem="louca"),
 N("E cada um no seu limite. Vovó, vovô e criança podem, com alguém por perto.", top="CADA UM NO SEU RITMO", gesto="cintura"),
 F("Marque a família e comente quem ganhou. Siga a Treino na Sala!", top="QUEM GANHOU?", em="comente", bem="siga")],
 "Você sabia que dá pra transformar treino em gincana de Natal? 🎄🏆\n\nProva 1: cadeirinha na parede\nProva 2: prancha\nProva 3: um pé só\nCada prova vale 1 ponto. Quem perder lava a louça!\n\nCada um no seu limite, e com alguém por perto de idosos e crianças.\n\nQuem ganhou aí? 👇", "#familia #desafio #natal #treinoemcasa #brincadeira", festa=True)

R("relaxar-antes-de-dormir", ("ANTES DE DORMIR", "3 MINUTOS", "PRA RELAXAR", "crianca", "violeta"), [
 N("O dia foi longo? Três minutos antes de dormir e o corpo desacelera.", top="DIA LONGO?", gesto="cintura", sofa="folgado", balao="Dorme aqui", bem="dormir", noite=True),
 X("crianca", "Primeiro, a postura da criança. Sente nos calcanhares, estique os braços e respire fundo.", top="1. POSTURA DA CRIANÇA", num="1 MINUTO", noite=True),
 X("flexorQuadril", "Depois, alongue o quadril: um joelho no chão e o corpo um pouco à frente.", top="2. QUADRIL", num="30 s CADA", noite=True),
 X("deitada", "Por fim, deite e solte o ar bem devagar, mais devagar do que você puxou.", top="3. SOLTE O AR", nota="bem devagar", em="devagar", noite=True),
 P("pulmao", "Puxe contando até quatro. Solte contando até seis. Eu adoro esse ritmo!", humor="feliz", top="4 PRA DENTRO", nota="6 pra fora", em="solte", noite=True),
 P("cerebro", "E nada de celular na cama! Eu ainda acho que é dia.", humor="bravo", humor2="sono", em2="dia", top="SEM CELULAR", noite=True),
 F("Salve pra fazer hoje à noite e siga a Treino na Sala. Bons sonhos!", em="salve", bem="siga", balao="Zzz...", noite=True)],
 "Você sabia que soltar o ar mais devagar ajuda o corpo a desacelerar? 🌙\n\nRotina de 3 minutos:\nPostura da criança: 1 minuto\nAlongar o quadril: 30 segundos de cada lado\nDeitado: puxe o ar em 4 tempos e solte em 6, por 1 minuto\n\nSe alguma posição doer, pule. E deixe o celular longe da cama.", "#dormirbem #relaxar #alongamento #treinoemcasa #respiracao")

R("exagerou-na-ceia", ("DIA 25", "EXAGEROU", "NA CEIA?", "@barriga:triste", "coral"), [
 P("barriga", "Ufa! Ontem foi rabanada, peru, pudim... Eu preciso conversar com você!", humor="triste", top="EXAGEROU?", balao="Ufa!", bem="pudim"),
 N("Primeiro: calma. Um dia não estraga nada. E treino não é castigo!", top="CALMA!", gesto="cintura", sofa="folgado", balao="Deita e chora", bem="castigo"),
 X("polichinelo", "Não adianta fazer mil polichinelos pra compensar. Isso só te deixa cansado e com raiva do exercício.", top="COMPENSAR? NÃO", marca="erro", nota="não funciona assim", em="isso"),
 L("Faça só o básico hoje: beba água, coma normalmente, caminhe um pouco e durma bem.", "HOJE, SÓ O BÁSICO", ["Beba água", "Coma normalmente", "Caminhe um pouco", "Durma bem"], ["beba", "coma", "caminhe", "durma"]),
 X("caminhar", "Dez a vinte minutos de caminhada leve já dão uma boa acordada.", top="CAMINHADA LEVE", num="10 A 20 MIN"),
 P("barriga", "E amanhã a gente volta pro treino normal. Combinado?", humor="feliz", top="AMANHÃ, NORMAL", balao="Combinado!", bem="combinado"),
 F("Mande pra quem está se culpando hoje e siga a Treino na Sala!", top="MANDE PRA ALGUÉM", em="mande", bem="siga", balao="E o panetone?")],
 "Você sabia que um dia de ceia não estraga a sua rotina? 🎄\n\nTreino não é castigo, e comida não é crime.\n\nHoje, só o básico:\nBeba água\nComa normalmente\nCaminhe de 10 a 20 minutos\nDurma bem\n\nAmanhã, vida normal.\n\nO que mais teve na sua ceia? 👇", "#natal #ceia #semculpa #treinoemcasa #saude", festa=True)

R("escada-escondida", ("FATO COM ESTUDO", "A ACADEMIA", "ESCONDIDA", "joelhoAlto", "petroleo"), [
 N("Tem uma academia escondida no seu prédio. E ela é de graça!", top="ACADEMIA DE GRAÇA", gesto="aponta", sofa="folgado", balao="Onde? Onde?", bem="graca"),
 X("joelhoAlto", "É a escada! Num estudo, pessoas paradas subiam escada rápido, em três momentos do dia.", top="É A ESCADA!", nota="3 vezes no dia", em="tres"),
 NU("Faziam isso três dias por semana, durante seis semanas. E o fôlego melhorou!", "Em 6 semanas, o fôlego", "MELHOROU", "um ganho pequeno, mas real", "Jenkins e colegas, 2019", "folego", parte="pulmao"),
 P("pulmao", "Foi um ganho modesto. Mas com menos de um minuto por vez? Eu topo!", humor="feliz", top="SEU FÔLEGO", balao="Eu topo!", bem="topo"),
 X("joelhoAlto", "Comece subindo um andar, no seu ritmo, segurando o corrimão.", top="COMECE COM 1 ANDAR", nota="use o corrimão", em="segurando", marca="certo"),
 X("joelhoAlto", "Mora em casa térrea? Faça trinta segundos de joelho alto, três vezes no dia.", top="SEM ESCADA?", num="30 SEGUNDOS"),
 P("coracao", "Problema no coração, no joelho ou falta de ar? Fale com um médico antes.", humor="triste", humor2="feliz", em2="fale", top="ANTES DE COMEÇAR"),
 F("Mande pra quem só usa o elevador e siga a Treino na Sala!", top="MANDE PRA ELE", em="mande", bem="siga", balao="Elevador é vida")],
 "Você sabia que subir escada em doses curtas já melhora o fôlego? 🪜\n\nNum estudo de 2019, pessoas sedentárias subiram escada rápido, 3 vezes no dia, 3 dias por semana. Em 6 semanas, o condicionamento melhorou um pouco.\n\nComo começar: 1 andar no seu ritmo, com a mão no corrimão. Sem escada? 30 segundos de joelho alto.\n\nProblema no coração ou falta de ar? Fale com um médico antes.", "#escada #condicionamento #treinoemcasa #vocesabia #saude")

R("inseto-morto", ("NOME FEIO", "INSETO", "MORTO", "inseto", "violeta"), [
 X("inseto", "Este exercício tem o pior nome do mundo. E é um dos melhores pro abdômen!", top="O PIOR NOME", nota="e funciona", em="melhores"),
 P("barriga", "O nome dele é inseto morto. E eu, o abdômen, trabalho sem parar aqui!", humor="bravo", humor2="feliz", em2="trabalho", top="INSETO MORTO", balao="Que nojo!", bem="inseto"),
 X("inseto", "Deite, levante os braços e dobre os joelhos no ar. Lombar sempre colada no chão.", top="A POSIÇÃO", nota="lombar no chão", em="lombar", marca="certo"),
 X("inseto", "Desça devagar um braço e a perna contrária. Volte e troque de lado.", top="LADOS OPOSTOS", nota="bem devagar", em="devagar"),
 N("O erro é tirar a lombar do chão. Se isso acontecer, desça menos a perna.", top="LOMBAR SUBIU?", gesto="aponta", sofa="folgado", balao="Eu tenho mola", bem="lombar"),
 X("inseto", "Três séries de seis pra cada lado, soltando o ar na descida.", top="COMECE ASSIM", num="3 x 6 CADA"),
 F("Comente qual exercício tem o pior nome e siga a Treino na Sala!", top="QUAL O PIOR NOME?", em="comente", bem="siga")],
 "Você sabia que existe um exercício chamado inseto morto? 🪲\n\nEle treina o abdômen pra segurar a lombar enquanto braços e pernas se mexem.\n\nComo fazer: deitado, braços pra cima, joelhos dobrados no ar. Desça um braço e a perna contrária, com a lombar colada no chão.\n3 x 6 de cada lado.\n\nQual exercício tem o pior nome? 👇", "#insetomorto #deadbug #abdomen #treinoemcasa #core")

R("flexao-parede-30-dias", ("DESAFIO 30 DIAS", "FLEXÃO", "NA PAREDE", "flexaoParede", "coral"), [
 X("flexaoParede", "A flexão mais fácil do mundo fica de pé. E você começa hoje!", top="A MAIS FÁCIL", nota="começa hoje", em="comeca"),
 N("É perfeita pra quem nunca treinou, está acima do peso ou voltando agora.", top="PRA QUEM É?", gesto="oi", sofa="folgado", balao="Pra mim não", bem="nunca"),
 X("flexaoParede", "Mãos na parede, na altura do peito. Corpo reto, da cabeça ao calcanhar.", top="CORPO RETO", nota="mãos na altura do peito", em="altura", marca="certo"),
 X("flexaoParede", "Semana um: três séries de dez.", semana=(1, "3 x 10")),
 X("flexaoParede", "Semana dois: três de quinze. Deu conta? Afaste um pouco os pés.", semana=(2, "3 x 15")),
 X("flexaoSofa", "Semana três: desça pro sofá. Três séries de seis.", semana=(3, "3 x 6"), balao="Ah, não!", bem="sofa"),
 X("flexaoSofa", "Semana quatro: no sofá, três séries de dez. Olha o quanto você evoluiu!", semana=(4, "3 x 10")),
 F("Salve o desafio e mande pra quem diz que não consegue. Siga a Treino na Sala!", em="salve", bem="siga", balao="Conseguiu...")],
 "Você sabia que a flexão na parede é um ótimo ponto de partida? 🧱\n\nDesafio de 30 dias:\nSemana 1: 3 x 10 na parede\nSemana 2: 3 x 15 na parede, pés um pouco mais longe\nSemana 3: 3 x 6 no sofá\nSemana 4: 3 x 10 no sofá\n\nDia sim, dia não. Sofá sempre encostado na parede.", "#flexao #iniciante #desafio30dias #treinoemcasa #exercicioemcasa")

R("erros-flexao", ("ERRADO x CERTO", "PARE DE FAZER", "FLEXÃO ASSIM", "flexaoCabeca", "petroleo"), [
 X("flexaoCabeca", "Pare de fazer flexão assim! São três erros que quase todo mundo comete.", top="PARE AGORA!", marca="erro", nota="3 erros", em="tres"),
 D(("flexaoCabeca", "CABEÇA CAI"), ("flexao", "OLHAR NO CHÃO"), "Erro um: a cabeça cai. Olhe pro chão, um pouco à frente das mãos.", "ERRO 1", "olhe"),
 D(("pranchaCaida", "QUADRIL CAI"), ("flexao", "CORPO RETO"), "Erro dois: o quadril despenca. Aperte o bumbum e a barriga o tempo todo.", "ERRO 2", "aperte"),
 X("flexao", "Erro três: cotovelo muito aberto. Aponte pra trás, na diagonal, como uma flecha.", top="ERRO 3: COTOVELO", nota="na diagonal", em="diagonal", marca="certo"),
 N("Não conseguiu manter a postura? Sem vergonha: volte pros joelhos.", top="SEM VERGONHA", gesto="cintura", sofa="folgado", balao="Ou pra mim", bem="joelhos"),
 X("flexaoJoelho", "Cinco flexões boas de joelhos ensinam mais do que vinte tortas.", top="5 BOAS", nota="melhor que 20 tortas", em="vinte", marca="certo"),
 F("Comente qual erro era o seu e siga a Treino na Sala!", top="QUAL ERA O SEU?", em="comente", bem="siga")],
 "Você sabia que a cabeça também erra na flexão? 😳\n\n1. Cabeça caindo: olhe pro chão, um pouco à frente das mãos.\n2. Quadril caindo: aperte o bumbum e a barriga.\n3. Cotovelo aberto: aponte pra trás, na diagonal.\n\nPerdeu a postura? Volte pros joelhos. 5 boas ensinam mais do que 20 tortas.\n\nQual era o seu erro? 👇", "#flexao #errosnotreino #treinoemcasa #peito #exercicioemcasa")

R("agachamento-30-dias", ("DESAFIO 30 DIAS", "AGACHAMENTO", "DO ZERO", "agachamento", "violeta"), [
 X("agachamento", "Um exercício, trinta dias e pernas bem mais fortes. Vamos?", top="30 DIAS", conta=True),
 P("gluteo", "Aqui trabalham a coxa, a panturrilha e eu, o glúteo. É uma festa!", humor="feliz", top="TODO MUNDO TRABALHA", balao="Festa!", bem="festa"),
 X("sentarLevantar", "Semana um: sente e levante do sofá. Três séries de dez.", semana=(1, "3 x 10"), balao="Oi, sumido", bem="sofa"),
 X("agachamento", "Semana dois: agora, sem o sofá. Três séries de dez.", semana=(2, "3 x 10")),
 X("agachamento", "Semana três: desça em três segundos. Três séries de doze.", semana=(3, "3 x 12"), ciclo=100),
 X("agachaSegura", "Semana quatro: segure dois segundos lá embaixo. Três séries de doze.", semana=(4, "3 x 12")),
 N("Dia sim, dia não. Músculo precisa de descanso. Joelho doeu? Diminua a descida.", top="DIA SIM, DIA NÃO", gesto="aponta", sofa="folgado", balao="Descanso é comigo", bem="descanso"),
 F("Salve o desafio, comente eu topo, e siga a Treino na Sala!", top="COMENTE: EU TOPO", em="comente", bem="siga")],
 "Você sabia que dá pra evoluir no agachamento sem colocar peso? 🦵\n\nDesafio de 30 dias:\nSemana 1: sentar e levantar do sofá, 3 x 10\nSemana 2: sem o sofá, 3 x 10\nSemana 3: descendo em 3 segundos, 3 x 12\nSemana 4: segurando 2 segundos embaixo, 3 x 12\n\nDia sim, dia não. Joelho doeu? Diminua a descida.\n\nComenta EU TOPO 👇", "#agachamento #desafio30dias #treinoemcasa #pernas #gluteos")

R("musculo-dorme", ("O MÚSCULO FALA", "EU CRESÇO", "DORMINDO", "@musculo:sono", "coral"), [
 P("musculo", "Shhh! Fale baixo. Eu estou crescendo!", humor="sono", top="SILÊNCIO!", balao="Zzz...", bem="crescendo", noite=True),
 P("musculo", "É isso mesmo. O treino é só o recado. A obra acontece no descanso.", humor="feliz", top="A OBRA É NO DESCANSO", noite=True),
 NU("Num estudo, pessoas de dieta dormiram cinco horas e meia ou oito horas e meia por noite.", "Duas semanas de dieta", "5h30 x 8h30", "na cama por noite", "Nedeltcheva e colegas, 2010 (10 pessoas)", "cinco", parte="cerebro", humor="sono"),
 NU("Dormindo pouco, elas perderam mais massa magra e menos gordura.", "Dormindo pouco, perderam", "MAIS MASSA MAGRA", "e menos gordura", "Nedeltcheva e colegas, 2010", "mais", parte="musculo", humor="triste"),
 N("Então, dormir também faz parte do treino. A recomendação pra adultos é de pelo menos sete horas.", top="PELO MENOS 7 HORAS", gesto="cintura", sofa="folgado", balao="Finalmente!", bem="dormir"),
 L("Deixe o quarto escuro, largue o celular mais cedo e durma sempre no mesmo horário.", "DURMA MELHOR", ["Quarto escuro", "Celular longe", "Mesmo horário"], ["deixe", "largue", "durma"], sofa="folgado"),
 F("Mande pra quem dorme tarde e siga a Treino na Sala!", top="MANDE PRA ELE", em="mande", bem="siga", balao="Essa eu apoio!", sofa="folgado")],
 "Você sabia que o músculo se recupera e cresce no descanso? 😴\n\nNum estudo pequeno, com 10 pessoas de dieta, dormir menos fez perder mais massa magra e menos gordura.\n\nComo ajudar: pelo menos 7 horas por noite, quarto escuro, celular longe e horário regular.\n\nQue horas você dormiu ontem? 👇", "#sono #musculo #descanso #treinoemcasa #vocesabia")

R("tres-pro-bumbum", ("SÓ 3 EXERCÍCIOS", "BUMBUM", "EM CASA", "coice", "violeta"), [
 N("Três exercícios pro bumbum que cabem na sua sala. Anote!", top="SÓ 3 EXERCÍCIOS", gesto="aponta", sofa="susto", balao="Bumbum? Opa", bem="bumbum"),
 X("ponte", "Um: ponte. Aperte dois segundos lá em cima. Quinze vezes.", top="1. PONTE", num="15 x", nota="aperte 2 segundos", em="aperte"),
 X("coice", "Dois: coice. De quatro apoios, empurre o pé pro teto. Doze de cada lado.", top="2. COICE", num="12 CADA LADO", nota="pé pro teto", em="teto"),
 X("afundoTras", "Três: afundo pra trás. Empurre o chão com o pé da frente. Oito de cada lado.", top="3. AFUNDO", num="8 CADA LADO"),
 P("gluteo", "Não balance as costas! Se você não me sente, vá mais devagar.", humor="bravo", humor2="feliz", em2="devagar", top="SEM BALANÇAR", balao="Me sentiu?", bem="sente"),
 X("ponteUni", "Três voltas, duas ou três vezes por semana. Quando ficar fácil, faça a ponte com uma perna.", top="2 A 3x POR SEMANA", num="3 VOLTAS"),
 F("Salve este treino e siga a Treino na Sala!", em="salve", bem="siga", balao="Vou sentir falta")],
 "Você sabia que dá pra treinar o bumbum sem nenhum aparelho? 🍑\n\n1. Ponte: 15, apertando 2 segundos\n2. Coice: 12 de cada lado\n3. Afundo pra trás: 8 de cada lado\n\n3 voltas, 2 a 3 vezes por semana. Sem balançar as costas. Ficou fácil? Ponte com uma perna só.", "#bumbum #gluteos #treinoemcasa #semaparelho #exercicioemcasa")

R("treino-com-mochila", ("SÓ UMA MOCHILA", "TREINO", "COMPLETO", "dobradica", "petroleo"), [
 X("dobradica", "A sua academia está jogada no canto do quarto. É a mochila!", top="SUA ACADEMIA", nota="é a mochila!", em="mochila"),
 N("Coloque livros ou garrafas de água. Comece com uns três quilos.", top="COMECE LEVE", gesto="aponta", sofa="folgado", balao="Põe uma almofada", bem="comece"),
 X("dobradica", "Um: terra. Empurre o bumbum pra trás, costas retas. Dez vezes.", top="1. TERRA", num="10 x", nota="bumbum pra trás", em="bumbum"),
 X("remada", "Dois: remada. Puxe a mochila até a barriga. Dez vezes.", top="2. REMADA", num="10 x"),
 X("agachamento", "Três: agachamento, com a mochila nas costas ou abraçada no peito. Doze vezes.", top="3. AGACHAMENTO", num="12 x"),
 X("ponte", "Quatro: ponte, com a mochila no quadril. Quinze vezes.", top="4. PONTE", num="15 x"),
 L("Três voltas. Ficou fácil? Coloque mais um livro.", "O PLANO", ["3 voltas", "1 minuto entre elas", "Ficou fácil? Mais 1 livro"], ["tres", "ficou", "coloque"], sofa="susto"),
 F("Salve, pegue a mochila e siga a Treino na Sala!", em="salve", bem="siga", balao="Mochila traidora")],
 "Você sabia que uma mochila com livros vira peso de treino? 🎒\n\n1. Terra: 10\n2. Remada: 10\n3. Agachamento: 12\n4. Ponte com a mochila no quadril: 15\n\n3 voltas, com 1 minuto entre elas. Comece com uns 3 quilos e, quando ficar fácil, coloque mais um livro.", "#mochila #treinoemcasa #semacademia #corpotodo #exercicioemcasa")

R("tres-testes", ("VOCÊ PASSA?", "3 TESTES", "EM CASA", "equilibrio", "coral"), [
 N("Três testes rápidos. Se passar em todos, comente: passei!", top="3 TESTES", gesto="aponta", sofa="folgado", balao="Duvido!", bem="passei"),
 X("equilibrio", "Teste um: vinte segundos num pé só, sem pular.", top="1. UM PÉ SÓ", crono=True),
 X("agachaSegura", "Teste dois: agache e segure vinte segundos, com o calcanhar no chão.", top="2. AGACHE E SEGURE", crono=True, nota="calcanhar no chão", em="calcanhar"),
 X("flexao", "Teste três: cinco flexões com o corpo reto. De joelhos, vale meio ponto!", top="3. CINCO FLEXÕES", conta=True, ciclo=40),
 N("Passou em todos? Parabéns! Passou em um? Ótimo, agora você sabe por onde começar.", top="E AÍ, PASSOU?", gesto="vibra", sofa="susto", balao="Zero de três", bem="um"),
 X("marcha", "Treine o que faltou por duas semanas e repita.", top="REPITA EM 2 SEMANAS", nota="treine o que faltou", em="treine", marca="certo"),
 F("Comente quantos você passou e desafie um amigo. Siga a Treino na Sala!", top="COMENTE: PASSEI", em="comente", bem="siga")],
 "Você sabia que 3 testes simples já mostram por onde começar? 🎯\n\n1. 20 segundos num pé só (equilíbrio)\n2. 20 segundos agachado, calcanhar no chão (pernas)\n3. 5 flexões com o corpo reto (braços e tronco)\n\nFaltou algum? Treine por 2 semanas e repita. Use um apoio por perto se precisar.\n\nPassou em quantos? 👇", "#teste #desafio #treinoemcasa #equilibrio #flexao")

R("antes-de-janeiro", ("ÚLTIMOS DIAS", "NÃO ESPERE", "JANEIRO", "joelhoAlto", "violeta"), [
 N("Faltam poucos dias pra virada, e você já prometeu: em janeiro eu começo!", top="EM JANEIRO...", gesto="cintura", sofa="folgado", balao="Isso, em janeiro", bem="janeiro"),
 P("cerebro", "Deixa eu te contar um segredo. Eu odeio começar tudo de uma vez!", humor="bravo", top="SEGREDO DO CÉREBRO", balao="Tudo não!", bem="odeio"),
 N("Então comece pequeno agora. Em janeiro, você já vai estar no segundo passo.", top="COMECE PEQUENO", gesto="aponta", sofa="susto", balao="Agora?!", bem="agora"),
 X("agachamento", "Hoje, dez agachamentos.", top="HOJE", num="10 x"),
 X("flexaoParede", "Amanhã, dez agachamentos e cinco flexões na parede.", top="AMANHÃ", num="10 + 5"),
 X("prancha", "Depois de amanhã, some dez segundos de prancha.", top="DEPOIS DE AMANHÃ", num="+ 10 s"),
 L("Vá somando um pouquinho por dia. No primeiro dia do ano, você já treina!", "UM POUCO POR DIA", ["Hoje: agachamento", "Amanhã: + flexão", "Depois: + prancha", "Dia 1º: você já treina!"], ["va", "somando", "pouquinho", "primeiro"], sofa="derrotado"),
 F("Comente comecei e siga a Treino na Sala!", top="COMENTE: COMECEI", em="comente", bem="siga", balao="Lá se foi 2027")],
 "Você sabia que começar pequeno facilita manter o hábito? 📆\n\nNão espere janeiro:\nHoje: 10 agachamentos\nAmanhã: + 5 flexões na parede\nDepois de amanhã: + 10 segundos de prancha\nE vá somando um pouquinho por dia.\n\nNo dia 1º, você já vai estar treinando. Comenta COMECEI 👇", "#anonovo #comecehoje #treinoemcasa #habito #motivacao")

R("osso-fala", ("O OSSO FALA", "EU TAMBÉM", "FICO FORTE", "@osso:feliz", "petroleo"), [
 P("osso", "Todo mundo fala de músculo. E eu? Sou o seu osso, e também quero treinar!", humor="triste", humor2="bravo", em2="tambem", top="E O OSSO?", balao="Eu existo!", bem="sou"),
 P("osso", "Eu não sou uma pedra. Eu me renovo a vida inteira e respondo ao esforço.", humor="feliz", top="EU SOU VIVO", sofa="folgado", balao="Eu sou espuma", bem="pedra"),
 NU("Um estudo acompanhou cento e uma mulheres depois da menopausa, com ossos mais fracos, por oito meses.", "Participaram", "101 MULHERES", "depois da menopausa, por 8 meses", "Watson e colegas (LIFTMOR), 2018", "cento", ex="dobradica"),
 NU("O treino de força, supervisionado, duas vezes por semana, melhorou a densidade dos ossos.", "A densidade dos ossos", "MELHOROU", "com treino de força supervisionado", "Watson e colegas (LIFTMOR), 2018", "melhorou", parte="osso"),
 X("sentarLevantar", "Em casa, comece com o básico: sentar e levantar, dez vezes.", top="COMECE COM O BÁSICO", num="10 x"),
 X("panturrilha", "E ponta do pé, quinze vezes, com apoio. Aumente a carga aos poucos.", top="PONTA DO PÉ", num="15 x"),
 P("osso", "Já tem osteoporose ou já quebrou um osso à toa? Treine com orientação profissional.", humor="triste", top="TEM OSTEOPOROSE?"),
 F("Mande pra sua mãe e siga a Treino na Sala!", top="MANDE PRA SUA MÃE", em="mande", bem="siga")],
 "Você sabia que o osso também responde ao treino? 🦴\n\nNum estudo com 101 mulheres depois da menopausa, 8 meses de treino de força pesado e supervisionado melhoraram a densidade dos ossos.\n\nComo começar em casa: sentar e levantar, 10 vezes, e ponta do pé, 15 vezes, com apoio. É o primeiro passo, não o mesmo treino do estudo.\n\nTem osteoporose ou fratura? Treine com orientação profissional.", "#ossos #menopausa #osteoporose #treinoemcasa #saude")

R("quadril-travado", ("SENTOU O DIA TODO?", "DESTRAVE", "O QUADRIL", "flexorQuadril", "coral"), [
 X("sentada", "Passou o dia sentado e levantou andando feito um robô? O quadril travou!", top="VIROU ROBÔ?", balao="Meu trabalho!", bem="robo"),
 N("Sentado, os músculos da frente do quadril ficam encurtados por horas.", top="HORAS ENCURTADO", gesto="cintura", sofa="folgado", balao="De nada", bem="horas"),
 X("flexorQuadril", "Primeiro: um joelho no chão, aperte o bumbum e leve o corpo à frente. Trinta segundos de cada lado.", top="1. ALONGUE", num="30 s CADA"),
 X("ponte", "Segundo: ponte, dez vezes, pra acordar o bumbum.", top="2. PONTE", num="10 x"),
 X("marcha", "Terceiro: marche no lugar, subindo bem os joelhos. Trinta segundos.", top="3. MARCHE", num="30 SEGUNDOS"),
 N("Leva três minutos. Faça no fim do expediente, todo dia.", top="SÓ 3 MINUTOS", gesto="forte", sofa="derrotado", balao="Foi embora...", bem="todo"),
 N("É pra sentir esticar, nunca dor forte. Se doer na virilha ou descer pela perna, procure ajuda.", top="DOR FORTE? PARE", gesto="aponta"),
 F("Salve pra fazer hoje e mande pra quem trabalha sentado. Siga a Treino na Sala!", em="salve", bem="siga")],
 "Você sabia que ficar horas sentado deixa a frente do quadril encurtada? 🤖\n\nRotina de 3 minutos:\n1. Joelho no chão, corpo à frente: 30 segundos de cada lado\n2. Ponte: 10\n3. Marcha com joelhos altos: 30 segundos\n\nÉ pra sentir esticar, não dor forte. Dor na virilha ou descendo pela perna? Procure ajuda.", "#quadril #alongamento #homeoffice #treinoemcasa #mobilidade")

R("aquecimento", ("ANTES DE TREINAR", "AQUEÇA EM", "2 MINUTOS", "polichinelo", "violeta"), [
 X("agachamento", "Você começa o treino assim, do nada? Então pare tudo!", top="DO NADA?", marca="erro", nota="falta aquecer", em="pare"),
 P("musculo", "Eu estava dormindo! Me dá dois minutos pra acordar.", humor="sono", humor2="feliz", em2="minutos", top="EU ESTAVA DORMINDO", balao="2 minutinhos", bem="acordar"),
 X("marcha", "Trinta segundos de marcha, balançando os braços.", top="1. MARCHA", num="30 SEGUNDOS"),
 X("polichinelo", "Trinta de polichinelo. Se preferir sem pulo, abra uma perna de cada vez.", top="2. POLICHINELO", num="30 SEGUNDOS"),
 X("agachamento", "Trinta de agachamento, descendo cada vez um pouco mais.", top="3. AGACHAMENTO", num="30 SEGUNDOS"),
 X("flexaoParede", "E trinta de flexão na parede. Pronto!", top="4. FLEXÃO NA PAREDE", num="30 SEGUNDOS"),
 N("E o alongamento parado? Deixe pro final. Antes, o corpo prefere movimento.", top="E O ALONGAMENTO?", gesto="aponta", sofa="folgado", balao="Eu nunca aqueço", bem="movimento"),
 F("Salve pra fazer antes de todo treino e siga a Treino na Sala!", em="salve", bem="siga")],
 "Você sabia que 2 minutos de movimento já preparam o corpo pro treino? 🔥\n\n30 segundos de cada:\n1. Marcha com os braços\n2. Polichinelo (ou sem pulo)\n3. Agachamento, descendo aos poucos\n4. Flexão na parede\n\nAlongamento parado e demorado? Deixe pro final.", "#aquecimento #treinoemcasa #polichinelo #exercicioemcasa #dicadetreino")

R("plano-da-semana", ("SALVE ISTO", "SEU TREINO", "DA SEMANA", "afundo", "coral"), [
 N("Não sabe o que treinar em cada dia? Está pronto. É só salvar!", top="SEMANA PRONTA", gesto="oi", sofa="folgado", balao="Sofá todo dia", bem="salvar"),
 X("agachamento", "Segunda: pernas. Agachamento, afundo e ponte.", top="SEGUNDA: PERNAS", num="3 x 10"),
 X("caminhar", "Terça: caminhada de vinte minutos.", top="TERÇA: CAMINHADA", num="20 MINUTOS"),
 X("flexaoJoelho", "Quarta: flexão, remada com mochila e prancha.", top="QUARTA: BRAÇO E TRONCO", num="3 x 8"),
 X("crianca", "Quinta: descanso, ou um alongamento leve.", top="QUINTA: DESCANSO", sofa="folgado", balao="Amo quinta!", bem="descanso"),
 X("escalador", "Sexta: corpo todo. Agachamento, flexão e escalador.", top="SEXTA: CORPO TODO", num="3 VOLTAS"),
 L("Sábado, algo divertido: dança, bola, bicicleta. Domingo, descanse sem culpa.", "FIM DE SEMANA", ["Sábado: dança, bola, bicicleta", "Domingo: descanso sem culpa"], ["sabado", "domingo"], sofa="folgado"),
 F("Salve agora, comece na segunda e siga a Treino na Sala!", top="SALVE AGORA", em="salve", bem="siga", balao="E eu, quando?")],
 "Você sabia que uma semana organizada facilita não faltar? 🗓️\n\nSegunda: agachamento, afundo e ponte, 3 x 10\nTerça: caminhada de 20 minutos\nQuarta: flexão, remada com mochila e prancha, 3 x 8\nQuinta: descanso ou alongamento\nSexta: agachamento, flexão e escalador, 3 voltas\nSábado: algo divertido\nDomingo: descanso\n\nAdapte ao seu nível.", "#planodetreino #treinoemcasa #semana #rotina #exercicioemcasa")
