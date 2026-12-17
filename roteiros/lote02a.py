from dsl import B, D, F, L, N, NU, P, R, X

R("circuito-ano-novo", ("ATÉ O ANO-NOVO", "10 MINUTOS", "4 EXERCÍCIOS", "agachamento", "coral"), [
 N("Faltam poucos dias pro Ano-Novo. Dá tempo de começar hoje!", top="FALTAM POUCOS DIAS", gesto="aponta", sofa="folgado", balao="Deixa pra janeiro...", bem="tempo"),
 X("marcha", "São quatro exercícios, dez minutos e nenhum aparelho.", top="4 EXERCÍCIOS", num="10 MINUTOS"),
 X("agachamento", "Primeiro, agachamento. Doze repetições, com o calcanhar no chão.", top="1. AGACHAMENTO", num="12 x", nota="calcanhar no chão", em="calcanhar"),
 X("flexaoSofa", "Segundo, flexão com as mãos no sofá. Dez repetições, corpo reto.", top="2. FLEXÃO NO SOFÁ", num="10 x", balao="De novo eu?", bem="sofa"),
 X("ponte", "Terceiro, ponte de glúteo. Quinze repetições, apertando lá em cima.", top="3. PONTE DE GLÚTEO", num="15 x", nota="aperta lá em cima", em="apertando"),
 X("prancha", "E quarto, prancha. Vinte segundos, respirando normalmente.", top="4. PRANCHA", crono=True),
 L("Descanse um minuto e repita tudo três vezes. Faça dia sim, dia não, até a virada.", "O PLANO", ["4 exercícios em sequência", "1 minuto de descanso", "Repita 3 vezes", "Dia sim, dia não"], ["descanse", "minuto", "repita", "faca"], sofa="susto"),
 F("Salve pra não perder e siga a Treino na Sala. No Ano-Novo, você já vai estar no ritmo!", em="salve", bem="siga", balao="E agora?")],
 "Você sabia que dá pra treinar o corpo todo em 10 minutos, sem sair da sala? ⏱️\n\nO circuito:\n1. Agachamento: 12 repetições\n2. Flexão com as mãos no sofá: 10\n3. Ponte de glúteo: 15\n4. Prancha: 20 segundos\nDescanse 1 minuto e repita 3 vezes, dia sim, dia não.", "#treinoemcasa #anonovo #circuito #treinorapido #exercicioemcasa")

R("joelho-fala", ("O JOELHO FALA", "PARE DE ME", "POUPAR!", "@joelho:dor", "violeta"), [
 P("joelho", "Oi, eu sou o seu joelho. E a gente precisa conversar!", humor="bravo", top="SEU JOELHO", balao="Ei, você!", bem="gente"),
 P("joelho", "Você acha que me ajuda ficando parado. Só que quem me segura são os músculos da sua coxa.", humor="triste", humor2="bravo", em2="so", sofa="folgado", top="QUEM ME SEGURA?", balao="Fica aqui comigo", bem="parado"),
 X("sentarLevantar", "Quando a coxa é fraca, sobra mais trabalho pra mim em cada escada e em cada levantada.", top="COXA FRACA", nota="sobra pro joelho", em="sobra", marca="erro", aceso=["quadriceps"]),
 X("sentarLevantar", "Então faça isto: sente e levante do sofá, bem devagar. Três séries de dez.", top="SENTE E LEVANTE", num="3 x 10", nota="bem devagar", em="devagar", balao="Ei!", bem="sofa"),
 D(("agachamentoCurto", "SE JOGAR"), ("agachamento", "CONTROLAR"), "Não se jogue no assento. Controle a descida e empurre o chão com o pé inteiro.", "DESÇA DEVAGAR", "controle"),
 P("joelho", "Estalo sem dor costuma ser normal. Mas dor, inchaço ou travamento é conversa pra médico ou fisioterapeuta.", humor="feliz", humor2="dor", em2="mas", top="ATENÇÃO AOS SINAIS"),
 F("Salve pra treinar hoje e mande pra quem vive reclamando do joelho. Siga a Treino na Sala!", top="SALVE E MANDE", em="salve", bem="siga", balao="Perdi...")],
 "Você sabia que a coxa forte ajuda a proteger o joelho? 🦵\n\nO quadríceps divide a carga com a articulação toda vez que você sobe escada ou levanta de uma cadeira.\n\nComo fazer: sente e levante do sofá devagar, 3 séries de 10, com o pé inteiro no chão.\n\nDor, inchaço ou travamento? Procure um médico ou fisioterapeuta.", "#joelho #treinoemcasa #quadriceps #saude #exercicioemcasa")

R("muito-tempo-sentado", ("FATO COM ESTUDO", "8 HORAS", "SENTADO?", "sentada", "petroleo"), [
 X("sentada", "Quantas horas você vai ficar sentado hoje?", top="QUANTAS HORAS?", balao="Todas!", bem="sentado"),
 NU("Num estudo, homens passaram oito horas e meia sentados, sem parar.", "Num estudo, eles ficaram", "8h30", "sentados, sem parar", "Gao e colegas, 2024 (18 homens)", "oito", sofa="folgado"),
 X("caminhar", "Em outro dia, os mesmos homens levantavam a cada quarenta e cinco minutos, pra caminhar ou agachar um pouco.", top="A CADA 45 MINUTOS", nota="caminhar ou agachar", em="caminhar", ex2="agachamento", em2="agachar"),
 NU("Resultado: o açúcar no sangue ficou mais baixo com as pausas do que no dia inteiro parado.", "Com as pausas, a glicose ficou", "MAIS BAIXA", "do que no dia inteiro parado", "Gao e colegas, 2024", "mais", parte="coracao"),
 X("agachamento", "Faça assim: coloque um alarme. Tocou, levante e faça dez agachamentos.", top="TOCOU O ALARME", num="10 x"),
 X("marcha", "Não pode agachar? Marche no lugar por um minuto. O importante é quebrar o tempo parado.", top="OU MARCHE", num="1 MINUTO", sofa="bravo", balao="Volta aqui!", bem="importante"),
 F("Mande pra quem trabalha sentado e siga a Treino na Sala!", top="MANDE PRA UM COLEGA", em="mande", bem="siga")],
 "Você sabia que levantar um pouco a cada 45 minutos já muda a glicose? 🪑\n\nUm estudo de 2024 comparou 8h30 sentado direto com o mesmo tempo quebrado por pausas curtas. Com as pausas, o açúcar no sangue ficou mais baixo. Foram só 18 homens, então é um sinal, não uma receita.\n\nComo fazer: alarme a cada 45 minutos e 10 agachamentos ou 1 minuto de marcha.", "#sedentarismo #homeoffice #treinoemcasa #agachamento #vocesabia")

