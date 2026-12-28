"""Lote 03: 5 reels por dia, de 29/12/2026 a 07/01/2027. A ordem é a data: 01-05 = 29/12 ... 46-50 = 07/01."""
from dsl import B, D, F, L, N, NU, P, R, X

# ---------------- 29/12 (terça)
R("pare-ponte-assim", ("PARE COM ISSO!", "PONTE ASSIM", "NÃO FUNCIONA", "ponteCurta", "coral"), [
 X("ponteCurta", "Pare de fazer a ponte assim! Desse jeito, o seu glúteo nem acorda.", top="PARE AGORA!", marca="erro", nota="o glúteo nem acorda", em="gluteo"),
 P("gluteo", "Eu fico aqui dormindo, e quem trabalha é a lombar. Depois ela reclama, com razão!", humor="sono", humor2="bravo", em2="lombar", top="GLÚTEO DORMINDO", balao="Zzz...", bem="dormindo"),
 D(("ponteCurta", "RÁPIDO E CURTO"), ("ponte", "ALTO E APERTADO"), "Erro um: subir só um pouquinho, com pressa. Suba até o corpo fazer uma linha reta.", "ERRO 1", "suba"),
 X("ponte", "Erro dois: empurrar com a ponta do pé. Empurre o chão com o calcanhar!", top="ERRO 2", nota="empurre com o calcanhar", em="empurre", marca="certo"),
 X("ponte", "Erro três: descer despencando. Segure dois segundos lá em cima e desça devagar.", top="ERRO 3", nota="segure 2 segundos", em="segure", marca="certo"),
 X("ponteUni", "Três séries de doze. Ficou fácil? Faça com uma perna só.", top="FAÇA ASSIM", num="3 x 12"),
 F("Mande pra quem faz ponte correndo! O plano está no ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE PRA ALGUÉM", balao="Correndo de mim?")],
 "Você sabia que a ponte feita com pressa quase não trabalha o glúteo? 🍑\n\n1. Subida curta: suba até o corpo ficar reto.\n2. Ponta do pé: empurre com o calcanhar.\n3. Descida solta: segure 2 segundos e desça devagar.\n\nComo fazer: 3 séries de 12, dia sim, dia não.", "#gluteo #pontedegluteo #treinoemcasa #errosnotreino #exercicioemcasa")

R("braco-firme-em-casa", ("SEM HALTER", "BRAÇO FRACO?", "FAÇA ISTO", "tricepsSofa", "petroleo"), [
 X("tricepsSofa", "Braço sem força? Faça isto em casa, com o que você já tem!", top="BRAÇO SEM FORÇA?", balao="Com o que tem?", bem="casa"),
 X("flexaoSofa", "Um: flexão com as mãos no sofá. Dez vezes, com o corpo reto.", top="1. FLEXÃO NO SOFÁ", num="10 x"),
 X("tricepsSofa", "Dois: tríceps no sofá. Oito vezes, com o bumbum perto do assento.", top="2. TRÍCEPS NO SOFÁ", num="8 x", nota="bumbum perto", em="bumbum"),
 X("rosca", "Três: rosca com garrafa. Doze vezes, descendo devagar.", top="3. ROSCA", num="12 x", nota="desça devagar", em="descendo"),
 X("desenvolver", "Quatro: empurre as garrafas pra cima. Dez vezes, sem dobrar as costas.", top="4. PRA CIMA", num="10 x"),
 L("Descanse um minuto e repita três vezes. Faça duas ou três vezes por semana.", "O PLANO", ["4 exercícios em sequência", "1 minuto de descanso", "3 voltas", "2 ou 3 vezes por semana"], ["descanse", "minuto", "repita", "duas"], sofa="susto"),
 F("Salve este treino! E o ebook Trinta Dias Contra o Sofá traz um plano pra cada dia, no link da bio.", balao="Contra mim?")],
 "Você sabia que o sofá e duas garrafas já montam um treino de braço? 💪\n\n1. Flexão no sofá: 10\n2. Tríceps no sofá: 8\n3. Rosca com garrafa: 12\n4. Garrafas pra cima: 10\n\nDescanse 1 minuto e faça 3 voltas, 2 ou 3 vezes por semana. Sofá encostado na parede! Doeu o ombro? Troque o tríceps por flexão na parede.", "#braco #triceps #treinoemcasa #semacademia #exercicioemcasa")

R("corpo-todo-em-pe", ("TREINE JUNTO", "CORPO TODO", "SEM DEITAR", "joelhoAlto", "azul"), [
 N("Levante agora e treine comigo! Corpo todo, em pé, sem tapete e sem aparelho.", top="TREINE COMIGO", gesto="oi", sofa="folgado", balao="Agora, agora?", bem="agora"),
 X("marcha", "Comece marchando. Suba o joelho e solte os braços.", top="1. MARCHA", num="30 SEGUNDOS"),
 X("agachamento", "Agora, agache. Pé inteiro no chão, peito aberto.", top="2. AGACHAMENTO", num="12 x", nota="pé inteiro no chão", em="pe"),
 X("afundoTras", "Passo pra trás e desce. Troque a perna a cada vez.", top="3. AFUNDO", num="8 CADA LADO"),
 X("lateral", "Abra os braços com as garrafas, até a altura do ombro.", top="4. BRAÇOS", num="12 x"),
 X("joelhoAlto", "E termine com joelho alto. Só mais um pouquinho, não para!", top="5. JOELHO ALTO", num="30 SEGUNDOS", sofa="bravo", balao="Para sim!", bem="nao"),
 F("Repita três vezes! E pra ter um treino por dia, pegue o ebook Trinta Dias Contra o Sofá, no link da bio.", top="REPITA 3 VEZES")],
 "Você sabia que dá pra treinar o corpo todo sem deitar no chão? 🏠🔥\n\n1. Marcha: 30 segundos\n2. Agachamento: 12\n3. Afundo pra trás: 8 de cada lado\n4. Elevação lateral com garrafas: 12\n5. Joelho alto: 30 segundos\n\nDescanse 1 minuto e repita 3 vezes.", "#treinoemcasa #corpotodo #semaparelho #treinorapido #exercicioemcasa")

