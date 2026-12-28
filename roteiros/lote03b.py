from dsl import B, D, F, L, N, NU, P, R, X

# ---------------- 03/01 (domingo)
R("domingo-descanso", ("É DOMINGO", "DESCANSAR", "É TREINO?", "@musculo:sono", "petroleo"), [
 P("musculo", "Hoje é domingo, e eu tenho um pedido: me deixe em paz!", humor="sono", top="ME DEIXE EM PAZ", sofa="folgado", balao="Gostei dele", bem="paz"),
 N("Pois é, o músculo tem razão. O treino dá o recado, e o descanso faz a obra.", top="ELE TEM RAZÃO", gesto="cintura"),
 P("musculo", "Depois de um treino forte, eu gosto de um ou dois dias antes de repetir a mesma região.", humor="feliz", top="1 OU 2 DIAS", balao="Obrigado!", bem="dias"),
 X("caminhar", "Mas descansar não é virar estátua. Uma caminhada leve cai muito bem.", top="DESCANSO ATIVO", nota="caminhada leve", em="caminhada"),
 X("crianca", "Ou um minuto de alongamento, antes do almoço.", top="OU ALONGUE", num="1 MINUTO"),
 N("E durma bem hoje. A segunda-feira agradece!", top="DURMA BEM", gesto="forte", sofa="derrotado", balao="Amanhã não...", bem="segunda", noite=True),
 F("Mande pra quem nunca descansa! Treino e descanso já vêm marcados no ebook Trinta Dias Contra o Sofá, link na bio.", top="MANDE PRO APRESSADO")],
 "Você sabia que o descanso faz parte do treino? 😴\n\nDepois de um treino forte, espere 1 ou 2 dias pra repetir a mesma região.\n\nHoje dá pra fazer:\nCaminhada leve\n1 minuto de postura da criança\nDormir mais cedo", "#domingo #descanso #treinoemcasa #musculo #recuperacao")