R("cadeirinha-30-dias", ("DESAFIO 30 DIAS", "CADEIRINHA", "NA PAREDE", "cadeirinha", "coral"), [
 X("cadeirinha", "Este exercício não se mexe. E mesmo assim, sua coxa vai tremer!", top="NÃO SAI DO LUGAR", nota="e a coxa treme", em="tremer"),
 NU("Uma análise de duzentos e setenta estudos achou que os exercícios parados foram os que mais baixaram a pressão arterial.", "Análise de", "270 ESTUDOS", "exercício parado foi o que mais baixou a pressão", "Edwards e colegas, British Journal of Sports Medicine, 2023", "duzentos", parte="coracao"),
 X("cadeirinha", "E a cadeirinha na parede foi destaque. Costas coladas, joelhos dobrados, como se tivesse uma cadeira.", top="COSTAS COLADAS", nota="joelhos dobrados", em="joelhos"),
 X("cadeirinha", "Semana um: quatro vezes de vinte segundos.", semana=(1, "4 x 20 s")),
 X("cadeirinha", "Semana dois: quatro de trinta. Semana três: quatro de quarenta e cinco.", semana=(3, "4 x 45 s")),
 X("cadeirinha", "Semana quatro: quatro vezes de um minuto. Se arder demais, suba um pouco o quadril.", semana=(4, "4 x 1 min")),
 P("coracao", "Não prenda a respiração! E se você tem pressão alta, fale com seu médico antes e não pare o remédio.", humor="bravo", humor2="feliz", em2="fale", top="NÃO PRENDA O AR"),
 F("Salve o desafio e siga a Treino na Sala. Nem precisa de cadeira!", em="salve", bem="siga", balao="Nem de mim?")],
 "Você sabia que o exercício parado foi o que mais baixou a pressão numa análise de 270 estudos? ❤️\n\nUm deles é a cadeirinha na parede, um exercício isométrico.\n\nSemana 1: 4 x 20 segundos\nSemana 2: 4 x 30 segundos\nSemana 3: 4 x 45 segundos\nSemana 4: 4 x 1 minuto\nFaça 3 vezes por semana, sem prender a respiração.\n\nTem pressão alta? Fale com seu médico antes e não pare o remédio por conta própria.", "#cadeirinha #desafio30dias #treinoemcasa #pressaoalta #quadriceps")

R("erros-agachamento", ("ERRADO x CERTO", "3 ERROS NO", "AGACHAMENTO", "errCalcanhar", "violeta"), [
 X("errCalcanhar", "Seu agachamento tem um destes três erros? O segundo é muito comum!", top="3 ERROS", marca="erro", sofa="folgado", balao="Todos!", bem="erros"),
 D(("errCalcanhar", "CALCANHAR SOBE"), ("agachamento", "PÉ INTEIRO"), "Erro um: o calcanhar sai do chão. Deixe o pé inteiro apoiado, como se fosse empurrar o piso.", "ERRO 1", "deixe"),
 D(("agachamentoCurto", "SÓ UM POUCO"), ("agachamento", "COM CONTROLE"), "Erro dois: descer só um pouquinho. Desça até onde conseguir com controle e sem dor.", "ERRO 2", "desca"),
 D(("errTronco", "TRONCO CAI"), ("agachamento", "PEITO ABERTO"), "Erro três: o tronco despenca pra frente. Olhe pra frente e mantenha o peito aberto.", "ERRO 3", "olhe"),
 X("sentarLevantar", "Dica de ouro: use o sofá. Encoste de leve o bumbum no assento e suba.", top="TREINE COM O SOFÁ", nota="só encosta e sobe", em="encoste", balao="Pode sentar...", bem="leve"),
 X("agachamento", "Três séries de dez, dia sim, dia não. Melhor dez bem feitos do que trinta errados.", top="DIA SIM, DIA NÃO", num="3 x 10", marca="certo"),
 F("Comente qual era o seu erro e siga a Treino na Sala!", top="QUAL ERA O SEU ERRO?", em="comente", bem="siga")],
 "Você sabia que descer pouquinho é um erro bem comum no agachamento? 👀\n\n1. Calcanhar subindo: apoie o pé inteiro.\n2. Descida curta: desça até onde der com controle e sem dor.\n3. Tronco caindo: olhe pra frente, peito aberto.\n\nComo treinar: 3 séries de 10, encostando de leve no sofá.\n\nQual era o seu erro? Conta aqui 👇", "#agachamento #treinoemcasa #errosnotreino #pernas #exercicioemcasa")

R("teste-flexoes", ("TESTE RÁPIDO", "QUANTAS", "VOCÊ FAZ?", "flexao", "coral"), [
 X("flexao", "Quantas flexões você faz sem parar? Esse número diz muito sobre o seu preparo!", top="QUANTAS VOCÊ FAZ?", conta=True, ciclo=34),
 NU("Pesquisadores acompanharam mais de mil bombeiros por dez anos.", "Eles acompanharam", "1.104", "bombeiros por 10 anos", "Yang e colegas, JAMA Network Open, 2019", "mil", ex="caminhar"),
 B("Quem fazia mais de quarenta flexões teve bem menos problemas no coração do que quem fazia menos de dez.", "Problemas no coração em 10 anos", [("Menos de 10 flexões", 100, "mais casos"), ("Mais de 40 flexões", 4, "96% menos")], "Yang e colegas, 2019. Só homens ativos; mostra ligação, não causa", ["fazia", "quarenta"], parte="coracao"),
 N("Calma! Isso não quer dizer que flexão cura o coração. Ela mostra como está o seu preparo.", top="CALMA!", gesto="cintura", sofa="susto", balao="Ufa...", bem="ela"),
 X("flexaoJoelho", "Faça o teste hoje. Não sai nenhuma? Comece de joelhos ou com as mãos no sofá.", top="NÃO SAI NENHUMA?", nota="comece de joelhos", em="comece"),
 X("flexao", "Anote o número, treine três vezes por semana e repita daqui a trinta dias.", top="REPITA EM 30 DIAS", nota="anote o seu número", em="anote", marca="certo"),
 F("Comente quantas você fez, sem mentir, e siga a Treino na Sala!", top="COMENTE O SEU NÚMERO", em="comente", bem="siga", balao="Eu fiz zero")],
 "Você sabia que o número de flexões foi ligado à saúde do coração? 💪\n\nEm 1.104 bombeiros acompanhados por 10 anos, quem fazia mais de 40 flexões teve bem menos problemas cardíacos do que quem fazia menos de 10. O estudo mostra uma ligação, não uma causa, e só teve homens ativos.\n\nComo usar: faça o teste hoje, anote, treine 3 vezes por semana e repita em 30 dias.\n\nQuantas você fez? Comenta sem mentir 👇", "#flexao #teste #treinoemcasa #coracao #desafio")