R("barriga-pode-ser-postura", ("FAÇA O TESTE", "É BARRIGA", "OU POSTURA?", "@barriga:triste", "coral"), [
 N("A sua barriga pode parecer maior por causa da postura! Quer testar?", top="PODE SER POSTURA", gesto="aponta", sofa="folgado", balao="É rabanada", bem="testar"),
 X("naParede", "Encoste na parede: calcanhares, bumbum, costas e cabeça.", top="ENCOSTE NA PAREDE", nota="bumbum, costas e cabeça", em="bumbum"),
 X("naParede", "Coloque a mão atrás da lombar. Sobrou muito espaço? A sua bacia pode estar tombada pra frente.", top="SOBROU ESPAÇO?", nota="bacia pra frente", em="bacia"),
 P("barriga", "Aí eu sou empurrada pra fora, coitada de mim! E todo mundo põe a culpa na comida.", humor="triste", humor2="bravo", em2="todo", top="EU VOU PRA FRENTE", balao="Injustiça!", bem="culpa"),
 X("inseto", "Treine o abdômen com o inseto morto: lombar no chão, seis de cada lado.", top="1. INSETO MORTO", num="6 CADA LADO"),
 X("ponte", "E o glúteo, com a ponte: doze vezes, apertando lá em cima.", top="2. PONTE", num="12 x"),
 N("Esse teste é só uma pista, não um diagnóstico. Barriga inchada ou com dor? Procure um médico.", top="É SÓ UMA PISTA", gesto="cintura"),
 F("Mande pra alguém fazer o teste! O treino completo está no ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE O TESTE")],
 "Você sabia que a postura pode deixar a barriga mais pra frente? 🤔\n\nEncoste na parede e veja o espaço atrás da lombar. Se sobra muito, a bacia pode estar tombada. É só uma pista: não mede gordura e não é diagnóstico.\n\nComo treinar:\nInseto morto: 6 de cada lado\nPonte: 12\n3 séries, dia sim, dia não.\n\nInchaço ou dor que não passa? Procure um médico.", "#postura #abdomen #treinoemcasa #core #vocesabia")