R("sinais-que-funciona", ("SEM BALANÇA", "4 SINAIS DE", "QUE FUNCIONA", "@musculo:feliz", "coral"), [
 N("Acha que o treino não está funcionando? Procure estes quatro sinais!", top="4 SINAIS", gesto="aponta", sofa="folgado", balao="Desiste, vai", bem="sinais"),
 X("sentarLevantar", "Um: você levanta do sofá sem apoiar a mão.", top="1. SEM APOIAR A MÃO", nota="levanta fácil", em="levanta"),
 X("joelhoAlto", "Dois: a escada que cansava, agora cansa menos.", top="2. A ESCADA", nota="cansa menos", em="menos"),
 X("flexaoSofa", "Três: você faz mais repetições do que no primeiro dia.", top="3. MAIS REPETIÇÕES", conta=True, balao="Está pesada!", bem="mais"),
 P("cerebro", "Quatro: você sente falta quando não treina. Esse é o meu preferido!", humor="feliz", top="4. SENTE FALTA", balao="Virou hábito!", bem="falta"),
 N("No começo, a força costuma aparecer antes de qualquer mudança no espelho. Anote e tenha paciência!", top="A FORÇA VEM ANTES", gesto="forte"),
 F("Qual sinal você já tem? Comente! E anote tudo com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="QUAL VOCÊ JÁ TEM?")],
 "Você sabia que, no começo, a força costuma aparecer antes da mudança no espelho? 💪\n\n4 sinais de que está funcionando:\n1. Levantar do sofá sem apoiar a mão\n2. A escada cansa menos\n3. Mais repetições do que no dia 1\n4. Sentir falta quando não treina\n\nQual você já tem? 👇", "#evolucao #treinoemcasa #motivacao #forca #constancia")

R("joelho-na-escada", ("O JOELHO FALA", "DÓI NA", "ESCADA?", "@joelho:dor", "azul"), [
 P("joelho", "Ai! Desceu a escada e eu reclamei? Aqui é o seu joelho de novo!", humor="dor", top="DÓI NA ESCADA?", balao="Sou eu de novo!", bem="joelho"),
 P("joelho", "Na descida, a sua coxa funciona como um freio. Se ela é fraca, sobra pra mim.", humor="triste", top="A COXA É O FREIO", sofa="folgado", balao="Fica sentado", bem="fraca"),
 X("sentadaEstica", "Comece sentado: estique a perna, segure três segundos e desça. Dez de cada lado.", top="1. ESTIQUE A PERNA", num="10 CADA LADO", nota="segure 3 segundos", em="segure"),
 X("sentarLevantar", "Depois, sente bem devagar, contando até três. Oito vezes.", top="2. SENTE EM 3 SEGUNDOS", num="8 x", ciclo=100),
 X("ponte", "E a ponte, doze vezes, porque o quadril também ajuda.", top="3. PONTE", num="12 x"),
 P("joelho", "Só faça o que não dói. Inchou, travou ou a dor não passa? Médico ou fisioterapeuta!", humor="bravo", humor2="feliz", em2="medico", top="SEM DOR"),
 F("Mande pra quem sofre na escada! O plano completo é o ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE PRA ALGUÉM")],
 "Você sabia que a coxa funciona como um freio quando você desce a escada? 🦵\n\n1. Sentado, estique a perna e segure 3 segundos: 10 de cada lado\n2. Sente no sofá contando até 3: 8\n3. Ponte: 12\n\nFaça só o que não dói. Inchaço, travamento ou dor que não passa: procure um médico ou fisioterapeuta.", "#joelho #escada #quadriceps #treinoemcasa #saude")

R("forca-da-mao", ("FATO COM ESTUDO", "SUA MÃO", "DIZ MUITO", "remada", "petroleo"), [
 N("Abrir um pote de azeitona diz mais sobre a sua saúde do que você imagina!", top="ABRE O POTE?", gesto="forte", sofa="susto", balao="Era só pedir", bem="azeitona"),
 NU("Um estudo mediu a força da mão de quase cento e quarenta mil pessoas, em dezessete países.", "Mediram a força da mão de", "139.691", "pessoas em 17 países", "Leong e colegas, The Lancet, 2015 (estudo PURE)", "quase", parte="musculo"),
 NU("Mão mais fraca foi ligada a mais mortes no período. É uma ligação, não uma causa!", "Mão mais fraca foi ligada a", "MAIS RISCO", "é um sinal, não uma causa", "Leong e colegas, 2015", "fraca", parte="coracao"),
 P("osso", "A mão é só o termômetro. O que conta mesmo é ter o corpo todo forte!", humor="feliz", top="É UM TERMÔMETRO", balao="O corpo todo!", bem="todo"),
 X("remada", "Treine puxando uma mochila pesada, dez vezes, apertando bem a alça.", top="1. REMADA", num="10 x", nota="aperte a alça", em="apertando"),
 X("dobradica", "E levantando ela do chão, com as costas retas. Dez vezes.", top="2. TERRA", num="10 x", nota="costas retas", em="costas"),
 F("Comente se você abre o pote sozinho! Fique forte com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="VOCÊ ABRE O POTE?")],
 "Você sabia que a força da mão é usada em pesquisas sobre saúde? ✊\n\nNum estudo com 139.691 pessoas de 17 países, mãos mais fracas foram ligadas a mais mortes no período. É um sinal do corpo todo, não uma causa.\n\nComo treinar com mochila:\nRemada: 10, apertando a alça\nTerra: 10, costas retas\n3 séries, 2 vezes por semana.\n\nVocê abre o pote sozinho? 👇", "#forca #vocesabia #treinoemcasa #longevidade #curiosidades")

R("afundo-30-dias", ("DESAFIO 30 DIAS", "PERNA FORTE", "COM O SOFÁ", "afundoSofa", "coral"), [
 X("afundoSofa", "O sofá te enfraqueceu? Então use ele pra ficar forte. Desafio de trinta dias!", top="A VINGANÇA", balao="Socorro!", bem="forte"),
 X("afundoTras", "Semana um: passo pra trás, sem o sofá. Três séries de seis em cada perna.", semana=(1, "3 x 6 CADA")),
 X("afundoTras", "Semana dois: três de dez em cada perna.", semana=(2, "3 x 10 CADA")),
 X("afundoSofa", "Semana três: pé de trás no sofá. Desça pouco, três de cinco.", semana=(3, "3 x 5 CADA")),
 X("afundoSofa", "Semana quatro: três de oito. O peso fica no pé da frente!", semana=(4, "3 x 8 CADA")),
 N("Encoste o sofá na parede e fique perto de um apoio. Doeu o joelho? Volte uma semana.", top="SOFÁ NA PAREDE", gesto="aponta", sofa="bravo", balao="Me respeita!", bem="parede"),
 F("Salve o desafio! E o mês completo está no ebook Trinta Dias Contra o Sofá, no link da bio.", top="SALVE O DESAFIO", balao="Trinta?!")],
 "Você sabia que o sofá serve pra um dos exercícios de perna mais difíceis? 🛋️\n\nSemana 1: afundo pra trás, 3 x 6 cada\nSemana 2: 3 x 10 cada\nSemana 3: pé de trás no sofá, 3 x 5 cada\nSemana 4: 3 x 8 cada\n\nDia sim, dia não, com o sofá encostado na parede e um apoio por perto. Doeu o joelho? Volte uma semana.", "#desafio30dias #afundo #pernas #treinoemcasa #gluteos")

# ---------------- 04/01 (segunda)
R("primeira-segunda", ("PRIMEIRA SEGUNDA", "COMECE", "EM 5 MINUTOS", "agachamento", "azul"), [
 N("Primeira segunda-feira do ano! Muita gente começa hoje. Você também!", top="1ª SEGUNDA DO ANO", gesto="vibra", sofa="folgado", balao="Começa terça", bem="voce"),
 X("marcha", "Minuto um: marche, só pra acordar.", top="MINUTO 1", nota="marcha", em="marche"),
 X("agachamento", "Minuto dois: agachamento, no seu ritmo.", top="MINUTO 2", nota="agachamento", em="agachamento"),
 X("flexaoSofa", "Minuto três: flexão no sofá, com pausas.", top="MINUTO 3", balao="Segunda, já?", bem="sofa"),
 X("ponte", "Minuto quatro: ponte.", top="MINUTO 4", nota="ponte", em="ponte"),
 X("marcha", "Minuto cinco: marche de novo e respire. Acabou, você treinou!", top="MINUTO 5", nota="você treinou!", em="acabou", marca="certo"),
 F("Comente comecei! E pra não parar na quarta, pegue o ebook Trinta Dias Contra o Sofá, no link da bio.", top="COMENTE: COMECEI", balao="Ano novo, eu velho")],
 "Você sabia que 5 minutos bastam pra começar? ⏱️\n\n1 minuto de cada:\n1. Marcha\n2. Agachamento\n3. Flexão no sofá\n4. Ponte\n5. Marcha e respiração\n\nFez? Comenta COMECEI 👇", "#segundafeira #anonovo #treinoemcasa #comecehoje #treinorapido")

R("pare-abdominal-pescoco", ("PARE COM ISSO!", "PESCOÇO DÓI", "NO ABDOMINAL?", "abdominalPescoco", "coral"), [
 X("abdominalPescoco", "Pare de fazer abdominal assim! O seu pescoço está fazendo o trabalho todo.", top="PARE AGORA!", marca="erro", nota="puxando a cabeça", em="pescoco"),
 P("barriga", "Era pra ser o meu treino! Mas você puxa a cabeça, e eu fico só assistindo.", humor="triste", top="E EU ASSISTINDO", balao="Cadê a pipoca?", bem="assistindo"),
 D(("abdominalPescoco", "PUXA A CABEÇA"), ("abdominal", "SOBE A COSTELA"), "Solte a cabeça. Pense em levar a costela na direção do umbigo.", "MUDE ISTO", "pense"),
 X("abdominal", "Suba pouco, só até tirar as escápulas do chão. Solte o ar enquanto sobe.", top="SUBA POUCO", nota="solte o ar", em="solte", marca="certo"),
 X("inseto", "Ainda incomoda? Troque pelo inseto morto: a cabeça descansa no chão.", top="AINDA DÓI? TROQUE", nota="cabeça no chão", em="cabeca"),
 X("abdominal", "Três séries de dez bem feitas valem mais do que cem puxando.", top="10 BEM FEITAS", num="3 x 10"),
 F("Mande pra quem reclama do pescoço! Treine certo com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE PRA ALGUÉM")],
 "Você sabia que puxar a cabeça tira o trabalho do abdômen? 😖\n\n1. Mãos leves, sem puxar.\n2. Leve a costela na direção do umbigo.\n3. Suba pouco e solte o ar.\n\n3 séries de 10. Ainda incomoda? Troque pelo inseto morto. Dor no pescoço que não passa pede avaliação.", "#abdominal #errosnotreino #treinoemcasa #abdomen #pescoco")

R("braco-de-garrafa", ("7 MINUTOS", "BRAÇO COM", "2 GARRAFAS", "lateral", "petroleo"), [
 X("lateral", "Duas garrafas, sete minutos e um braço que vai pedir arrego!", top="2 GARRAFAS", num="7 MINUTOS"),
 X("rosca", "Rosca, por quarenta segundos. Cotovelo colado no corpo.", top="1. ROSCA", num="40 SEGUNDOS", nota="cotovelo colado", em="cotovelo"),
 X("desenvolver", "Descanse vinte. Agora, empurre pra cima por quarenta.", top="2. PRA CIMA", num="40 SEGUNDOS"),
 X("lateral", "Mais vinte de pausa. Abra os braços, só até a altura do ombro.", top="3. ABRA OS BRAÇOS", num="40 SEGUNDOS", nota="até o ombro", em="altura"),
 X("remada", "Pra fechar, remada com a mochila, por quarenta segundos.", top="4. REMADA", num="40 SEGUNDOS"),
 P("musculo", "Uma volta dá quatro minutos. Quase duas, sete! E eu já estou tremendo.", humor="dor", top="QUASE 2 VOLTAS", sofa="susto", balao="Dó de você", bem="tremendo"),
 F("Salve e pegue as garrafas! O resto do corpo está no ebook Trinta Dias Contra o Sofá, no link da bio.", top="SALVE E PEGUE A GARRAFA")],
 "Você sabia que garrafa cheia também é peso? 💧💪\n\n40 segundos de cada, 20 de pausa:\n1. Rosca\n2. Empurrar pra cima\n3. Abrir os braços\n4. Remada com mochila\n\nRepita até dar uns 7 minutos. Está leve? Garrafa maior ou com areia.", "#braco #biceps #ombro #treinoemcasa #garrafa")

R("depois-dos-50", ("DEPOIS DOS 50", "NÃO PARE", "FAÇA ESTES 4", "sentarLevantar", "azul"), [
 N("Passou dos cinquenta e mandaram você descansar? Eu mando você ficar forte!", top="DEPOIS DOS 50", gesto="forte", sofa="folgado", balao="Eu mandei", bem="descansar"),
 X("sentarLevantar", "Um: sentar e levantar, pra continuar dono das suas pernas.", top="1. SENTAR E LEVANTAR", num="3 x 8"),
 X("flexaoParede", "Dois: flexão na parede, pra empurrar porta, carrinho e a preguiça.", top="2. FLEXÃO NA PAREDE", num="3 x 8"),
 X("remada", "Três: remada com mochila leve, pras costas ficarem firmes.", top="3. REMADA", num="3 x 8"),
 X("equilibrio", "Quatro: um pé só, perto da parede, vinte segundos de cada lado.", top="4. EQUILÍBRIO", num="20 s CADA", nota="perto da parede", em="perto"),
 N("Duas vezes por semana já é um bom começo. Tem pressão alta ou outra doença? Fale com seu médico antes.", top="2x POR SEMANA", gesto="cintura"),
 F("Mande pra quem passou dos cinquenta! O ebook Trinta Dias Contra o Sofá tem três níveis, no link da bio.", top="MANDE PRA ELES")],
 "Você sabia que o músculo responde ao treino em qualquer idade? 💪\n\n1. Sentar e levantar: 3 x 8\n2. Flexão na parede: 3 x 8\n3. Remada com mochila leve: 3 x 8\n4. Um pé só: 20 segundos cada\n\n2 vezes por semana já é um bom começo. Tem pressão alta ou outra doença? Fale com seu médico antes.", "#50mais #forca #treinoemcasa #envelhecerbem #saude")

R("treino-do-escritorio", ("NO TRABALHO", "TREINE SEM", "NINGUÉM NOTAR", "sentadaEstica", "coral"), [
 X("sentadaEstica", "Dá pra treinar na reunião, e ninguém vai perceber!", top="TREINO SECRETO", balao="Shhh!", bem="ninguem"),
 X("sentadaEstica", "Um: estique a perna embaixo da mesa e segure cinco segundos. Oito de cada lado.", top="1. EMBAIXO DA MESA", num="8 CADA LADO", nota="segure 5 segundos", em="segure"),
 P("gluteo", "Dois: aperte o bumbum por cinco segundos e solte. Dez vezes, com cara de quem está ouvindo!", humor="feliz", top="2. APERTE E SOLTE", balao="Cara de sério", bem="cara"),
 X("panturrilha", "Três: esperando o café, suba na ponta do pé. Quinze vezes.", top="3. NO CAFÉ", num="15 x"),
 X("sentarLevantar", "Quatro: toda vez que levantar, sente e levante mais cinco.", top="4. MAIS CINCO", num="5 x", nota="toda vez", em="toda"),
 N("Isso não substitui o treino, mas quebra o dia inteiro parado.", top="QUEBRE O DIA PARADO", gesto="cintura", sofa="derrotado", balao="Até no trabalho?", bem="parado"),
 F("Marque o colega de reunião! E em casa, use o ebook Trinta Dias Contra o Sofá, no link da bio.", top="MARQUE O COLEGA")],
 "Você sabia que dá pra se mexer até na reunião? 🤫\n\n1. Esticar a perna embaixo da mesa: 8 de cada lado\n2. Apertar o glúteo por 5 segundos: 10\n3. Ponta do pé no café: 15\n4. Levantou? Sente e levante mais 5\n\nNão substitui o treino, mas quebra o dia parado.\n\nMarca o colega 👇", "#homeoffice #trabalho #treinoemcasa #sedentarismo #escritorio")

# ---------------- 05/01 (terça)
R("burpee-sem-medo", ("SEM PULO", "BURPEE", "PRA INICIANTE", "burpee", "petroleo"), [
 X("burpee", "Todo mundo odeia burpee. É porque ninguém ensinou a versão fácil!", top="VOCÊ ODEIA BURPEE?", nota="tem versão fácil", em="versao"),
 X("agachamento", "Passo um: agache e coloque as mãos no chão.", top="1. AGACHE", nota="mãos no chão", em="maos"),
 X("pranchaAlta", "Passo dois: leve um pé pra trás, depois o outro. Você está na prancha!", top="2. UM PÉ, DEPOIS O OUTRO", nota="prancha", em="prancha"),
 X("burpee", "Passo três: volte um pé de cada vez e fique em pé. Sem pulo, sem drama.", top="3. VOLTE E LEVANTE", num="SEM PULO", sofa="susto", balao="Cansei de ver", bem="drama"),
 D(("pranchaCaida", "QUADRIL CAI"), ("pranchaAlta", "CORPO RETO"), "Cuidado na prancha: não deixe o quadril cair. Aperte a barriga.", "CUIDADO", "aperte"),
 X("burpee", "Comece com cinco, descanse e repita três vezes.", top="COMECE ASSIM", num="3 x 5"),
 F("Mande pra quem odeia burpee! E vença o medo com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE PRA QUEM ODEIA")],
 "Você sabia que o burpee não precisa ter pulo? 😅\n\n1. Agache e apoie as mãos no chão\n2. Um pé pra trás, depois o outro\n3. Volte um pé de cada vez e levante\n\n3 séries de 5. Ainda é difícil? Apoie as mãos no sofá.", "#burpee #cardio #treinoemcasa #iniciante #semimpacto")

R("triceps-fechado", ("DESAFIO 30 DIAS", "FLEXÃO", "FECHADA", "flexaoJoelho", "azul"), [
 X("flexaoSofa", "Junte as mãos e a mesma flexão vira um treino de tríceps!", top="JUNTE AS MÃOS", nota="treino de tríceps", em="triceps", aceso=["triceps"]),
 P("musculo", "Oi, eu sou o tríceps! Na flexão fechada, você me chama de verdade.", humor="feliz", top="AGORA É COMIGO", balao="Me chamou?", bem="chama"),
 X("flexaoSofa", "Semana um: mãos juntas no sofá. Três séries de seis.", semana=(1, "3 x 6"), aceso=["triceps"]),
 X("flexaoSofa", "Semana dois: três séries de dez.", semana=(2, "3 x 10"), aceso=["triceps"]),
 X("flexaoJoelho", "Semana três: no chão, de joelhos. Três de seis.", semana=(3, "3 x 6"), aceso=["triceps"]),
 X("flexaoJoelho", "Semana quatro: três de dez, com o cotovelo perto do corpo.", semana=(4, "3 x 10"), aceso=["triceps"]),
 N("Doeu o punho ou o cotovelo? Afaste um pouco as mãos.", top="DOEU O PUNHO?", gesto="aponta", sofa="folgado", balao="Eu avisei", bem="punho"),
 F("Salve o desafio do tchau firme! O plano completo é o ebook Trinta Dias Contra o Sofá, no link da bio.", top="SALVE O DESAFIO")],
 "Você sabia que aproximar as mãos na flexão pede mais do tríceps? 💪\n\nSemana 1: mãos juntas no sofá, 3 x 6\nSemana 2: 3 x 10\nSemana 3: no chão, de joelhos, 3 x 6\nSemana 4: 3 x 10\n\nDia sim, dia não, cotovelo perto do corpo. Doeu o punho ou o cotovelo? Afaste um pouco as mãos.", "#triceps #flexao #desafio30dias #treinoemcasa #braco")

R("perna-mais-fraca", ("FAÇA O TESTE", "QUAL PERNA", "É MAIS FRACA?", "aviao", "coral"), [
 X("aviao", "Uma das suas pernas é mais fraca que a outra. Vamos descobrir qual!", top="QUAL É A FRACA?", nota="faça o teste", em="descobrir"),
 X("equilibrio", "Teste um: fique num pé só, trinta segundos. Em qual lado você balança mais?", top="TESTE 1", crono=True),
 X("afundoTras", "Teste dois: afundo pra trás, oito de cada lado. Qual perna cansou primeiro?", top="TESTE 2", num="8 CADA LADO"),
 N("Uma pequena diferença é normal. Mas dá pra equilibrar!", top="É NORMAL", gesto="cintura", sofa="folgado", balao="Tenho 4 iguais", bem="diferenca"),
 X("aviao", "Comece sempre pela perna fraca. A forte faz o mesmo número, e não mais.", top="COMECE PELA FRACA", nota="mesmo número", em="mesmo", marca="certo"),
 X("ponteUni", "Avião, seis de cada lado. E ponte com uma perna, oito.", top="2 EXERCÍCIOS", num="6 E 8 CADA"),
 F("Comente: direita ou esquerda? E equilibre com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="DIREITA OU ESQUERDA?")],
 "Você sabia que quase todo mundo tem um lado um pouco mais forte? 🦩\n\nTeste:\n1. Um pé só por 30 segundos de cada lado\n2. Afundo pra trás: 8 de cada lado\n\nComo equilibrar: comece pela perna fraca e faça o mesmo número na forte. Avião, 6 cada, e ponte com uma perna, 8 cada.\n\nQual é a sua mais fraca? 👇", "#teste #equilibrio #pernas #treinoemcasa #desafio")

R("ombro-caido", ("OLHA A POSTURA", "VIVE NO", "CELULAR?", "sentada", "petroleo"), [
 X("sentada", "Você está torto agora, olhando este vídeo. Eu sei! Ajeite aí.", top="AJEITE AÍ!", balao="Deixa assim", bem="torto"),
 P("coluna", "Obrigada! Eu não quebro por causa do celular. Mas odeio ficar horas do mesmo jeito.", humor="feliz", top="OBRIGADA!", balao="Mude, por favor", bem="horas"),
 N("Não existe postura perfeita. A melhor é a próxima: mude de posição toda hora!", top="MUDE TODA HORA", gesto="aponta", sofa="susto", balao="Não me largue!", bem="mude"),
 X("remada", "E fortaleça as costas. Remada com mochila, dez vezes.", top="1. REMADA", num="10 x"),
 X("superman", "Super-herói, dez vezes, subindo só um pouco.", top="2. SUPER-HERÓI", num="10 x"),
 X("passaro", "E quatro apoios, seis de cada lado. Três voltas, e está feito!", top="3. QUATRO APOIOS", num="6 CADA LADO"),
 F("Mande pra quem vive no celular! O treino das costas está no ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE PRO VICIADO")],
 "Você sabia que a melhor postura é a próxima? 📱\n\nFicar horas na mesma posição incomoda mais do que não estar \"perfeito\". Mude toda hora e fortaleça as costas:\n1. Remada com mochila: 10\n2. Super-herói: 10\n3. Quatro apoios: 6 de cada lado\n3 voltas, 2 ou 3 vezes por semana.\n\nDor que não passa ou formigamento? Procure um profissional.", "#postura #costas #celular #treinoemcasa #coluna")

R("tres-niveis-agachamento", ("QUAL É O SEU?", "3 NÍVEIS DE", "AGACHAMENTO", "agachaPulsa", "azul"), [
 X("agachamento", "Existem três níveis de agachamento. Será que você passa do segundo?", top="3 NÍVEIS", nota="qual é o seu?", em="sera"),
 X("sentarLevantar", "Nível um: sente e levante do sofá. Conseguiu quinze? Passe de fase!", top="NÍVEL 1", num="15 x", balao="Fique mais!", bem="sofa"),
 X("agachamento", "Nível dois: sem o sofá, descendo em três segundos. Quinze também.", top="NÍVEL 2", num="15 x", nota="desça em 3 segundos", em="descendo", ciclo=100),
 X("agachaPulsa", "Nível três: desça e fique lá, dando pulsinhos. Vinte segundos sem subir!", top="NÍVEL 3", crono=True),
 P("musculo", "Tremeu? Sou eu, a sua coxa, pedindo socorro. Quer dizer, dando parabéns!", humor="dor", humor2="feliz", em2="parabens", top="TREMEU?", balao="Socorro!", bem="socorro"),
 N("Só passe de nível sem dor no joelho e com o pé inteiro no chão.", top="REGRA DO JOGO", gesto="cintura"),
 F("Comente o seu nível! E suba com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="QUAL É O SEU NÍVEL?")],
 "Você sabia que dá pra deixar o agachamento mais difícil sem nenhum peso? 🎮\n\nNível 1: sentar e levantar do sofá, 15\nNível 2: sem sofá, descendo em 3 segundos, 15\nNível 3: embaixo, pulsando por 20 segundos\n\nSó passe de fase sem dor e com o pé inteiro no chão.\n\nQual é o seu nível? 👇", "#agachamento #niveis #treinoemcasa #pernas #desafio")

# ---------------- 06/01 (quarta)
R("mulher-e-forca", ("MITO OU VERDADE", "FORÇA DEIXA", "MULHER GRANDE?", "rosca", "coral"), [
 N("Mulher que treina força fica enorme? Sou mulher, treino, e vou te contar!", top="FICA ENORME?", gesto="forte", sofa="folgado", balao="Fica gigante!", bem="enorme"),
 P("musculo", "Quem me dera crescer tão fácil! Pra ficar enorme, são anos de treino pesado e muita comida.", humor="bravo", top="NÃO É DO NADA", balao="Quem me dera!", bem="facil"),
 L("O que costuma vir antes: força no dia a dia, firmeza e disposição.", "O QUE VEM ANTES", ["Força no dia a dia", "Firmeza", "Disposição"], ["forca", "firmeza", "disposicao"], sofa="susto"),
 P("osso", "E eu ganho junto! Músculo puxando é um bom motivo pra eu continuar forte.", humor="feliz", top="O OSSO AGRADECE", balao="Eu também!", bem="junto"),
 X("dobradica", "Então pegue a mochila sem medo. Terra, dez vezes.", top="1. TERRA", num="10 x"),
 X("remada", "Remada, dez. E agachamento com a mochila, dez.", top="2. REMADA", num="10 x", ex2="agachamento", em2="agachamento"),
 F("Mande pra amiga que tem medo de peso! O ebook Trinta Dias Contra o Sofá está no link da bio.", top="MANDE PRA AMIGA")],
 "Você sabia que ninguém fica enorme do nada treinando força? 🏋️‍♀️\n\nIsso pede anos de treino pesado e muita comida. O que costuma vir antes é força pro dia a dia, e os ossos também gostam do estímulo.\n\nCom mochila, 3 voltas:\n1. Terra: 10\n2. Remada: 10\n3. Agachamento: 10\n\nMarca a amiga que tem medo de peso 👇", "#mulheresquetreinam #mitoouverdade #treinodeforca #treinoemcasa #forcafeminina")

R("pulmao-respira", ("O PULMÃO FALA", "VOCÊ PRENDE", "O AR?", "@pulmao:bravo", "petroleo"), [
 P("pulmao", "Ei! Por que você me prende toda vez que faz força?", humor="bravo", top="ME SOLTE!", balao="Cadê o ar?", bem="prende"),
 X("prancha", "Olha você na prancha, vermelho feito um tomate. Respire!", top="FEITO TOMATE", marca="erro", nota="respire!", em="respire"),
 P("pulmao", "Quando você tranca o ar com força, a pressão sobe. E o coração não gosta nada disso.", humor="triste", top="A PRESSÃO SOBE", sofa="susto", balao="Eita!", bem="pressao"),
 X("agachamento", "É simples: puxe o ar descendo e solte subindo.", top="DESCE: PUXA", nota="sobe: solta", em="solte", marca="certo"),
 X("flexaoSofa", "Na flexão, igual: puxe o ar na descida e solte quando empurra.", top="NA FLEXÃO", nota="solte ao empurrar", em="solte", marca="certo"),
 P("pulmao", "Esqueceu a regra? Conte as repetições em voz alta. Falando, você não me prende!", humor="feliz", top="CONTE EM VOZ ALTA", balao="Um, dois, três!", bem="conte"),
 F("Mande pra quem vira tomate! E respire com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE PRO TOMATE")],
 "Você sabia que prender o ar fazendo força eleva a pressão naquele momento? 🫁\n\nRegra simples:\nPuxe o ar na parte fácil.\nSolte na parte difícil.\nNa prancha, respire o tempo todo.\n\nTruque: conte as repetições em voz alta. Tem pressão alta ou problema no coração? Fale com seu médico antes de treinar.", "#respiracao #treinoemcasa #pulmao #errosnotreino #vocesabia")

R("perna-em-quatro-minutos", ("CRONÔMETRO LIGADO", "PERNAS EM", "4 MINUTOS", "agachaPulsa", "azul"), [
 N("Quatro minutos, só pernas, sem sair do lugar. Aposto que você para no terceiro!", top="4 MINUTOS", gesto="aponta", sofa="folgado", balao="Paro no zero", bem="aposto"),
 X("agachamento", "Minuto um: agachamento. Conte quantos saem.", top="MINUTO 1", conta=True, ciclo=46),
 X("afundoTras", "Minuto dois: afundo pra trás, trocando de perna.", top="MINUTO 2", nota="troque de perna", em="trocando"),
 X("agachaPulsa", "Minuto três: agache e pulse lá embaixo. Pode parar e voltar!", top="MINUTO 3", nota="pode parar e voltar", em="pode"),
 X("panturrilha", "Minuto quatro: ponta do pé. Está acabando, não senta agora!", top="MINUTO 4", nota="não senta agora", em="senta", sofa="bravo", balao="Senta, sim!", bem="acabando"),
 P("musculo", "Acabou? Amanhã, na escada, você vai se lembrar de mim!", humor="feliz", top="ATÉ AMANHÃ!", balao="Te vejo lá!", bem="escada"),
 F("Comente em que minuto você parou! E continue com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="PAROU EM QUAL?")],
 "Você sabia que 4 minutos já cansam bastante as pernas? 🔥\n\n1. Agachamento\n2. Afundo pra trás, trocando de perna\n3. Agachado, pulsando\n4. Ponta do pé\n\n1 minuto de cada, com as pausas que precisar. Dor no joelho? Troque por sentar e levantar.\n\nEm que minuto você parou? 👇", "#pernas #treinorapido #treinoemcasa #desafio #4minutos")

R("pegar-peso-do-chao", ("CUIDADO!", "VOCÊ PEGA", "PESO ASSIM?", "errTronco", "coral"), [
 X("errTronco", "Compra pesada no chão, criança pedindo colo. Você pega de qualquer jeito?", top="DE QUALQUER JEITO?", marca="erro", sofa="folgado", balao="Deixa no chão", bem="compra"),
 P("coluna", "Eu aguento bastante coisa! Mas prefiro dividir o serviço com as pernas e o quadril.", humor="triste", humor2="feliz", em2="dividir", top="DIVIDE COMIGO?", balao="Por favor!", bem="prefiro"),
 X("dobradica", "Chegue perto do peso, dobre o quadril e deixe as costas firmes.", top="CHEGUE PERTO", nota="dobre o quadril", em="dobre", marca="certo"),
 X("dobradica", "Peso colado no corpo, solte o ar e empurre o chão com os pés.", top="EMPURRE O CHÃO", nota="peso colado no corpo", em="colado", marca="certo"),
 X("dobradica", "Treine com a mochila: três séries de dez, aumentando aos poucos.", top="TREINE ISTO", num="3 x 10"),
 N("Assim, quando a vida pedir força, ela já vai estar lá!", top="FORÇA PRA VIDA", gesto="forte"),
 F("Mande pra quem carrega tudo sozinho! O ebook Trinta Dias Contra o Sofá está no link da bio.", top="MANDE PRO FORTÃO")],
 "Você sabia que pegar peso do chão também é exercício, e se treina? 📦\n\n1. Chegue perto do peso\n2. Dobre o quadril, costas firmes\n3. Peso colado no corpo\n4. Solte o ar e empurre o chão com os pés\n\nTreine com a mochila: 3 x 10, aumentando aos poucos. Dor forte nas costas? Procure um médico ou fisioterapeuta antes.", "#costas #levantamentoterra #treinoemcasa #diaadia #forca")

R("equilibrio-evita-queda", ("PRA QUEM AMA", "EVITE UMA", "QUEDA", "equilibrio", "petroleo"), [
 N("Este treino pode evitar uma queda. Pense em alguém com mais de sessenta!", top="PENSE EM ALGUÉM", gesto="aponta", sofa="susto", balao="Eu amorteço!", bem="queda"),
 NU("Uma grande revisão juntou cinquenta e nove estudos, com quase treze mil idosos.", "Juntaram", "59 ESTUDOS", "com quase 13 mil idosos", "Sherrington e colegas, Cochrane, 2019", "cinquenta", ex="caminhar"),
 B("Quem fez exercício caiu cerca de vinte e três por cento menos do que quem não fez.", "Número de quedas", [("Sem exercício", 100, "mais quedas"), ("Com exercício", 77, "23% menos")], "Sherrington e colegas, Cochrane, 2019", ["exercicio", "vinte"], parte="osso"),
 X("equilibrio", "O que mais ajuda é equilíbrio e força. Um pé só, dez segundos, segurando num apoio.", top="1. UM PÉ SÓ", num="10 s CADA", nota="segure num apoio", em="segurando"),
 X("sentarLevantar", "E sentar e levantar da cadeira, oito vezes.", top="2. SENTAR E LEVANTAR", num="8 x"),
 N("Sempre com alguém por perto. Já caiu ou sente tontura? Procure um profissional primeiro.", top="COM ALGUÉM PERTO", gesto="cintura"),
 F("Mande pros seus pais e avós! O ebook Trinta Dias Contra o Sofá está no link da bio.", top="MANDE PROS SEUS PAIS")],
 "Você sabia que exercício reduz quedas em idosos? ❤️\n\nUma revisão da Cochrane de 2019, com 59 estudos e quase 13 mil pessoas, encontrou cerca de 23% menos quedas em quem fez exercício.\n\nPra começar, com apoio e alguém por perto:\nUm pé só: 10 segundos cada\nSentar e levantar: 8\n\nJá caiu ou sente tontura? Procure um profissional antes.", "#idosos #equilibrio #prevencao #treinoemcasa #terceiraidade")

# ---------------- 07/01 (quinta)
R("abdomen-30-dias", ("DESAFIO 30 DIAS", "ABDÔMEN", "FORTE", "inseto", "azul"), [
 X("inseto", "Trinta dias pra ter um abdômen mais forte, sem nenhum abdominal tradicional!", top="ABDÔMEN FORTE", nota="sem abdominal comum", em="nenhum"),
 X("inseto", "Semana um: inseto morto. Três séries de seis em cada lado.", semana=(1, "3 x 6 CADA")),
 X("prancha", "Semana dois: some a prancha. Três de vinte segundos.", semana=(2, "+ 3 x 20 s")),
 X("infra", "Semana três: some a elevação de pernas. Três de oito.", semana=(3, "+ 3 x 8")),
 X("toqueOmbro", "Semana quatro: some a prancha tocando o ombro. Três de dez.", semana=(4, "+ 3 x 10")),
 P("barriga", "Eu vou ficar forte! Aparecer já é outra história: depende de comida, sono e genética.", humor="feliz", top="FORTE, SIM!", sofa="folgado", balao="Eu gosto assim", bem="historia"),
 F("Salve o desafio! O corpo inteiro em trinta dias é o ebook Trinta Dias Contra o Sofá, no link da bio.", top="SALVE O DESAFIO")],
 "Você sabia que dá pra fortalecer o abdômen sem o abdominal tradicional? 🧱\n\nSemana 1: inseto morto, 3 x 6 cada\nSemana 2: + prancha, 3 x 20 segundos\nSemana 3: + elevação de pernas, 3 x 8\nSemana 4: + prancha tocando o ombro, 3 x 10\n\nDia sim, dia não. A lombar saiu do chão? Diminua o movimento.", "#desafio30dias #abdomen #core #treinoemcasa #prancha")

R("treino-da-serie", ("NO SOFÁ", "TREINE VENDO", "A SUA SÉRIE", "sentada", "coral"), [
 X("sentada", "Não vou mandar você desligar a série. Vou transformar ela em treino!", top="NÃO DESLIGUE", balao="Te amo, Nina", bem="desligar"),
 X("marcha", "Na abertura, marche até ela acabar.", top="NA ABERTURA", nota="marche", em="marche"),
 X("agachamento", "Alguém gritou? Cinco agachamentos.", top="ALGUÉM GRITOU?", num="5 x"),
 X("cadeirinha", "Cena de suspense? Cadeirinha na parede até ela terminar.", top="SUSPENSE?", nota="cadeirinha", em="cadeirinha"),
 X("ponte", "Beijo? Dez pontes. E, no fim do episódio, dez flexões no sofá.", top="BEIJO?", num="10 x", ex2="flexaoSofa", em2="flexoes"),
 N("Um episódio, um treino. O Sofazão nem desconfiou!", top="1 EPISÓDIO = 1 TREINO", gesto="vibra", sofa="susto", balao="Peraí...", bem="desconfiou"),
 F("Comente a série que você está vendo! E leve o ebook Trinta Dias Contra o Sofá, no link da bio.", top="QUAL É A SUA SÉRIE?")],
 "Você sabia que dá pra treinar sem perder o episódio? 📺\n\nAbertura: marcha\nAlguém gritou: 5 agachamentos\nSuspense: cadeirinha até a cena acabar\nBeijo: 10 pontes\nFim do episódio: 10 flexões no sofá\n\nQual série você está vendo? 👇", "#serie #treinoemcasa #desafio #sofa #diversao")

R("cinco-desculpas", ("QUAL É A SUA?", "5 DESCULPAS", "DO SOFÁ", "sentada", "azul"), [
 N("As cinco desculpas preferidas do sofá. A terceira é a sua, confesse!", top="5 DESCULPAS", gesto="cintura", sofa="folgado", balao="São todas minhas", bem="desculpas"),
 X("marcha", "Não tenho tempo! Cinco minutos de marcha você tem.", top="1. SEM TEMPO", num="5 MINUTOS"),
 X("remada", "Não tenho aparelho! Você tem uma mochila.", top="2. SEM APARELHO", nota="tem mochila", em="mochila"),
 X("sentarLevantar", "Estou cansado! Então faça só cinco. Se quiser parar depois, pode.", top="3. CANSADO", num="SÓ 5"),
 X("ponte", "Está calor! Ligue o ventilador e treine deitado.", top="4. CALOR", nota="ligue o ventilador", em="ventilador"),
 X("agachamento", "Segunda eu começo! Que tal agora? São dez agachamentos.", top="5. SEGUNDA...", num="10 x", sofa="derrotado", balao="Sem munição...", bem="agora"),
 F("Comente a sua desculpa! O ebook Trinta Dias Contra o Sofá responde uma por dia, no link da bio.", top="QUAL É A SUA?", balao="Todo dia?!")],
 "Você sabia que toda desculpa tem uma versão de 5 minutos? 😂\n\n1. Sem tempo: 5 minutos de marcha\n2. Sem aparelho: remada com mochila\n3. Cansado: só 5 vezes sentar e levantar\n4. Calor: ponte com o ventilador ligado\n5. Segunda eu começo: 10 agachamentos agora\n\nCansaço que não passa nem com descanso merece uma consulta.\n\nQual é a sua? 👇", "#desculpas #motivacao #treinoemcasa #humor #comecehoje")

R("cem-repeticoes", ("VOCÊ TERMINA?", "DESAFIO DAS", "100", "escalador", "coral"), [
 X("escalador", "Cem repetições. Cinco exercícios. Você termina?", top="100 REPETIÇÕES", num="VOCÊ TERMINA?"),
 X("agachamento", "Vinte agachamentos. Faltam oitenta!", top="FALTAM 80", num="20 x"),
 X("ponte", "Vinte pontes. Faltam sessenta!", top="FALTAM 60", num="20 x"),
 X("escalador", "Vinte escaladores, contando cada perna. Faltam quarenta!", top="FALTAM 40", num="20 x"),
 X("flexaoSofa", "Vinte flexões no sofá, em partes se precisar. Só mais vinte!", top="FALTAM 20", num="20 x", balao="Me deixa!", bem="partes"),
 X("panturrilha", "E vinte pontas do pé. Cem! Você conseguiu!", top="100!", num="20 x", marca="certo"),
 N("É iniciante? Faça a metade. Cinquenta também é número de campeão!", top="INICIANTE? FAÇA 50", gesto="vibra", sofa="derrotado", balao="Perdi de novo", bem="campeao"),
 F("Comente o seu tempo! E o próximo desafio é o ebook Trinta Dias Contra o Sofá, no link da bio.", top="QUANTO TEMPO LEVOU?")],
 "Você sabia que dividir em blocos deixa 100 repetições bem mais fácil? 💯\n\n20 agachamentos\n20 pontes\n20 escaladores\n20 flexões no sofá\n20 pontas do pé\n\nIniciante? Faça 10 de cada. Pare se perder a postura.\n\nQuanto tempo você levou? 👇", "#desafio #100repeticoes #treinoemcasa #corpotodo #exercicioemcasa")

R("qual-seu-nivel", ("TESTE RÁPIDO", "QUAL É O", "SEU NÍVEL?", "pranchaAlta", "petroleo"), [
 N("Sofá, tapete ou sala inteira: qual é o seu nível? Descubra em três testes!", top="QUAL É O SEU NÍVEL?", gesto="aponta", sofa="folgado", balao="Sofá, claro!", bem="nivel"),
 X("sentarLevantar", "Teste um: sentar e levantar por trinta segundos. Dez ou mais? Ganhou um ponto!", top="TESTE 1", num="10 OU MAIS", conta=False),
 X("flexaoSofa", "Teste dois: flexão no sofá. Cinco ou mais? Outro ponto!", top="TESTE 2", num="5 OU MAIS"),
 X("prancha", "Teste três: prancha. Vinte segundos sem o quadril cair? Mais um!", top="TESTE 3", num="20 SEGUNDOS"),
 L("Zero ou um ponto, nível sofá. Dois, nível tapete. Três, sala inteira!", "O SEU NÍVEL", ["0 ou 1 ponto: SOFÁ", "2 pontos: TAPETE", "3 pontos: SALA INTEIRA"], ["zero", "dois", "tres"]),
 N("É uma brincadeira pra saber por onde começar, não uma nota da sua saúde.", top="SÓ PRA COMEÇAR", gesto="cintura"),
 F("Comente o seu nível! No ebook Trinta Dias Contra o Sofá tem treino pros três, no link da bio.", top="COMENTE O SEU NÍVEL")],
 "Você sabia que começar no nível certo ajuda a não desistir? 🎯\n\n1. Sentar e levantar em 30 segundos: 10 ou mais = 1 ponto\n2. Flexão no sofá: 5 ou mais = 1 ponto\n3. Prancha: 20 segundos = 1 ponto\n\n0 ou 1: nível SOFÁ\n2: nível TAPETE\n3: nível SALA INTEIRA\n\nÉ uma brincadeira pra começar, não uma avaliação de saúde.\n\nQual é o seu? 👇", "#teste #nivel #treinoemcasa #iniciante #desafio")