R("gluteo-fala", ("O GLÚTEO FALA", "VOCÊ SENTA", "EM MIM!", "@gluteo:bravo", "petroleo"), [
 P("gluteo", "Oi, eu sou o seu glúteo. O maior músculo do seu corpo, e você só me usa de almofada!", humor="bravo", top="O MAIOR MÚSCULO", balao="Almofada, não!", bem="almofada"),
 P("gluteo", "Eu te levanto da cadeira, subo a escada e ajudo a segurar o seu quadril.", humor="feliz", sofa="bravo", top="EU FAÇO DE TUDO", balao="Ele é meu!", bem="quadril"),
 X("ponte", "Quer me acordar? Faça a ponte. Deite, dobre os joelhos e suba o quadril.", top="PONTE DE GLÚTEO", nota="suba o quadril", em="suba"),
 X("ponte", "Lá em cima, aperte por dois segundos. Desça devagar. Três séries de doze.", top="APERTE 2 SEGUNDOS", num="3 x 12"),
 X("ponteUni", "Ficou fácil? Estique uma perna e faça oito de cada lado.", top="FICOU FÁCIL?", num="8 CADA LADO"),
 P("gluteo", "Só não force a lombar. Quem trabalha sou eu, não as suas costas!", humor="bravo", humor2="feliz", em2="quem", top="NÃO FORCE A LOMBAR"),
 F("Salve pra fazer hoje à noite e siga a Treino na Sala!", em="salve", bem="siga", balao="Saudade...")],
 "Você sabia que o glúteo máximo é considerado o maior músculo do corpo? 🍑\n\nEle trabalha quando você levanta, sobe escada e caminha.\n\nComo fazer a ponte:\nDeitado, joelhos dobrados, suba o quadril.\nAperte por 2 segundos e desça devagar.\n3 séries de 12. Ficou fácil? Uma perna só, 8 de cada lado.", "#gluteo #pontedegluteo #treinoemcasa #bumbum #exercicioemcasa")

R("pare-so-abdominal", ("PARE COM ISSO!", "SÓ ABDOMINAL", "NÃO SECA", "abdominal", "coral"), [
 X("abdominal", "Pare de fazer cem abdominais por dia pra secar a barriga!", top="100 POR DIA?", marca="erro", nota="não é assim", em="secar", ciclo=26),
 NU("Num estudo, um grupo fez sete exercícios de abdômen, cinco dias por semana, por seis semanas.", "7 exercícios de abdômen por", "6 SEMANAS", "5 dias por semana", "Vispute e colegas, 2011 (24 pessoas)", "seis", ex="abdominal"),
 NU("O abdômen ficou mais resistente. Mas a gordura da barriga não mudou!", "Gordura da barriga", "NÃO MUDOU", "mas o abdômen ficou mais resistente", "Vispute e colegas, 2011", "mas", parte="barriga", humor="triste"),
 P("barriga", "É que o corpo não queima gordura só do lugar que você mexe. Infelizmente, eu não mando nisso!", humor="triste", top="NÃO DÁ PRA ESCOLHER", balao="Não sou eu!", bem="infelizmente"),
 N("Então abdominal é inútil? Claro que não! Ele deixa o tronco forte pra tudo o que você faz.", top="É INÚTIL? NÃO!", gesto="forte", sofa="folgado", balao="Era minha desculpa", bem="claro"),
 L("O melhor é juntar tudo: treino do corpo todo, caminhada, comida de verdade e sono.", "JUNTE TUDO", ["Treino do corpo todo", "Caminhada", "Comida de verdade", "Sono"], ["treino", "caminhada", "comida", "sono"]),
 F("Mande pra quem faz mil abdominais e siga a Treino na Sala!", top="MANDE PRA ELE", em="mande", bem="siga")],
 "Você sabia que fazer só abdominal não seca a barriga? 🤯\n\nNum estudo com 24 pessoas, 6 semanas de exercícios de abdômen deixaram o músculo mais resistente, mas a gordura da região não mudou. O corpo não escolhe queimar só onde você mexe.\n\nO que ajuda: treino do corpo todo, caminhada, comida de verdade e sono. E o abdominal continua valendo pra fortalecer o tronco.", "#abdominal #barriga #mitoouverdade #treinoemcasa #saude")

R("teste-equilibrio", ("TESTE DE 10 SEGUNDOS", "VOCÊ PASSA?", "UM PÉ SÓ", "equilibrio", "violeta"), [
 X("equilibrio", "Fique num pé só por dez segundos. Parece fácil? Então tente agora!", top="10 SEGUNDOS", crono=True),
 NU("Um estudo fez esse teste com mil e setecentas pessoas, de cinquenta e um a setenta e cinco anos.", "Testaram", "1.700", "pessoas de 51 a 75 anos", "Araújo e colegas, British Journal of Sports Medicine, 2022", "mil", ex="caminhar"),
 X("equilibrio", "Quem não conseguia teve, em média, mais risco de morrer nos anos seguintes.", top="MAIS RISCO", nota="nos anos seguintes", em="anos", humor="susto"),
 N("Não é uma sentença! O teste não causa nada. Ele só mostra que o corpo está pedindo treino.", top="NÃO É SENTENÇA", gesto="cintura", sofa="susto", balao="Que susto!", bem="sentenca"),
 X("equilibrio", "Treine assim: trinta segundos em cada perna, perto de uma parede, pra se segurar se precisar.", top="30 s CADA PERNA", nota="perto da parede", em="parede"),
 X("panturrilha", "E fortaleça a panturrilha: suba na ponta dos pés quinze vezes.", top="PONTA DO PÉ", num="15 x"),
 F("Faça o teste com a sua família e comente quem passou. Siga a Treino na Sala!", top="QUEM PASSOU?", em="comente", bem="siga", balao="Eu tenho 4 pés")],
 "Você sabia que ficar 10 segundos num pé só é um teste usado em pesquisa? 🦩\n\nEm 1.702 pessoas de 51 a 75 anos, quem não conseguia teve mais risco de morrer nos anos seguintes, mesmo considerando idade e doenças. É uma ligação, não uma sentença.\n\nComo treinar: 30 segundos em cada perna, perto da parede, e 15 subidas na ponta do pé.\n\nQuem passou aí na sua casa? 👇", "#equilibrio #teste #saude #treinoemcasa #longevidade")