R("escada-cansa", ("SEJA SINCERO", "SOBE ESCADA", "E JÁ CANSA?", "@pulmao:triste", "azul"), [
 P("pulmao", "Sobe um lance de escada e já chega assim? Oi, eu sou o seu pulmão!", humor="triste", top="JÁ CANSOU?", balao="Ufa, ufa!", bem="assim"),
 P("pulmao", "Calma, a culpa não é só minha. Perna fraca também faz a gente chegar sem ar.", humor="feliz", top="E A PERNA?", sofa="folgado", balao="Usa o elevador", bem="fraca"),
 NU("Num estudo, pessoas paradas subiram três lances de escada, três vezes ao dia, três dias por semana.", "Eles subiam", "3 LANCES", "3 vezes ao dia, 3 dias por semana", "Jenkins e colegas, 2019 (24 jovens sedentários)", "tres", ex="joelhoAlto"),
 NU("Em seis semanas, o fôlego melhorou. Foi pouco, mas com minutinhos por dia!", "Fôlego depois de 6 semanas", "MELHOROU", "um ganho modesto, com minutos por dia", "Jenkins e colegas, 2019", "folego", parte="coracao"),
 X("sentarLevantar", "Sem escada? Sente e levante do sofá por trinta segundos, no seu ritmo.", top="SEM ESCADA?", num="30 SEGUNDOS"),
 X("marcha", "Descanse um pouco e marche por mais trinta. Faça isso três vezes no dia.", top="E MARCHE", num="3x POR DIA"),
 N("Cansaço fora do comum, dor no peito ou tontura? Pare e procure um médico.", top="SINAL DE ALERTA", gesto="cintura"),
 F("Comente se você cansa na escada! E ganhe fôlego com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="VOCÊ CANSA? COMENTE")],
 "Você sabia que subir escada em pequenas doses já melhora o fôlego? 🫁\n\nNum estudo com 24 jovens sedentários, subir 3 lances, 3 vezes ao dia, 3 dias por semana, melhorou um pouco o condicionamento em 6 semanas.\n\nEm casa: 30 segundos de sentar e levantar + 30 de marcha, 3 vezes no dia.\n\nCansaço fora do comum, dor no peito ou tontura? Procure um médico.\n\nVocê cansa na escada? Conta aqui 👇", "#folego #escada #treinoemcasa #condicionamento #vocesabia")

# ---------------- 30/12 (quarta)
R("elefante-destrava", ("30 SEGUNDOS", "O ELEFANTE", "DESTRAVA VOCÊ", "elefante", "petroleo"), [
 X("elefante", "Este elefante solta a parte de trás do seu corpo. E parece brincadeira!", top="O ELEFANTE", nota="parece brincadeira", em="brincadeira"),
 X("sentada", "Muitas horas sentado, e a parte de trás da coxa fica dura feito tábua.", top="PERNA DE TÁBUA", balao="Mais um episódio", bem="horas"),
 X("elefante", "Mãos no chão, bumbum pro alto. Dobre um joelho e estique o outro.", top="COMO FAZER", nota="um dobra, outro estica", em="estique"),
 X("elefante", "Troque devagar, como um elefante andando. Dez de cada lado.", top="DEVAGAR", num="10 CADA LADO", sofa="susto", balao="Que tromba!", bem="andando"),
 X("elefante", "A mão não chega no chão? Apoie numa almofada firme ou no assento do sofá.", top="NÃO ALCANÇA?", nota="use um apoio", em="apoie", marca="certo"),
 N("Deve puxar, não doer. Subiu e ficou tonto? Levante mais devagar.", top="PUXA, NÃO DÓI", gesto="cintura"),
 F("Mande pra quem vive travado! E destrave de vez com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE PRO TRAVADO", balao="Eu gosto travado")],
 "Você sabia que dá pra soltar a parte de trás da coxa imitando um elefante? 🐘\n\nComo fazer:\nMãos no chão, bumbum pro alto.\nDobre um joelho e estique o outro, trocando devagar.\n10 de cada lado, 2 vezes.\n\nNão alcança o chão? Apoie as mãos numa almofada firme ou no sofá. Deve puxar, nunca doer. Levante devagar.", "#mobilidade #alongamento #treinoemcasa #flexibilidade #exercicioemcasa")

R("nunca-so-agachamento", ("NUNCA FAÇA SÓ", "AGACHAMENTO", "FALTA ISTO", "aviao", "coral"), [
 X("agachamento", "Nunca faça só agachamento! Metade da sua perna está sobrando.", top="SÓ AGACHAMENTO?", marca="erro", nota="falta metade", em="metade"),
 P("musculo", "Eu sou o músculo de trás da coxa. No agachamento, eu trabalho bem menos que a turma da frente.", humor="triste", top="E EU AQUI ATRÁS?", balao="Me esqueceram", bem="menos"),
 X("dobradica", "Pra me treinar, dobre o quadril: bumbum pra trás e costas retas, com uma mochila.", top="1. TERRA COM MOCHILA", num="10 x", nota="costas retas", em="costas"),
 X("ponte", "Depois, a ponte, com o calcanhar um pouco mais longe do corpo.", top="2. PONTE", num="12 x", nota="calcanhar mais longe", em="calcanhar"),
 X("aviao", "E o avião: uma perna sobe atrás enquanto o tronco desce. Seis de cada lado.", top="3. AVIÃO", num="6 CADA LADO", sofa="susto", balao="Vai cair!", bem="tronco"),
 N("Perna completa é frente e trás. Três séries de cada, duas vezes por semana.", top="FRENTE E TRÁS", gesto="forte"),
 F("Salve pro treino de perna! O plano pronto está no ebook Trinta Dias Contra o Sofá, no link da bio.")],
 "Você sabia que o agachamento trabalha bem mais a frente do que a parte de trás da coxa? 🦵\n\nComplete a sua perna:\n1. Terra com mochila: 10\n2. Ponte com o calcanhar mais longe: 12\n3. Avião: 6 de cada lado\n\n3 séries, 2 vezes por semana. Perdeu o equilíbrio no avião? Apoie a mão na parede.", "#pernas #posterior #agachamento #treinoemcasa #gluteos")

R("panturrilha-nao-muda", ("O ERRO É ESTE", "PANTURRILHA", "NÃO MUDA?", "@panturrilha:triste", "azul"), [
 X("panturrilhaCurta", "Faz mil repetições e a panturrilha não muda? Olha o que você está fazendo!", top="MIL E NADA?", marca="erro", nota="quicando", em="olha"),
 P("panturrilha", "Quando você quica, o tendão funciona como um elástico. E eu trabalho bem menos!", humor="triste", humor2="bravo", em2="trabalho", top="VIROU ELÁSTICO", balao="Boing, boing", bem="elastico"),
 D(("panturrilhaCurta", "QUICANDO"), ("panturrilha", "COM PAUSA"), "Pare de quicar. Suba até o alto, segure um segundo e desça em três.", "MUDE ISTO", "suba"),
 X("panturrilhaUni", "Faça com um pé de cada vez, com a mão na parede.", top="UM PÉ POR VEZ", nota="mão na parede", em="mao"),
 X("panturrilhaUni", "Comece com três séries de oito em cada perna. Parece pouco? Conte devagar!", top="CONTE DEVAGAR", num="3 x 8 CADA", ciclo=100),
 P("panturrilha", "Agora sim! Amanhã a gente conversa na escada.", humor="dor", humor2="feliz", em2="conversa", top="AGORA SIM", sofa="susto", balao="Coitada!", bem="escada"),
 F("Mande pra quem vive quicando! E treine com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE PRA ELE")],
 "Você sabia que quicar na ponta do pé tira trabalho da panturrilha? 🦵\n\nO tendão devolve energia, como um elástico, e o músculo se esforça menos.\n\nComo fazer:\nUm pé por vez, mão na parede.\nSuba, segure 1 segundo e desça em 3.\n3 séries de 8 em cada perna, 3 vezes por semana.", "#panturrilha #errosnotreino #treinoemcasa #pernas #vocesabia")

R("so-caminha", ("SÓ CAMINHA?", "ESTÁ FALTANDO", "ISTO AQUI", "caminhar", "coral"), [
 X("caminhar", "Você só caminha? Muito bem! Mas está faltando a outra metade.", top="SÓ CAMINHA?", nota="falta a outra metade", em="faltando"),
 NU("A Organização Mundial da Saúde recomenda também fortalecer os músculos, dois dias por semana ou mais.", "Além da caminhada, a OMS pede", "2 DIAS", "de força por semana, ou mais", "Organização Mundial da Saúde, 2020", "dois", parte="musculo"),
 P("osso", "Músculo e osso gostam de desafio. A caminhada ajuda, só que a força completa!", humor="feliz", top="FORÇA COMPLETA", balao="Me desafia!", bem="desafio"),
 X("agachamento", "Então, antes de sair, faça dez agachamentos.", top="ANTES DE SAIR", num="10 x"),
 X("flexaoParede", "Dez flexões na parede.", top="NA PAREDE", num="10 x"),
 X("ponte", "E doze pontes. Duas voltas levam uns cinco minutos.", top="E PONTE", num="12 x", nota="2 voltas", em="duas"),
 N("Depois, vá caminhar feliz. Um não substitui o outro: eles são um casal!", top="FORÇA + CAMINHADA", gesto="vibra", sofa="bravo", balao="E eu, solteiro?", bem="casal"),
 F("Mande pra quem só caminha! O treino de força está no ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE PRA QUEM ANDA")],
 "Você sabia que a OMS recomenda treino de força além da caminhada? 🚶💪\n\nSão 150 minutos ou mais de atividade moderada por semana e força em 2 dias ou mais.\n\nAntes de sair pra caminhar:\n10 agachamentos\n10 flexões na parede\n12 pontes\n2 voltas, uns 5 minutos.", "#caminhada #treinodeforca #treinoemcasa #saude #oms")

R("teste-do-chao", ("VOCÊ CONSEGUE?", "O TESTE", "DO CHÃO", "agachaSegura", "azul"), [
 N("Você consegue sentar no chão e levantar sem usar as mãos? Faça o teste com cuidado!", top="SEM USAR AS MÃOS", gesto="aponta", sofa="folgado", balao="Eu nem desço", bem="levantar"),
 L("Comece com dez pontos. Cada mão, braço ou joelho que apoiar tira um ponto.", "CONTE OS PONTOS", ["Comece com 10 pontos", "Apoiou a mão ou o joelho: menos 1", "Desequilibrou: menos meio ponto"], ["dez", "mao", "ponto"]),
 NU("Pesquisadores fizeram isso com mais de quatro mil pessoas, de quarenta e seis a setenta e cinco anos.", "Fizeram o teste", "4.282", "pessoas de 46 a 75 anos", "Araújo e colegas, European Journal of Preventive Cardiology, 2025", "quatro", ex="caminhar"),
 NU("Quem tinha nota alta morreu menos nos doze anos seguintes. É uma ligação, não uma sentença!", "Nota alta foi ligada a", "MENOS MORTES", "em 12 anos. Não prova causa", "Araújo e colegas, 2025", "nota", parte="coracao"),
 X("sentarLevantar", "A nota foi baixa? Ela melhora! Treine sentar e levantar do sofá, dez vezes.", top="DÁ PRA MELHORAR", num="10 x"),
 X("equilibrio", "E fique num pé só, trinta segundos de cada lado, perto da parede.", top="E EQUILÍBRIO", num="30 s CADA"),
 N("Tem dor no joelho, no quadril ou medo de cair? Não faça sozinho.", top="NÃO FAÇA SOZINHO", gesto="cintura"),
 F("Comente a sua nota! E suba ela com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="QUAL FOI A SUA NOTA?", balao="Eu tirei zero")],
 "Você sabia que sentar e levantar do chão é um teste usado em pesquisa? 🧎\n\nComece com 10 pontos: cada apoio de mão, braço ou joelho tira 1, e cada desequilíbrio tira meio.\n\nNum estudo com 4.282 pessoas de 46 a 75 anos, notas altas foram ligadas a menos mortes em 12 anos. Não é sentença: força e equilíbrio melhoram com treino.\n\nTem dor ou medo de cair? Não faça sozinho.\n\nQual foi a sua nota? 👇", "#teste #equilibrio #longevidade #treinoemcasa #saude")

# ---------------- 31/12 (quinta)
R("ultimo-treino-do-ano", ("31 DE DEZEMBRO", "O ÚLTIMO", "TREINO DO ANO", "polichinelo", "coral"), [
 N("É o último treino do ano! São seis minutos, e você entra na virada de cabeça erguida.", top="ÚLTIMO DO ANO", gesto="vibra", sofa="folgado", balao="Ano que vem...", bem="virada", festa=True),
 X("polichinelo", "Um minuto de polichinelo. Sem pulo? Abra uma perna de cada vez.", top="MINUTO 1", nota="ou sem pulo", em="sem"),
 X("agachamento", "Um minuto de agachamento, no seu ritmo.", top="MINUTO 2", nota="no seu ritmo", em="ritmo"),
 X("flexaoSofa", "Um minuto de flexão no sofá. Ele também merece se despedir!", top="MINUTO 3", balao="Snif...", bem="despedir"),
 X("escalador", "Um minuto de escalador, com o bumbum baixo.", top="MINUTO 4", nota="bumbum baixo", em="bumbum"),
 X("ponte", "Um de ponte, e um de prancha, parando quando precisar.", top="MINUTOS 5 E 6", ex2="prancha", em2="prancha"),
 F("Feliz Ano-Novo! E dia primeiro tem o ebook Trinta Dias Contra o Sofá, esperando no link da bio.", top="FELIZ ANO-NOVO!", balao="Feliz pra quem?", festa=True)],
 "Você sabia que 6 minutos já contam como treino? 🎆\n\nO último do ano:\n1. Polichinelo\n2. Agachamento\n3. Flexão no sofá\n4. Escalador\n5. Ponte\n6. Prancha, com pausas\n\n1 minuto de cada. Terminou? Comenta FEITO e feliz Ano-Novo! 🥂", "#anonovo #reveillon #treinoemcasa #treinorapido #ultimotreinodoano")

R("promessa-que-dura", ("PROMESSA DE 2027", "ESTA NÃO", "DURA NADA", "@cerebro:bravo", "petroleo"), [
 P("cerebro", "Sua promessa de Ano-Novo já nasceu errada. Quem avisa é o seu cérebro!", humor="bravo", top="PROMESSA ERRADA", balao="Eu avisei!", bem="avisa"),
 P("cerebro", "Vou treinar todo dia, uma hora! Eu escuto isso e já procuro uma desculpa.", humor="sono", top="1 HORA TODO DIA?", sofa="folgado", balao="Tenho várias!", bem="desculpa"),
 D(("sentada", "ENTRAR EM FORMA"), ("sentarLevantar", "10 DEPOIS DO CAFÉ"), "Troque a promessa grande por uma ação pequena, com hora e lugar marcados.", "TROQUE A PROMESSA", "acao"),
 X("sentarLevantar", "Depois do café, vou levantar do sofá dez vezes. Pronto, isso eu aceito!", top="DEPOIS DO CAFÉ", num="10 x"),
 L("Escreva agora: o que vou fazer, a que horas e em que lugar da casa.", "ESCREVA AGORA", ["O que vou fazer", "A que horas", "Em que lugar"], ["fazer", "horas", "lugar"]),
 N("Falhou um dia? Não recomece na segunda. Continue amanhã!", top="FALHOU? CONTINUE", gesto="forte", sofa="derrotado", balao="Lá se vai...", bem="continue"),
 F("Comente a sua promessa pequena! O passo a passo está no ebook Trinta Dias Contra o Sofá, no link da bio.", top="QUAL É A SUA?")],
 "Você sabia que promessa com hora e lugar é mais fácil de cumprir? 📝\n\nEm vez de \"vou entrar em forma\", escreva:\nO quê: 10 vezes sentar e levantar\nQuando: depois do café\nOnde: na sala\n\nFalhou um dia? Continue no outro.\n\nEscreve a sua promessa pequena aqui 👇", "#anonovo #habito #treinoemcasa #motivacao #metas")

R("abdomen-quatro", ("SEM APARELHO", "ABDÔMEN", "EM 4 PASSOS", "tesoura", "azul"), [
 X("tesoura", "Quatro exercícios de abdômen, no tapete da sala. Bora queimar?", top="ABDÔMEN EM CASA", nota="4 exercícios", em="quatro"),
 X("inseto", "Um: inseto morto. Desça o braço e a perna contrária, com a lombar no chão.", top="1. INSETO MORTO", num="8 CADA LADO"),
 X("bicicleta", "Dois: bicicleta, sem pressa e sem puxar o pescoço.", top="2. BICICLETA", num="10 CADA LADO", nota="não puxe o pescoço", em="puxar"),
 X("tesoura", "Três: tesoura. Pernas esticadas, trocando no ar por vinte segundos.", top="3. TESOURA", num="20 SEGUNDOS"),
 X("prancha", "Quatro: prancha. Vinte segundos, respirando.", top="4. PRANCHA", crono=True),
 P("barriga", "A lombar saiu do chão? Suba mais as pernas. Quem tem que trabalhar sou eu!", humor="bravo", humor2="feliz", em2="quem", top="LOMBAR SUBIU?", balao="Sou eu!", bem="eu"),
 F("Repita três vezes e salve! O plano do corpo todo é o ebook Trinta Dias Contra o Sofá, no link da bio.", top="REPITA 3 VEZES")],
 "Você sabia que a lombar descolando do chão é sinal de que o abdômen cansou? 🔥\n\n1. Inseto morto: 8 de cada lado\n2. Bicicleta: 10 de cada lado\n3. Tesoura: 20 segundos\n4. Prancha: 20 segundos\n\n3 voltas, 3 vezes por semana. Descolou a lombar? Suba mais as pernas.", "#abdomen #core #treinoemcasa #abdominal #semaparelho")

R("flexao-em-degraus", ("NÃO SAI NENHUMA?", "FLEXÃO EM", "4 DEGRAUS", "flexaoJoelho", "coral"), [
 X("flexaoCabeca", "Não sai nenhuma flexão? É que você começou pelo último degrau!", top="NÃO SAI NENHUMA?", marca="erro", nota="é o último degrau", em="ultimo"),
 X("flexaoParede", "Degrau um: na parede. Chegou a três séries de doze? Suba!", top="DEGRAU 1: PAREDE", num="3 x 12"),
 X("flexaoSofa", "Degrau dois: mãos no sofá. Quanto mais baixo o apoio, mais pesado fica.", top="DEGRAU 2: SOFÁ", num="3 x 10", balao="Sou um degrau?", bem="apoio"),
 X("flexaoJoelho", "Degrau três: joelhos no chão, com o corpo reto do joelho até a cabeça.", top="DEGRAU 3: JOELHOS", num="3 x 8", nota="corpo reto", em="reto"),
 X("flexao", "Degrau quatro: a flexão completa. Uma já é vitória!", top="DEGRAU 4: COMPLETA", num="1 JÁ VALE"),
 N("Treine três vezes por semana e só suba quando ficar fácil. Sem pular degrau!", top="SEM PULAR DEGRAU", gesto="forte", sofa="susto", balao="Ela vai longe", bem="pular"),
 F("Em qual degrau você está? Comente! E suba todos com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="QUAL É O SEU DEGRAU?")],
 "Você sabia que quanto mais alto o apoio das mãos, mais leve fica a flexão? 🪜\n\nDegrau 1: parede, 3 x 12\nDegrau 2: sofá, 3 x 10\nDegrau 3: joelhos no chão, 3 x 8\nDegrau 4: completa\n\nSó suba quando ficar fácil. 3 vezes por semana.\n\nEm qual degrau você está? 👇", "#flexao #iniciante #treinoemcasa #peito #progressao")

R("cinco-antes-da-virada", ("ANTES DA VIRADA", "5 MINUTOS", "SEM SUAR MUITO", "marcha", "petroleo"), [
 N("Vai passar horas em pé na festa? Prepare as pernas em cinco minutos!", top="HOJE TEM FESTA", gesto="oi", sofa="folgado", balao="Eu espero aqui", bem="festa", festa=True),
 X("marcha", "Primeiro, marche por um minuto, pra acordar o corpo.", top="1. MARCHE", num="1 MINUTO"),
 X("panturrilha", "Suba na ponta do pé quinze vezes. Quem usa salto vai agradecer!", top="2. PONTA DO PÉ", num="15 x"),
 X("flexorQuadril", "Alongue a frente do quadril, vinte segundos de cada lado.", top="3. QUADRIL", num="20 s CADA"),
 X("equilibrio", "E fique num pé só, vinte segundos em cada perna, perto da parede.", top="4. EQUILÍBRIO", num="20 s CADA", nota="perto da parede", em="parede"),
 N("Na festa, beba água, sente um pouco e dance bastante. Dançar também é movimento!", top="DANCE BASTANTE", gesto="vibra", sofa="derrotado", balao="Me trocaram...", bem="dance", festa=True),
 F("Boa virada! E o seu plano de janeiro é o ebook Trinta Dias Contra o Sofá, no link da bio.", top="BOA VIRADA!", festa=True)],
 "Você sabia que dançar também conta como atividade física? 💃\n\nAntes da festa, em 5 minutos:\n1. Marcha: 1 minuto\n2. Ponta do pé: 15\n3. Alongar o quadril: 20 segundos de cada lado\n4. Um pé só: 20 segundos cada\n\nBoa virada! 🥂", "#reveillon #anonovo #treinoemcasa #mobilidade #festa")

# ---------------- 01/01 (sexta)
R("dia-um", ("1º DE JANEIRO", "DIA 1", "É HOJE", "sentarLevantar", "coral"), [
 N("Dia um! O treino de hoje é tão fácil que nem a ressaca serve de desculpa.", top="DIA 1", gesto="oi", sofa="folgado", balao="Hoje é feriado!", bem="desculpa"),
 X("sentarLevantar", "Sente e levante do sofá cinco vezes. Só cinco!", top="SÓ 5 VEZES", num="5 x"),
 X("flexaoParede", "Cinco flexões na parede.", top="NA PAREDE", num="5 x"),
 X("marcha", "E um minuto de marcha, olhando pra janela.", top="E MARCHA", num="1 MINUTO"),
 P("cerebro", "Acabou? Ué, foi fácil! Amanhã eu deixo você fazer de novo.", humor="feliz", top="ENGANAMOS O CÉREBRO", sofa="susto", balao="Cérebro, não!", bem="amanha"),
 N("É assim que se começa: pequeno, hoje, e sem esperar segunda-feira.", top="PEQUENO E HOJE", gesto="forte"),
 F("Comente dia um! Os próximos vinte e nove estão no ebook Trinta Dias Contra o Sofá, no link da bio.", top="COMENTE: DIA 1", balao="Vinte e nove?!")],
 "Você sabia que começar pequeno ajuda a não desistir? 📅\n\nTreino do dia 1:\n5 vezes sentar e levantar do sofá\n5 flexões na parede\n1 minuto de marcha\n\nSó isso. Amanhã tem mais!\n\nFez? Comenta DIA 1 👇", "#diaum #anonovo #treinoemcasa #comecehoje #iniciante")

R("dia-seguinte-da-festa", ("DIA SEGUINTE", "DORMIU POUCO?", "FAÇA SÓ ISTO", "crianca", "petroleo"), [
 X("deitada", "Dormiu às cinco da manhã? Hoje não é dia de treino pesado.", top="DORMIU POUCO?", nota="nada de peso hoje", em="pesado"),
 P("coracao", "Pouco sono e bebida me deixam cansado. Hoje, pegue leve comigo!", humor="sono", top="PEGUE LEVE", balao="Por favor!", bem="leve"),
 L("Primeiro: água, comida de verdade e, se der, uma soneca.", "PRIMEIRO", ["Água", "Comida de verdade", "Uma soneca"], ["agua", "comida", "soneca"], sofa="folgado"),
 X("caminhar", "Depois, caminhe dez minutos, devagar, de preferência na sombra.", top="CAMINHE DEVAGAR", num="10 MINUTOS"),
 X("crianca", "E solte as costas: um minuto na postura da criança, respirando fundo.", top="SOLTE AS COSTAS", num="1 MINUTO"),
 N("Está com tontura, enjoo ou coração disparado? Descanse, e procure ajuda se não passar.", top="PASSOU MAL?", gesto="cintura"),
 F("Mande pra quem virou a noite! Amanhã começa o ebook Trinta Dias Contra o Sofá, no link da bio.", top="MANDE PRA TURMA", balao="Amanhã, né?")],
 "Você sabia que descansar também faz parte do treino? 😴\n\nDepois de uma noite curta:\n1. Água e comida de verdade\n2. Uma soneca, se der\n3. Caminhada leve de 10 minutos\n4. Postura da criança por 1 minuto\n\nTreino forte fica pra amanhã. Passou mal e não melhora? Procure atendimento.", "#anonovo #descanso #treinoemcasa #recuperacao #bemestar")

R("desafio-de-janeiro", ("SALVE ISTO", "DESAFIO", "DE JANEIRO", "agachamento", "azul"), [
 N("Desafio de janeiro! Quatro semanas, três dias por semana. Salve antes de esquecer!", top="DESAFIO DE JANEIRO", gesto="aponta", sofa="susto", balao="Janeiro inteiro?", bem="semanas"),
 X("sentarLevantar", "Semana um: sentar e levantar, flexão na parede e ponte. Oito de cada, duas voltas.", semana=(1, "8 DE CADA")),
 X("agachamento", "Semana dois: agachamento, flexão no sofá e ponte. Dez de cada, duas voltas.", semana=(2, "10 DE CADA")),
 X("afundoTras", "Semana três: some o afundo pra trás e faça três voltas.", semana=(3, "3 VOLTAS")),
 X("prancha", "Semana quatro: some a prancha, vinte segundos. Olha você, treinando o corpo todo!", semana=(4, "+ PRANCHA")),
 N("Segunda, quarta e sexta. Nos outros dias, caminhe ou descanse.", top="SEG, QUA E SEX", gesto="forte", sofa="folgado", balao="Descanso é comigo", bem="descanse"),
 F("Marque quem vai com você! E o dia a dia completo é o ebook Trinta Dias Contra o Sofá, no link da bio.", top="MARQUE A DUPLA")],
 "Você sabia que 3 treinos por semana já são um ótimo começo? 📆\n\nSemana 1: sentar e levantar, flexão na parede e ponte, 8 de cada, 2 voltas\nSemana 2: agachamento, flexão no sofá e ponte, 10 de cada, 2 voltas\nSemana 3: some o afundo pra trás, 3 voltas\nSemana 4: some prancha de 20 segundos, 3 voltas\n\nMarca quem vai com você 👇", "#desafio30dias #janeiro #treinoemcasa #iniciante #planodetreino")

R("uma-vez-por-semana", ("FATO COM ESTUDO", "SÓ 1 VEZ", "POR SEMANA?", "@musculo:feliz", "petroleo"), [
 N("Treinar só uma vez por semana serve pra alguma coisa? A resposta vai te animar!", top="SÓ 1 VEZ SERVE?", gesto="cintura", sofa="folgado", balao="Zero também serve", bem="serve"),
 NU("Uma revisão concluiu que, pra iniciante, uma sessão de força por semana já traz ganho nas primeiras doze semanas.", "Pra iniciante, já traz ganho", "1x POR SEMANA", "nas primeiras 12 semanas", "Behm e colegas, 2024, revisão", "uma", parte="musculo"),
 P("musculo", "Eu prefiro duas ou três! Mas uma é muito melhor do que nenhuma.", humor="feliz", top="1 É MELHOR QUE 0", balao="Eu aceito!", bem="melhor"),
 X("agachamento", "Então escolha um dia. Faça agachamento, dez vezes.", top="1. AGACHAMENTO", num="10 x"),
 X("remada", "Remada com mochila, dez vezes. E flexão no sofá, oito.", top="2. PUXAR E EMPURRAR", num="10 + 8", ex2="flexaoSofa", em2="flexao"),
 X("ponte", "E ponte, doze. Duas voltas, e a semana já não passou em branco!", top="3. PONTE", num="12 x", nota="2 voltas", em="duas"),
 F("Mande pra quem diz que não tem tempo! O ebook Trinta Dias Contra o Sofá está no link da bio.", top="MANDE PRO SEM TEMPO")],
 "Você sabia que, pra iniciante, 1 treino de força por semana já traz ganho? 🙌\n\nÉ o que concluiu uma revisão de 2024 sobre as primeiras 12 semanas. Depois, o corpo pede mais: a OMS recomenda 2 dias ou mais.\n\nTreino único da semana, 2 voltas:\nAgachamento: 10\nRemada com mochila: 10\nFlexão no sofá: 8\nPonte: 12", "#semtempo #treinodeforca #treinoemcasa #iniciante #vocesabia")

R("cardio-sem-pulo", ("SEM IMPACTO", "CARDIO", "SEM PULAR", "burpee", "coral"), [
 X("burpee", "Cardio forte, sem nenhum pulo. O vizinho de baixo mandou agradecer!", top="CARDIO SEM PULO", sofa="bravo", balao="E o meu cochilo?", bem="vizinho"),
 X("joelhoAlto", "Trinta segundos de joelho alto, pisando leve.", top="1. JOELHO ALTO", num="30 SEGUNDOS"),
 X("burpee", "Trinta de burpee sem pulo: agache, ande até a prancha e volte.", top="2. BURPEE SEM PULO", num="30 SEGUNDOS"),
 X("escalador", "Trinta de escalador, mais devagar se precisar.", top="3. ESCALADOR", num="30 SEGUNDOS"),
 X("agachamento", "E trinta de agachamento. Respire! Descanse um minuto e volte.", top="4. AGACHAMENTO", num="30 SEGUNDOS", nota="descanse 1 minuto", em="descanse"),
 P("coracao", "Quatro voltas, e eu fico feliz! O certo é ofegar, mas ainda conseguir falar.", humor="feliz", top="4 VOLTAS", balao="Tum, tum!", bem="feliz"),
 F("Salve pro próximo treino! E tem um mês inteiro no ebook Trinta Dias Contra o Sofá, no link da bio.")],
 "Você sabia que dá pra acelerar o coração sem pular? ❤️\n\n30 segundos de cada:\n1. Joelho alto, pisando leve\n2. Burpee sem pulo\n3. Escalador\n4. Agachamento\n\nDescanse 1 minuto e faça até 4 voltas. Tem problema no coração ou pressão alta? Fale com seu médico antes.", "#cardio #semimpacto #treinoemcasa #burpee #treinorapido")

# ---------------- 02/01 (sábado)
R("treino-na-cadeira", ("PRA MÃE E PRO PAI", "TREINO", "SENTADO", "sentadaMarcha", "azul"), [
 X("sentadaMarcha", "Este treino é sentado! Mande agora pro seu pai, pra sua mãe ou pros seus avós.", top="TREINO SENTADO", balao="Gostei!", bem="sentado"),
 X("sentadaMarcha", "Um: marche sentado, com as costas retas. Vinte passos.", top="1. MARCHA", num="20 PASSOS"),
 X("sentadaEstica", "Dois: estique uma perna, segure dois segundos e troque. Oito de cada lado.", top="2. ESTIQUE A PERNA", num="8 CADA LADO", nota="segure 2 segundos", em="segure"),
 X("sentarLevantar", "Três: levante e sente devagar, usando as mãos se precisar. Cinco vezes.", top="3. LEVANTE E SENTE", num="5 x"),
 X("panturrilha", "Quatro: em pé, segurando num apoio firme, suba na ponta do pé. Dez vezes.", top="4. PONTA DO PÉ", num="10 x", nota="segure num apoio", em="segurando"),
 N("Use uma cadeira firme, encostada na parede. Doença ou tontura? Converse com o médico antes.", top="CADEIRA FIRME", gesto="cintura"),
 F("Mande pra quem você ama! E o ebook Trinta Dias Contra o Sofá tem versões mais fáceis, no link da bio.", top="MANDE PRA QUEM AMA")],
 "Você sabia que dá pra começar a treinar sem sair da cadeira? 🪑❤️\n\n1. Marcha sentada: 20 passos\n2. Esticar a perna: 8 de cada lado\n3. Levantar e sentar: 5\n4. Ponta do pé, com apoio: 10\n\nCadeira firme, encostada na parede, e alguém por perto se houver risco de queda. Tem alguma doença? Fale com o médico antes.", "#terceiraidade #treinosentado #treinoemcasa #idosos #saude")

R("cinco-pra-soltar", ("ANTES DO TREINO", "SOLTE O CORPO", "EM 3 MINUTOS", "elefante", "coral"), [
 X("errTronco", "Você treina com o corpo duro assim? Solte tudo em três minutos!", top="CORPO DURO?", marca="erro", sofa="folgado", balao="Eu sou macio", bem="duro"),
 X("marcha", "Um: marche, subindo cada vez mais o joelho.", top="1. MARCHA", num="40 SEGUNDOS"),
 X("elefante", "Dois: elefante. Mãos no chão, trocando os joelhos.", top="2. ELEFANTE", num="8 CADA LADO"),
 X("flexorQuadril", "Três: um joelho no chão e o quadril pra frente, devagar.", top="3. QUADRIL", num="6 CADA LADO"),
 X("passaro", "Quatro: quatro apoios, esticando braço e perna contrários.", top="4. QUATRO APOIOS", num="6 CADA LADO"),
 X("agachamento", "Cinco: agache leve, cinco vezes. Pronto, agora pode treinar!", top="5. AGACHAMENTO LEVE", num="5 x", marca="certo"),
 F("Salve pra usar antes de todo treino! E o treino está no ebook Trinta Dias Contra o Sofá, no link da bio.", top="SALVE O AQUECIMENTO")],
 "Você sabia que aquecer com movimento prepara melhor do que ficar parado esticando? 🔥\n\n1. Marcha: 40 segundos\n2. Elefante: 8 de cada lado\n3. Quadril pra frente: 6 de cada lado\n4. Quatro apoios: 6 de cada lado\n5. Agachamento leve: 5\n\nUns 3 minutos e está pronto.", "#aquecimento #mobilidade #treinoemcasa #antesdotreino #exercicioemcasa")

R("ponte-30-dias", ("DESAFIO 30 DIAS", "PONTE", "TODO MUNDO FAZ", "ponte", "petroleo"), [
 X("ponte", "Um exercício, deitado, por trinta dias. Seu bumbum vai notar!", top="DESAFIO DA PONTE", conta=True),
 P("gluteo", "Finalmente se lembraram de mim! Já estava virando almofada.", humor="feliz", top="ATÉ QUE ENFIM", sofa="bravo", balao="Minha almofada!", bem="almofada"),
 X("ponte", "Semana um: três séries de dez, apertando lá em cima.", semana=(1, "3 x 10")),
 X("ponte", "Semana dois: três de quinze, segurando dois segundos.", semana=(2, "3 x 15")),
 X("ponteUni", "Semana três: uma perna só, três de seis em cada lado.", semana=(3, "3 x 6 CADA")),
 X("ponteUni", "Semana quatro: três de dez em cada lado. Você chegou!", semana=(4, "3 x 10 CADA")),
 N("Faça dia sim, dia não. Sentiu na lombar? Suba menos e aperte o abdômen.", top="DIA SIM, DIA NÃO", gesto="aponta"),
 F("Salve e comece hoje! Pro corpo todo, tem o ebook Trinta Dias Contra o Sofá, no link da bio.", top="SALVE O DESAFIO")],
 "Você sabia que a ponte treina glúteo e parte de trás da coxa sem sobrecarregar o joelho? 🍑\n\nSemana 1: 3 x 10\nSemana 2: 3 x 15, segurando 2 segundos\nSemana 3: uma perna, 3 x 6 cada\nSemana 4: uma perna, 3 x 10 cada\n\nDia sim, dia não. Sentiu a lombar? Suba menos e aperte o abdômen.", "#desafio30dias #gluteo #pontedegluteo #treinoemcasa #bumbum")

R("acordou-travado", ("AO ACORDAR", "ACORDOU", "TRAVADO?", "@coluna:sono", "azul"), [
 P("coluna", "Acordou travado, andando feito um robô? Bom dia, eu sou a sua coluna!", humor="sono", top="BOM DIA, COLUNA", balao="Cof, cof!", bem="dia"),
 P("coluna", "Fiquei horas parada, na mesma posição. Preciso de uns minutinhos pra pegar no tranco.", humor="triste", humor2="feliz", em2="minutinhos", top="ME DÊ 2 MINUTOS"),
 X("crianca", "Primeiro, postura da criança: sente nos calcanhares e estique os braços.", top="1. CRIANÇA", num="40 SEGUNDOS"),
 X("passaro", "Depois, quatro apoios, bem devagar. Cinco de cada lado.", top="2. QUATRO APOIOS", num="5 CADA LADO"),
 X("ponte", "E pontes pequenas, oito vezes, sem forçar.", top="3. PONTE LEVE", num="8 x"),
 P("coluna", "Dor forte, formigamento, fraqueza na perna ou rigidez que dura muito? Procure um médico.", humor="dor", top="SINAIS DE ALERTA"),
 F("Salve pra amanhã cedo! E o plano do dia está no ebook Trinta Dias Contra o Sofá, no link da bio.", top="SALVE PRA AMANHÃ", balao="Cama, me defende")],
 "Você sabia que a rigidez ao acordar costuma melhorar com movimento leve? 🌅\n\n1. Postura da criança: 40 segundos\n2. Quatro apoios: 5 de cada lado\n3. Ponte leve: 8\n\nSem pressa e sem dor. Dor forte, formigamento, fraqueza na perna ou rigidez que dura muito pedem médico.", "#coluna #mobilidade #treinoemcasa #bomdia #costas")

R("desafio-de-casal", ("QUEM GANHA?", "DESAFIO", "DE CASAL", "equilibrio", "coral"), [
 N("Chame o seu amor! Três desafios, e quem perder lava a louça.", top="DESAFIO DE CASAL", gesto="aponta", sofa="folgado", balao="Eu fico de juiz", bem="amor"),
 X("cadeirinha", "Desafio um: cadeirinha na parede. Quem levantar primeiro, perde.", top="1. CADEIRINHA", crono=True),
 X("equilibrio", "Desafio dois: num pé só. Vale fazer careta, não vale empurrar!", top="2. UM PÉ SÓ", nota="não vale empurrar", em="empurrar"),
 X("sentarLevantar", "Desafio três: quem senta e levanta mais vezes em trinta segundos.", top="3. SENTA E LEVANTA", conta=True, ciclo=40, balao="Ai, ai, ai!", bem="mais"),
 N("Empatou? Os dois lavam a louça. Ganharam um treino, e nem perceberam!", top="EMPATOU?", gesto="vibra", sofa="susto", balao="Era treino?!", bem="treino"),
 F("Marque o seu amor! E treinem juntos com o ebook Trinta Dias Contra o Sofá, no link da bio.", top="MARQUE O SEU AMOR")],
 "Você sabia que treinar acompanhado deixa tudo mais divertido? 💑\n\n3 desafios:\n1. Cadeirinha na parede: quem aguenta mais\n2. Um pé só: quem fica mais tempo\n3. Sentar e levantar: quem faz mais em 30 segundos\n\nQuem perder lava a louça! 🍽️\n\nMarca o seu amor 👇", "#casal #desafio #treinoemcasa #casalfitness #cadeirinha")