R("triceps-sofa-30-dias", ("DESAFIO 30 DIAS", "TRÍCEPS", "NO SOFÁ", "tricepsSofa", "violeta"), [
 X("tricepsSofa", "Quer fortalecer aquele músculo do tchauzinho? Você só precisa de um sofá!", top="O MÚSCULO DO TCHAU", balao="Lá vem...", bem="sofa"),
 P("musculo", "Eu sou o tríceps! Fico atrás do braço, e sou maior do que o bíceps, que fica com toda a fama.", humor="bravo", top="EU SOU O TRÍCEPS", balao="Injustiça!", bem="fama"),
 X("tricepsSofa", "Mãos na beirada, bumbum perto do assento. Dobre os cotovelos e suba.", top="BUMBUM PERTO", nota="cotovelos pra trás", em="cotovelos"),
 X("tricepsSofa", "Semana um: três séries de seis, com os joelhos bem dobrados.", semana=(1, "3 x 6")),
 X("tricepsSofa", "Semana dois: três de oito. Semana três: três de dez.", semana=(3, "3 x 10")),
 X("tricepsSofa", "Semana quatro: três de doze, descendo em três segundos.", semana=(4, "3 x 12")),
 N("Encoste o sofá na parede e desça pouco. Se doer o ombro, pare e troque por flexão na parede.", top="OMBRO DOEU? PARE", gesto="aponta", sofa="bravo", balao="Parede, me salva", bem="parede"),
 F("Salve o desafio, treine dia sim, dia não, e siga a Treino na Sala!", em="salve", bem="siga")],
 "Você sabia que o tríceps é maior do que o bíceps? 💪\n\nEle fica atrás do braço, na região do tchauzinho.\n\nDesafio de 30 dias no sofá:\nSemana 1: 3 x 6\nSemana 2: 3 x 8\nSemana 3: 3 x 10\nSemana 4: 3 x 12, descendo em 3 segundos\n\nSofá encostado na parede e descida curta. Doeu o ombro? Pare e troque pela flexão na parede.", "#triceps #desafio30dias #treinoemcasa #braco #exercicioemcasa")

R("erros-prancha", ("ERRADO x CERTO", "SUA PRANCHA", "ESTÁ ERRADA?", "pranchaCaida", "petroleo"), [
 X("pranchaCaida", "Você aguenta dois minutos de prancha? Aposto que tem algum destes erros!", top="2 MINUTOS?", marca="erro", nota="algo está errado", em="erros"),
 D(("pranchaCaida", "QUADRIL CAI"), ("prancha", "CORPO RETO"), "Erro um: o quadril cai e a lombar sofre. Aperte o bumbum e alinhe o corpo.", "ERRO 1", "aperte"),
 D(("pranchaMorro", "BUMBUM SOBE"), ("prancha", "CORPO RETO"), "Erro dois: o bumbum sobe e fica fácil demais. Desça até virar uma linha reta.", "ERRO 2", "desca"),
 X("prancha", "Erro três: prender a respiração. Solte o ar devagar, como se soprasse uma vela.", top="ERRO 3: SEM AR", nota="solte o ar devagar", em="solte"),
 N("Dez segundos bem feitos valem mais do que dois minutos tortos.", top="10 s BEM FEITOS", gesto="forte", sofa="folgado", balao="Só dez? Gostei", bem="valem"),
 X("prancha", "Faça cinco vezes de dez segundos. Quando ficar fácil, passe pra vinte.", top="COMECE ASSIM", num="5 x 10 s", marca="certo"),
 F("Mande pra quem se gaba da prancha e siga a Treino na Sala!", top="MANDE PRA ELE", em="mande", bem="siga")],
 "Você sabia que a prancha torta tira o trabalho do abdômen? 🧱\n\n1. Quadril caindo: aperte o bumbum.\n2. Bumbum no alto: desça até ficar reto.\n3. Sem respirar: solte o ar devagar.\n\nComo começar: 5 x 10 segundos bem feitos. Ficou fácil? Passe pra 20.", "#prancha #abdomen #errosnotreino #treinoemcasa #core")

R("coracao-um-minuto", ("O CORAÇÃO FALA", "SÓ 1 MINUTO", "JÁ CONTA", "@coracao:feliz", "coral"), [
 P("coracao", "Oi, eu sou o seu coração. Me dá só um minutinho?", humor="feliz", top="SEU CORAÇÃO", balao="Um minutinho!", bem="minutinho"),
 NU("Um estudo acompanhou vinte e cinco mil pessoas que não faziam exercício.", "Acompanharam", "25 MIL", "pessoas que não treinavam", "Stamatakis e colegas, Nature Medicine, 2022", "vinte", ex="sentada"),
 P("coracao", "Algumas tinham momentos de esforço no dia: uma subida rápida, uma corridinha pro ônibus, uma compra pesada.", humor="feliz", sofa="susto", top="ESFORÇO DO DIA A DIA", balao="Corridinha?!", bem="corridinha"),
 B("Quem tinha uns três momentos desses, de um a dois minutos, morreu menos no período do que quem não tinha nenhum.", "Risco de morrer no período", [("Nenhum momento", 100, "maior"), ("Três por dia", 61, "uns 40% menor")], "Stamatakis e colegas, 2022. Mostra ligação, não prova causa", ["quem", "morreu"], ex="joelhoAlto"),
 X("joelhoAlto", "Em casa, faça um minuto de joelho alto, três vezes por dia.", top="1 MINUTO", num="3x POR DIA"),
 X("polichinelo", "Ou polichinelo, se o joelho e o vizinho de baixo deixarem!", top="OU POLICHINELO", sofa="bravo", balao="Olha o barulho!", bem="vizinho"),
 P("coracao", "Está parado há muito tempo ou sente dor no peito? Fale com um médico antes.", humor="triste", humor2="feliz", em2="fale", top="DOR NO PEITO?"),
 F("Salve e siga a Treino na Sala. Seu coração agradece!", em="salve", bem="siga", balao="Meu não...")],
 "Você sabia que 1 minuto de esforço já conta? ❤️\n\nNum estudo com 25 mil pessoas que não treinavam, quem tinha uns 3 momentos intensos por dia, de 1 a 2 minutos, teve risco de morte cerca de 40% menor no período. É uma ligação, não uma prova de causa.\n\nComo fazer: 1 minuto de joelho alto, 3 vezes por dia.\n\nParado há muito tempo ou com dor no peito? Fale com um médico antes.", "#coracao #saude #treinoemcasa #vocesabia #sedentarismo")

R("corpo-todo-iniciante", ("PRA INICIANTE", "CORPO TODO", "SEM APARELHO", "afundoTras", "petroleo"), [
 N("Nunca treinou na vida? Comece por estes cinco movimentos!", top="DO ZERO", gesto="oi", sofa="folgado", balao="Ou deita aqui", bem="comece"),
 X("sentarLevantar", "Um: sentar e levantar do sofá, dez vezes. Coxas e glúteos.", top="1. SENTAR E LEVANTAR", num="10 x"),
 X("flexaoParede", "Dois: flexão na parede, dez vezes. Peito e braços.", top="2. FLEXÃO NA PAREDE", num="10 x"),
 X("remada", "Três: remada com mochila, dez vezes. Costas.", top="3. REMADA", num="10 x", nota="mochila leve", em="mochila"),
 X("ponte", "Quatro: ponte no chão, doze vezes. Bumbum e posterior da coxa.", top="4. PONTE", num="12 x"),
 X("inseto", "Cinco: inseto morto, seis de cada lado. O nome é feio, mas o abdômen adora!", top="5. INSETO MORTO", num="6 CADA LADO"),
 L("Faça duas voltas na primeira semana e três na segunda. Treine segunda, quarta e sexta.", "O PLANO", ["Semana 1: 2 voltas", "Semana 2: 3 voltas", "Segunda, quarta e sexta"], ["duas", "tres", "treine"]),
 F("Salve este treino e siga a Treino na Sala. O primeiro passo é na sala mesmo!", em="salve", bem="siga", balao="Traidor!")],
 "Você sabia que dá pra treinar o corpo todo com 5 movimentos e sem aparelho? 🏠\n\n1. Sentar e levantar do sofá: 10\n2. Flexão na parede: 10\n3. Remada com mochila: 10\n4. Ponte: 12\n5. Inseto morto: 6 de cada lado\n\nSemana 1: 2 voltas. Semana 2: 3 voltas. Segunda, quarta e sexta.", "#treinoemcasa #iniciante #corpotodo #semaparelho #exercicioemcasa")

R("parou-de-treinar", ("FATO COM ESTUDO", "PAROU DE", "TREINAR?", "@musculo:sono", "violeta"), [
 P("musculo", "Faz meses que você não treina? Calma. Eu ainda me lembro de você!", humor="sono", humor2="feliz", em2="calma", top="PAROU DE TREINAR?", balao="Voltou!", bem="lembro"),
 NU("Na Finlândia, um grupo treinou dez semanas, parou por dez e voltou a treinar.", "Eles pararam por", "10 SEMANAS", "no meio do treino", "Halonen e colegas, 2024, Finlândia", "parou", ex="sentada"),
 P("musculo", "No intervalo, o músculo encolheu um pouco. Mas a força caiu bem menos!", humor="triste", humor2="feliz", em2="mas", top="NA PARADA", sofa="folgado", balao="Boas férias!", bem="intervalo"),
 NU("E em cinco semanas de volta, eles já tinham recuperado o que tinham antes.", "Recuperaram em", "5 SEMANAS", "chamam isso de memória muscular", "Halonen e colegas, 2024", "cinco", ex="rosca"),
 X("agachamento", "Então volte sem culpa. Na primeira semana, faça metade do que você fazia.", top="VOLTE PELA METADE", nota="sem culpa", em="culpa", marca="certo"),
 X("flexaoJoelho", "Na segunda, aumente um pouco. Voltar com tudo no primeiro dia é pedir pra parar de novo.", top="AUMENTE AOS POUCOS", sofa="bravo", balao="Vai com tudo!", bem="voltar"),
 F("Mande pra quem parou e siga a Treino na Sala!", top="MANDE PRA QUEM PAROU", em="mande", bem="siga")],
 "Você sabia que o músculo tem memória? 🧠💪\n\nNum estudo da Finlândia, pessoas treinaram 10 semanas, pararam por 10 e, em 5 semanas de volta, já tinham recuperado o que tinham antes.\n\nComo voltar: na primeira semana, metade do que você fazia. Depois, aumente aos poucos.\n\nFaz quanto tempo que você parou? 👇", "#memoriamuscular #voltaaotreino #treinoemcasa #motivacao #vocesabia")

R("prancha-30-dias", ("DESAFIO 30 DIAS", "PRANCHA", "ATÉ 1 MINUTO", "prancha", "coral"), [
 X("prancha", "De dez segundos até um minuto de prancha, em trinta dias. Topa?", top="TOPA O DESAFIO?", crono=True),
 P("barriga", "Eu sou o seu abdômen. Meu trabalho não é só aparecer na praia. É segurar o seu tronco!", humor="bravo", humor2="feliz", em2="segurar", top="MUITO ALÉM DA PRAIA"),
 X("prancha", "Cotovelos embaixo dos ombros, bumbum apertado e olhar no chão.", top="A POSIÇÃO", nota="bumbum apertado", em="bumbum", marca="certo"),
 X("prancha", "Semana um: cinco vezes de dez segundos.", semana=(1, "5 x 10 s")),
 X("prancha", "Semana dois: quatro vezes de vinte.", semana=(2, "4 x 20 s")),
 X("prancha", "Semana três: três vezes de trinta e cinco.", semana=(3, "3 x 35 s")),
 X("prancha", "Semana quatro: duas de quarenta e cinco e, no último dia, tente um minuto!", semana=(4, "ATÉ 1 MIN")),
 X("pranchaCaida", "O quadril caiu? Acabou a série. Descanse e recomece reto.", marca="erro", top="QUADRIL CAIU?", nota="acabou a série", em="acabou"),
 F("Salve, marque um amigo pro desafio e siga a Treino na Sala!", top="MARQUE UM AMIGO", em="marque", bem="siga", balao="Não me marca!")],
 "Você sabia que o abdômen trabalha o dia todo pra segurar o seu tronco? 🧱\n\nDesafio de prancha em 30 dias:\nSemana 1: 5 x 10 segundos\nSemana 2: 4 x 20 segundos\nSemana 3: 3 x 35 segundos\nSemana 4: 2 x 45 e, no último dia, tente 1 minuto\n\nO quadril caiu? A série acabou.\n\nMarca quem vai fazer com você 👇", "#prancha #desafio30dias #abdomen #treinoemcasa #core")

R("segunda-dois-minutos", ("COMECE HOJE", "SÓ 2", "MINUTOS", "marcha", "violeta"), [
 N("Segunda-feira, dia oficial de começar e desistir na quarta. Desta vez, vai ser diferente!", top="DIA DE COMEÇAR", gesto="cintura", gesto2="forte", sofa="folgado", balao="Te vejo na quarta", bem="quarta"),
 NU("Um estudo acompanhou pessoas criando um hábito. Em média, levou sessenta e seis dias.", "Um hábito levou, em média", "66 DIAS", "com muita variação entre as pessoas", "Lally e colegas, 2010 (96 pessoas)", "sessenta", parte="cerebro"),
 P("cerebro", "Eu sou o seu cérebro. Se você me pedir uma hora de treino todo dia, eu vou fugir!", humor="bravo", top="UMA HORA? NÃO!", balao="Tô fora!", bem="fugir"),
 P("cerebro", "Mas dois minutos? Aí eu topo. O segredo é ser fácil demais pra dizer não.", humor="feliz", top="2 MINUTOS? TOPO", sofa="susto", balao="Ei, cérebro!", bem="topo"),
 X("agachamento", "Hoje, faça um minuto de agachamento.", top="MINUTO 1", nota="agachamento", em="agachamento"),
 X("marcha", "E um minuto de marcha. Pronto, acabou!", top="MINUTO 2", nota="marcha", em="marcha"),
 N("Faça sempre no mesmo horário, como depois de escovar os dentes. Perdeu um dia? Volte no outro.", top="MESMO HORÁRIO", gesto="aponta", sofa="derrotado", balao="Funcionou...", bem="volte"),
 F("Comente dia um e siga a Treino na Sala. Amanhã tem mais!", top="COMENTE: DIA 1", em="comente", bem="siga")],
 "Você sabia que um hábito levou, em média, 66 dias pra pegar num estudo famoso? 📅\n\nE variou muito de pessoa pra pessoa. Por isso, comece tão fácil que não dê pra dizer não.\n\nHoje: 1 minuto de agachamento + 1 minuto de marcha, sempre no mesmo horário. Perdeu um dia? Volte no outro.\n\nComenta DIA 1 👇", "#segundafeira #habito #treinoemcasa #motivacao #comecehoje")

R("coluna-fala", ("A COLUNA FALA", "DOR NAS", "COSTAS?", "@coluna:dor", "petroleo"), [
 P("coluna", "Ai! Eu sou a sua coluna. E eu não aguento mais esse sofá!", humor="dor", sofa="bravo", balao="Que calúnia!", bem="sofa", top="SUA COLUNA"),
 P("coluna", "Quando a dor chega, você corre pra cama. Mas, na maioria das vezes, eu gosto mesmo é de movimento.", humor="triste", humor2="feliz", em2="mesmo", top="CAMA OU MOVIMENTO?"),
 NU("A Organização Mundial da Saúde inclui exercício orientado entre os cuidados pra dor lombar crônica.", "Pra dor lombar crônica, a OMS inclui", "EXERCÍCIO", "orientado, entre os cuidados", "Organização Mundial da Saúde, 2023", "exercicio", ex="caminhar"),
 X("passaro", "Faça quatro apoios: estique um braço e a perna contrária. Seis de cada lado, sem balançar.", top="QUATRO APOIOS", num="6 CADA LADO"),
 X("inseto", "Depois, inseto morto: lombar no chão, desça uma perna e o braço contrário.", top="INSETO MORTO", nota="lombar no chão", em="lombar"),
 X("caminhar", "E caminhe. Dez minutos já tiram a ferrugem.", top="CAMINHE", num="10 MINUTOS"),
 P("coluna", "Dor que desce pela perna, formigamento, fraqueza ou dor depois de uma queda? Procure um médico.", humor="dor", top="SINAIS DE ALERTA"),
 F("Mande pra quem vive com dor nas costas e siga a Treino na Sala!", top="MANDE PRA ALGUÉM", em="mande", bem="siga")],
 "Você sabia que a OMS inclui exercício orientado entre os cuidados pra dor lombar crônica? 🦴\n\nTrês movimentos leves:\nQuatro apoios: 6 de cada lado\nInseto morto: 6 de cada lado\nCaminhada: 10 minutos\n\nDor que desce pela perna, formigamento, fraqueza ou dor depois de queda? Procure um médico antes de treinar.", "#dornascostas #coluna #treinoemcasa #lombar #saude")

R("forca-aos-90", ("FATO COM ESTUDO", "ELES TINHAM", "90 ANOS", "@musculo:feliz", "coral"), [
 N("Você acha que está velho pra ganhar músculo? Então escute esta história!", top="VELHO PRA ISSO?", gesto="aponta", sofa="folgado", balao="Já passou da idade", bem="velho"),
 NU("Dez idosos de um asilo, com noventa anos em média, começaram a treinar força.", "Idade média", "90 ANOS", "moradores de um asilo", "Fiatarone e colegas, JAMA, 1990 (10 idosos)", "noventa", ex="sentarLevantar"),
 NU("Em oito semanas, a força das pernas quase triplicou!", "Força das pernas em 8 semanas", "+174%", "em média", "Fiatarone e colegas, JAMA, 1990", "quase", parte="musculo"),
 P("musculo", "Viu? Eu não olho a sua certidão de nascimento. Se você me desafia, eu respondo!", humor="feliz", top="SEM IDADE", balao="Me desafia!", bem="desafia"),
 X("sentarLevantar", "Comece sentando e levantando do sofá. Três séries de oito, perto de um apoio.", top="COMECE ASSIM", num="3 x 8", nota="com apoio por perto", em="apoio"),
 X("flexaoParede", "E flexão na parede. Três séries de oito.", top="E NA PAREDE", num="3 x 8"),
 N("Eles treinaram com acompanhamento. Se você tem alguma doença, converse com seu médico antes.", top="COM ACOMPANHAMENTO", gesto="cintura"),
 F("Mande pros seus pais ou avós e siga a Treino na Sala!", top="MANDE PROS SEUS PAIS", em="mande", bem="siga", balao="Sem desculpa...")],
 "Você sabia que idosos de 90 anos quase triplicaram a força das pernas em 8 semanas? 👵💪\n\nFoi num estudo famoso de 1990, com 10 moradores de um asilo e acompanhamento de perto.\n\nComo começar: sentar e levantar do sofá, 3 x 8, e flexão na parede, 3 x 8, sempre com apoio por perto. Tem alguma doença? Converse com seu médico antes.", "#terceiraidade #forca #treinoemcasa #longevidade #vocesabia")

R("pare-so-braco", ("PARE COM ISSO!", "VOCÊ ESQUECE", "AS COSTAS", "remada", "violeta"), [
 X("flexao", "Pare de treinar só o que aparece no espelho!", top="SÓ NO ESPELHO?", marca="erro", nota="falta metade", em="espelho"),
 N("Peito, braço, abdômen... e as costas? Você não vê, mas elas sentem a sua falta.", top="E AS COSTAS?", gesto="forte", gesto2="aponta", sofa="folgado", balao="Eu cuido delas", bem="costas"),
 X("remada", "Em casa, o truque é uma mochila. Coloque livros, incline o tronco e puxe.", top="REMADA COM MOCHILA", nota="coloque livros", em="livros"),
 X("remada", "Puxe com o cotovelo, rente ao corpo, até a mochila chegar na barriga.", top="COTOVELO RENTE", marca="certo"),
 X("remada", "Três séries de dez. Desça devagar, sem soltar o peso.", top="DESÇA DEVAGAR", num="3 x 10"),
 X("superman", "Termine com o super-herói: de bruços, levante um pouco o peito e as pernas. Dez vezes.", top="SUPER-HERÓI", num="10 x"),
 N("Regra simples: pra cada exercício de empurrar, faça um de puxar.", top="EMPURROU? PUXE!", gesto="forte", sofa="susto", balao="Me puxa não!", bem="puxar"),
 F("Mande pra quem só treina braço e siga a Treino na Sala!", top="MANDE PRA ELE", em="mande", bem="siga")],
 "Você sabia que muita gente treina em casa e esquece as costas? 🎒\n\nFlexão empurra. Falta alguém pra puxar!\n\nRemada com mochila: 3 x 10, cotovelo rente ao corpo, descendo devagar.\nSuper-herói: 10 repetições.\n\nRegra simples: pra cada exercício de empurrar, faça um de puxar.", "#costas #remada #treinoemcasa #mochila #errosnotreino")

R("biceps-garrafa", ("SEM HALTER", "BRAÇO COM", "GARRAFA", "rosca", "petroleo"), [
 X("rosca", "Duas garrafas de água viram a sua academia de braço!", top="SÓ 2 GARRAFAS", nota="cheias de água", em="academia"),
 P("musculo", "Eu sou o bíceps! Eu dobro o seu cotovelo. E adoro ser notado!", humor="feliz", top="EU SOU O BÍCEPS", balao="Olha eu aqui!", bem="notado"),
 D(("roscaBalanco", "BALANÇA TUDO"), ("rosca", "CORPO PARADO"), "O erro é jogar o corpo pra trás. Deixe o tronco parado e o cotovelo colado.", "NÃO ROUBE!", "deixe"),
 X("rosca", "Suba em um segundo e desça em três. Três séries de doze.", top="DESÇA EM 3 SEGUNDOS", num="3 x 12", ciclo=84),
 X("desenvolver", "Agora, o ombro: empurre as garrafas pra cima, dez vezes.", top="AGORA O OMBRO", num="10 x"),
 N("Está leve demais? Use garrafas de dois litros ou coloque areia.", top="FICOU LEVE?", gesto="forte", sofa="susto", balao="Areia em mim não!", bem="areia"),
 F("Salve pra treinar com a garrafa e siga a Treino na Sala!", em="salve", bem="siga")],
 "Você sabia que uma garrafa de 1 litro cheia pesa cerca de 1 quilo? 💧\n\nDá pra treinar braço sem halter:\nRosca: 3 x 12, descendo em 3 segundos\nEmpurrar pra cima: 10 repetições\n\nCorpo parado e cotovelo colado. Ficou leve? Garrafa de 2 litros ou com areia.", "#biceps #treinoemcasa #braco #semacademia #exercicioemcasa")

R("sete-mil-passos", ("FATO COM ESTUDO", "ESQUEÇA OS", "10 MIL PASSOS", "caminhar", "coral"), [
 X("caminhar", "Você não precisa de dez mil passos por dia!", top="10 MIL PASSOS?", nota="não precisa", em="passos"),
 NU("Uma revisão de dezenas de estudos comparou quem anda pouco com quem anda mais.", "Revisão de", "57 ESTUDOS", "sobre passos por dia", "Ding e colegas, Lancet Public Health, 2025", "dezenas", ex="caminhar"),
 B("Sete mil passos foram ligados a um risco de morte quarenta e sete por cento menor do que dois mil.", "Risco de morte", [("2 mil passos", 100, "maior"), ("7 mil passos", 53, "47% menor")], "Ding e colegas, 2025. Mostra ligação, não prova causa", ["sete", "quarenta"], parte="coracao"),
 N("Depois disso, o ganho continua, só que bem menor. Então respire: sete mil já é ótimo!", top="7 MIL É ÓTIMO", gesto="vibra", sofa="folgado", balao="Eu dou zero", bem="respire"),
 X("caminhar", "E se hoje você anda dois mil? Suba pra três. Cada mil passos contam.", top="ANDA POUCO?", nota="some mais mil", em="cada"),
 X("marcha", "Está chovendo? Marche na sala. Dez minutos dão uns mil passos.", top="CHOVEU? MARCHE", num="10 MINUTOS"),
 F("Comente quantos passos você deu hoje e siga a Treino na Sala!", top="QUANTOS PASSOS HOJE?", em="comente", bem="siga")],
 "Você sabia que 7 mil passos por dia já fazem muita diferença? 👟\n\nUma revisão de 57 estudos, de 2025, ligou 7 mil passos a um risco de morte 47% menor do que 2 mil. Passando disso, o ganho diminui. É uma ligação, não uma prova de causa.\n\nComo fazer: some mil passos ao que você já anda. Choveu? Marche 10 minutos na sala.\n\nQuantos passos você deu hoje? 👇", "#caminhada #passos #saude #treinoemcasa #vocesabia")

R("panturrilha-30-dias", ("DESAFIO 30 DIAS", "SEU SEGUNDO", "CORAÇÃO", "@panturrilha:feliz", "violeta"), [
 P("panturrilha", "Sabia que me chamam de segundo coração? Muito prazer, sou a sua panturrilha!", humor="feliz", top="SEGUNDO CORAÇÃO", balao="Muito prazer!", bem="prazer"),
 P("panturrilha", "A cada passo, eu aperto as veias e ajudo o sangue a subir de volta pro coração.", humor="feliz", top="EU BOMBEIO SANGUE", sofa="folgado", balao="Que preguiça", bem="sangue"),
 X("panturrilha", "O exercício é simples: suba na ponta dos pés, segure um segundo e desça devagar.", top="PONTA DO PÉ", nota="segure 1 segundo", em="segure"),
 X("panturrilha", "Semana um: três séries de dez. Semana dois: três de quinze.", semana=(2, "3 x 15")),
 X("panturrilha", "Semana três: três de vinte, sempre perto de uma parede.", semana=(3, "3 x 20")),
 X("panturrilha", "Semana quatro: duas séries de oito em cada perna, uma de cada vez.", semana=(4, "2 x 8 CADA")),
 N("Dá pra fazer escovando os dentes ou esperando o café!", top="ENQUANTO ESPERA", gesto="aponta", sofa="susto", balao="Até no café?!", bem="cafe"),
 P("panturrilha", "Uma perna inchada, quente e dolorida, de repente? Procure atendimento médico logo.", humor="dor", top="ATENÇÃO"),
 F("Salve o desafio e siga a Treino na Sala!", em="salve", bem="siga")],
 "Você sabia que a panturrilha é chamada de segundo coração? 🦵❤️\n\nQuando ela contrai, aperta as veias e ajuda o sangue a voltar.\n\nDesafio de 30 dias:\nSemana 1: 3 x 10\nSemana 2: 3 x 15\nSemana 3: 3 x 20\nSemana 4: 2 x 8 em cada perna\n\nPerna inchada, quente e dolorida de repente? Procure atendimento médico.", "#panturrilha #desafio30dias #treinoemcasa #circulacao #vocesabia")

R("treine-um-braco", ("PARECE MENTIRA", "TREINE SÓ", "UM BRAÇO", "@cerebro:feliz", "petroleo"), [
 X("rosca", "Se você treinar só um braço, o outro também fica mais forte. Parece mentira!", top="SÓ UM BRAÇO?", nota="os dois ganham", em="outro"),
 NU("Uma revisão de estudos mediu: o lado que ficou parado ganhou uns oito por cento de força.", "O lado parado ganhou", "+8%", "de força, em média", "Munn e colegas, 2004, revisão de estudos", "oito", parte="musculo"),
 P("cerebro", "Boa parte da explicação sou eu, o cérebro! Aprendo a mandar no movimento e uso isso dos dois lados.", humor="feliz", top="É O CÉREBRO!", balao="Fui eu!", bem="cerebro"),
 N("Isso interessa a quem está com um braço ou uma perna imobilizada, sempre com orientação do fisioterapeuta.", top="E NA LESÃO?", gesto="cintura", sofa="susto", balao="Nem assim para?", bem="sempre"),
 X("ponteUni", "E serve pra você: treine um lado de cada vez e descubra qual é o mais fraco.", top="QUAL É O FRACO?", nota="um lado de cada vez", em="lado"),
 X("afundoTras", "Comece sempre pelo lado fraco. Depois, faça o mesmo número no lado forte.", top="COMECE PELO FRACO", marca="certo", nota="mesmo número nos dois", em="mesmo"),
 F("Mande pra quem não vai acreditar e siga a Treino na Sala!", top="MANDE PRA ALGUÉM", em="mande", bem="siga")],
 "Você sabia que treinar só um braço também fortalece o outro? 🤯\n\nUma revisão de estudos encontrou um ganho médio de uns 8% de força no lado que ficou parado. O nome é educação cruzada, e boa parte vem do cérebro.\n\nComo usar: treine um lado de cada vez, comece pelo mais fraco e faça o mesmo número nos dois.", "#curiosidades #cerebro #treinoemcasa #forca #vocesabia")

R("erro-afundo", ("ERRADO x CERTO", "AFUNDO SEM", "CAIR", "afundo", "coral"), [
 X("afundoCurto", "Você perde o equilíbrio toda vez que faz afundo? A culpa pode ser deste erro!", top="PERDE O EQUILÍBRIO?", marca="erro", sofa="folgado", balao="Cai aqui!", bem="equilibrio"),
 D(("afundoCurto", "PASSO CURTO"), ("afundo", "PASSO LONGO"), "O passo é curto demais. Dê um passo longo e deixe os pés afastados, como em dois trilhos de trem.", "O ERRO", "longo"),
 X("afundo", "Depois, desça reto, como um elevador. Não vá pra frente.", top="DESÇA RETO", nota="como um elevador", em="elevador", marca="certo"),
 X("afundo", "O joelho de trás aponta pro chão, e o peso fica no pé da frente.", top="PESO NA FRENTE", nota="pé da frente", em="peso"),
 X("afundoTras", "Prefira começar com o passo pra trás. Costuma ser mais fácil de controlar.", top="PASSO PRA TRÁS", nota="mais fácil", em="facil"),
 X("afundoTras", "Três séries de oito em cada perna, com a mão na parede, se precisar.", top="COMECE ASSIM", num="3 x 8 CADA"),
 F("Salve pra acertar no próximo treino e siga a Treino na Sala!", em="salve", bem="siga", balao="Não caiu...")],
 "Você sabia que o passo curto é um dos motivos pra perder o equilíbrio no afundo? 🚂\n\nComo acertar:\nPasso longo e pés em dois trilhos.\nDesça reto, como um elevador.\nPeso no pé da frente.\n\nComece pelo afundo pra trás: 3 x 8 em cada perna, com a mão na parede se precisar.", "#afundo #pernas #errosnotreino #treinoemcasa #gluteos")

R("depois-dos-40", ("DEPOIS DOS 40", "5 EXERCÍCIOS", "ESSENCIAIS", "dobradica", "violeta"), [
 N("Passou dos quarenta? Estes cinco exercícios são pra você!", top="DEPOIS DOS 40", gesto="aponta", sofa="folgado", balao="Agora é descansar", bem="quarenta"),
 P("musculo", "Depois dos trinta, quem não treina vai perdendo músculo aos poucos. Mas dá pra virar esse jogo!", humor="triste", humor2="feliz", em2="mas", top="VIRE O JOGO"),
 X("sentarLevantar", "Um: sentar e levantar, pra ter pernas fortes.", top="1. SENTAR E LEVANTAR", num="3 x 10"),
 X("dobradica", "Dois: terra com mochila, pra treinar o jeito de pegar peso do chão.", top="2. TERRA COM MOCHILA", num="3 x 10"),
 X("remada", "Três: remada, pra fortalecer as costas.", top="3. REMADA", num="3 x 10"),
 X("flexaoSofa", "Quatro: flexão no sofá, pra peito e braços.", top="4. FLEXÃO NO SOFÁ", num="3 x 8"),
 X("equilibrio", "Cinco: equilíbrio num pé só, pra ajudar a evitar quedas lá na frente.", top="5. EQUILÍBRIO", num="30 s CADA"),
 N("Duas ou três vezes por semana já bastam pra começar. Tem alguma doença? Fale com seu médico antes.", top="2 A 3x POR SEMANA", gesto="forte"),
 F("Mande pra quem já passou dos quarenta e siga a Treino na Sala!", top="MANDE PRA ELES", em="mande", bem="siga")],
 "Você sabia que, a partir dos 30, quem não treina perde músculo a cada década? 📉\n\nCinco exercícios pra virar o jogo:\n1. Sentar e levantar: 3 x 10\n2. Terra com mochila: 3 x 10\n3. Remada: 3 x 10\n4. Flexão no sofá: 3 x 8\n5. Um pé só: 30 segundos cada\n\n2 a 3 vezes por semana. Tem alguma doença? Fale com seu médico antes.", "#40mais #treinoemcasa #forca #saude #envelhecerbem")
