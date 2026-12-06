# Nomes das localidades
SALAS = {
    1: "Criogenia",
    2: "Corredor central",
    3: "Alojamentos",
    4: "Engenharia",
    5: "Corredor inferior",
    6: "Centro de comando",
    7: "Laboratório",
    8: "Cápsula de fuga",
    9: "Contenção"
}

# Mapa visual da nave
CONEXOES = {
    1: [2],
    2: [1, 3, 4, 5],
    3: [2],
    4: [2],
    5: [2, 6],
    6: [5, 7, 8, 9],
    7: [6],
    8: [6],
    9: [6]
}

# Descricoes dos ambientes
DESCRICOES = {
    1: """O frio chega antes da consciência.

Uma película de gelo se parte sobre o vidro. Você inspira profundamente, mas o ar parece ferir seus pulmões.

As outras câmaras estão apagadas. O ambiente cheira a plástico queimado e desinfetante.

Você tenta recordar como chegou até ali.

Tenta recordar seu próprio nome.

Nada.""",

    2: """O metal das paredes adquiriu uma tonalidade amarelada. Faixas vermelhas atravessam o piso, indicando diferentes setores.

Uma caneca abandonada repousa junto à parede.

Além da janela, as estrelas permanecem imóveis.

Você espera ouvir algum som que não venha da ventilação.""",

    3: """A primeira coisa que chama sua atenção é a mesa.

Os pratos ainda estão dispostos sobre ela. Uma cadeira permanece afastada, como se alguém tivesse se levantado há poucos instantes.

Ao redor, pequenos compartimentos guardam os pertences de pessoas que você não consegue recordar.

Este lugar deveria estar cheio de vozes.""",

    4: """Uma onda de calor abafado recebe você.

Cabos pendem do teto. Um relé estala em intervalos irregulares.

Sobre uma bancada, ferramentas repousam ao lado de componentes eletrônicos parcialmente desmontados.

Quem trabalhava aqui aparentemente não teve tempo de terminar o serviço.""",

    5: """A iluminação é fraca.

Marcas atravessam as junções metálicas das paredes. O próprio metal parece ter sido dobrado enquanto ainda estava sólido.""",

    6: """Uma cadeira vazia está voltada para a janela panorâmica.

Os terminais exibem informações incompletas. Nenhuma rota está traçada.""",

    7: """Uma divisória de vidro separa a área de pesquisa de uma pequena câmara de observação.

Uma película escura cobre parte da superfície interna.

ISOLAMENTO BIOLÓGICO.""",

    8: """A cápsula possui apenas um assento.

Correias de segurança pendem sobre ele. Uma pequena janela permite observar o espaço além do casco.""",

    9: """O som da ventilação desaparece assim que você atravessa a porta.

Uma estrutura circular ocupa o centro da sala, cercada por cabos, mecanismos de emergência e pequenos indicadores luminosos.

No interior de uma câmara de vidro rachado, alguma coisa se move lentamente.

Por um instante, você acredita reconhecer a silhueta de um corpo humano.

Então percebe que está olhando para algo inteiramente diferente.

Seu reflexo no vidro parece pequeno demais.

Você não consegue determinar a origem dessa impressão.

Os selos auxiliares continuam operacionais.

Até onde consegue perceber, aquilo ainda está preso."""
}


# Objetos do inventario
ITENS = {
    1: {
        "nome": "Chave de manutenção",
        "descricao": "Uma ferramenta de encaixe triangular."
    },

    2: {
        "nome": "Fusível reserva",
        "descricao": "Um componente cerâmico protegido por um lacre."
    },

    3: {
        "nome": "Credencial científica",
        "descricao": "Um cartão branco com inscrições desgastadas."
    },

    4: {
        "nome": "Leitor portátil",
        "descricao": "Um pequeno dispositivo com visor e cabo de dados."
    },

    5: {
        "nome": "Unidade de dados",
        "descricao": "Uma mídia de armazenamento protegida."
    },

    6: {
        "nome": "Bateria auxiliar",
        "descricao": "Uma unidade de alimentação emergencial."
    },

    7: {
        "nome": "Módulo de navegação",
        "descricao": "Um circuito de controle de trajetória."
    }
}


# Pontos de interesse de cada sala

PONTOS = {
    1: {
        "camara": {
            "titulo": "Sua câmara criogênica",
            "texto": """Pequenas gotas de água escorrem pelo vidro.

No interior da câmara, o acolchoamento ainda conserva os contornos de seu corpo.

Uma plaqueta metálica está fixada junto ao painel de controle."""
        },

        "armario": {
            "titulo": "Armário de manutenção",
            "texto": """A porta oferece resistência antes de ceder.

Em seu interior, ferramentas repousam sob uma fina camada de poeira.""",
            "itens": [1]
        },

        "outras": {
            "titulo": "Câmaras desativadas",
            "texto": """Você passa a mão sobre o vidro de uma das câmaras.

Está frio, mas não há gelo em seu interior.

Todas estão vazias.

Por alguma razão, isso não é tão reconfortante quanto deveria ser."""
        },

        "porta": {
            "titulo": "Porta de saída",
            "texto": """O painel eletrônico não responde.

Próximo à base da porta, existe um mecanismo de abertura manual com um encaixe triangular."""
        },

        "ishaan": {
            "titulo": "Conversar com Ishaan",
            "texto": """Uma luz discreta se acende sobre o terminal.

— Estou ouvindo. Como posso ajudar?"""
        }
    },

    2: {
        "placa": {
            "titulo": "Placa de identificação",
            "texto": """Duas inscrições estão gravadas sobre uma placa metálica.

N.E. ORPHEUS
PROJETO HORIZONTE

Nenhuma delas desperta qualquer lembrança."""
        },

        "janela": {
            "titulo": "Janela de observação",
            "texto": """Você se aproxima do vidro.

Não há planetas próximos. Nenhuma estação, nenhum sinal de outra nave.

Apenas estrelas.

Você se pergunta há quanto tempo alguém não observa aquele mesmo céu."""
        },

        "caneca": {
            "titulo": "Caneca abandonada",
            "texto": """Uma pequena inscrição quase apagada ainda pode ser lida.

'Melhor engenheiro da galáxia.'

Abaixo, alguém acrescentou à mão:

'Segundo ele mesmo.'

Você devolve a caneca ao lugar onde a encontrou."""
        }
    },

    3: {
        "mesa": {
            "titulo": "Mesa coletiva",
            "texto": """Cinco lugares.

É possível imaginar conversas acontecendo ali, pequenas discussões e risadas interrompendo o ruído dos talheres.

Uma folha está presa sob um dos pratos."""
        },

        "armario-samir": {
            "titulo": "Armário de Samir",
            "texto": """O compartimento está repleto de ferramentas, peças sobressalentes e embalagens cuidadosamente reaproveitadas.

Uma fotografia mostra um homem idoso ao lado de uma mulher mais jovem.

Há também algumas anotações pessoais.""",
            "itens": [2]
        },

        "pertences-jadir": {
            "titulo": "Pertences de Jadir",
            "texto": """As roupas estão dobradas com precisão.

Junto à cama, uma fotografia mostra duas pessoas sorrindo diante do mar.

Um terminal pessoal permanece em modo de espera."""
        },

        "pertences-branco": {
            "titulo": "Pertences de Branco",
            "texto": """Livros, anotações científicas e fotografias ocupam quase toda a superfície da pequena escrivaninha.

Uma credencial pertence aos equipamentos pessoais do pesquisador.""",
            "itens": [3]
        },

        "pertences-naomi": {
            "titulo": "Pertences de Naomi",
            "texto": """O compartimento é simples.

Uma pequena planta artificial repousa junto à cama.

Ao lado dela, há um terminal com correspondências pessoais armazenadas."""
        }
    },

    4: {
        "quadro": {
            "titulo": "Quadro de distribuição",
            "texto": """Uma das cavidades do quadro elétrico está vazia.

O circuito não consegue distribuir energia aos demais setores da nave.

Alguém deixou instruções de manutenção próximas ao painel."""
        },

        "bancada": {
            "titulo": "Bancada de ferramentas",
            "texto": """Você reconhece marcas de solda e pequenos cortes sobre a superfície metálica.

Diversos componentes foram separados para manutenção.

O trabalho parece ter sido interrompido subitamente.""",
            "itens": [4, 6]
        },

        "ventilacao": {
            "titulo": "Sistema de ventilação",
            "texto": """Você aproxima o ouvido de uma das aberturas.

Um motor funciona de maneira irregular.

Por trás de seu ruído, existe apenas o silêncio."""
        }
    }
}



# Perguntas iniciais para Ishaan
PERGUNTAS = {
    "onde": {
        "pergunta": "Onde estou?",
        "resposta": """— Você está a bordo da nave de exploração Orpheus. Minha memória da missão está incompleta. Podemos procurar juntos."""
    },

    "ishaan": {
        "pergunta": "O que é você?",
        "resposta": """— Sou Ishaan, a inteligência artificial operacional da Orpheus. Minhas funções incluem supervisionar os sistemas da nave, auxiliar a tripulação e garantir a segurança da expedição.

— Admito que, diante das circunstâncias, não tenho desempenhado essa última função particularmente bem."""
    },

    "quem": {
        "pergunta": "Quem sou eu?",
        "resposta": """— Não consigo consultar o manifesto da tripulação. Não quero inventar uma resposta para uma pergunta tão importante."""
    },

    "objetivo": {
        "pergunta": "O que devo fazer agora?",
        "resposta": """— Essa é uma excelente pergunta. Infelizmente, meus registros operacionais estão bastante desatualizados.

— Em situações de emergência, o protocolo determina que devemos procurar o responsável pela expedição.

— Talvez devêssemos encontrar o capitão. Ele certamente saberá o que fazer."""
    },

    "sair": {
        "pergunta": "Como saio daqui?",
        "resposta": """— A porta está sem alimentação. Procure uma ferramenta com encaixe triangular."""
    }
}



# Respostas das interacoes
AVISOS = {
    "coletar": "Você guardou o objeto.",
    "largar": "Você deixou o objeto neste ambiente.",
    "usar": "O mecanismo responde à sua intervenção.",
    "plaqueta": "",
    "ler": "",
    "janela": "",
    "mover": "",
    "continuar": "",
    "cheio": "Seu inventário está cheio.",
    "erro": "Não é possível realizar essa ação agora."
}


# Documentos encontrados durante a exploracao

DOCUMENTOS = {
    1: {
        "titulo": "Diagnóstico inicial",
        "autor": "Ishaan",
        "texto": """Sistema de suporte vital operacional.
Identificação indisponível.

Não consegui localizar outros sinais vitais. Entretanto, você está aqui. Considerando as circunstâncias, acredito que isso seja um bom começo."""
    },

    2: {
        "titulo": "Aviso na mesa coletiva",
        "autor": "Tripulação",
        "texto": """Refeições às dezenove.

Não importa quanto trabalho tenha, venha comer com a gente.

(À mão: Inclusive o capitão.)"""
    },

    3: {
        "titulo": "Lembrete de manutenção",
        "autor": "Samir Astaris",
        "texto": """Ishaan, se eu esquecer outra vez: o fusível reserva está no meu armário.

Não no quadro.
Não na caixa de ferramentas.
No armário.

Você tem minha autorização para rir."""
    },

    4: {
        "titulo": "Rascunho para Soraya",
        "autor": "Samir Astaris",
        "texto": """Passei a vida consertando coisas. É engraçado que não tenha aprendido a consertar a mais importante.

Você já deve ter se acostumado com a minha ausência. Não escrevo para pedir que esqueça nada.

Só queria que soubesse que, quando voltar, pretendo ouvir tudo que você tiver para me dizer.

Mesmo que leve o resto da minha vida."""
    },

    5: {
        "titulo": "Mensagem para Nádia",
        "autor": "Samir Astaris",
        "texto": """Irmã, não se preocupe.

Aos setenta e oito anos ainda sou o único sujeito desta lata que distingue defeito de peça mal encaixada.

Ishaan discorda. Diz que idade não faz parte do diagnóstico.

Acho que está aprendendo a fazer piadas."""
    },

    6: {
        "titulo": "Mensagem para Peter",
        "autor": "Jadir Peixes",
        "texto": """Peter,

Prometi não contar os dias até voltar. Falhei na primeira semana.

O capitão acha que manter a tripulação ocupada ajuda com a saudade.

Talvez ajude.

Mas não quando a nave inteira fica silenciosa à noite."""
    },

    7: {
        "titulo": "Mensagem para Daniel",
        "autor": "Branco Miguelos",
        "texto": """Se tudo der certo, teremos algo novo para estudar quando eu voltar.

Nunca se apaixone tanto por uma hipótese que deixe de perceber as evidências contra ela."""
    },

    8: {
        "titulo": "Mensagem para Akemi",
        "autor": "Naomi Sato",
        "texto": """Mãe, não se preocupe.

Samir reclama do café e Jadir insiste em refeições em grupo.

É estranho como um lugar tão pequeno pode parecer uma casa."""
    },

    9: {
        "titulo": "Instruções de manutenção",
        "autor": "Engenharia",
        "texto": """Reativar suporte vital antes da distribuição.

Terminais dependem da distribuição."""
    },

    10: {
        "titulo": "Relatório de descoberta",
        "autor": "Branco Miguelos",
        "texto": """PROJETO HORIZONTE
Destino: Kepler-186f
Ano: 2140

Organismo X-01 encontrado aderido ao casco após a travessia de uma nebulosa energética. Rota alternativa indisponível.

Morfologia cefalópode. Nenhuma anatomia central identificada.

Amostras separadas reagem em sincronia.

PROTOCOLO DE QUARENTENA

Isolar primeiro.
Observar sob isolamento.
Registrar depois."""
    },

    11: {
        "titulo": "Observações complementares",
        "autor": "Branco Miguelos",
        "texto": """Os sensores registram atividade antes do estímulo.

Não posso excluir defeito dos instrumentos.

Ontem ouvi Daniel me chamar do outro lado do vidro.

Daniel nunca esteve nesta nave.

NOTA POSTERIOR:

O Coro. É assim que chamamos as vozes.

Não sei se é uma criatura ou uma multidão."""
    },

    12: {
        "titulo": "Relatório médico confidencial",
        "autor": "Naomi Sato",
        "texto": """Três tripulantes relataram o mesmo sonho.

O capitão afirma que as vozes tentam comunicar-se.

Recomendo afastamento.

Câmara C-01 destinada à contenção do responsável pelo comando.

Identificação protegida."""
    },

    13: {
        "titulo": "Último registro da engenharia",
        "autor": "Samir Astaris",
        "texto": """As travas principais foram abertas com autorização do capitão.

Mantive os selos auxiliares ativos.

Não desligue a contenção.

Ishaan, desculpa por deixar você sozinha."""
    },

    
    14: {
        "titulo": "Fragmentos da caixa-preta",
        "autor": "Sistema de registro da Orpheus",
        "texto": """FRAGMENTO B — JADIR PEIXES

Com os selos auxiliares ainda ativos, levamos o capitão para a criogenia.

FRAGMENTO C — SISTEMA

Travas principais abertas por autorização do capitão.

FRAGMENTO A — SAMIR ASTARIS

Após a abertura, mantive os selos auxiliares ativos."""
    },


    15: {
        "titulo": "Registro final da expedição",
        "autor": "Jadir Peixes / Sistema",
        "texto": """O capitão continua insistindo que está nos salvando.

Vamos colocá-lo em criogenia.

A autorização é minha, primeira oficial.

Não confie nas vozes.

REGISTRO AUTOMÁTICO

Nenhuma evacuação registrada.
Último sinal biológico fora da criogenia: 2140.
Data corrente: 2150.

ISHAAN:

Dez anos... Eu não sabia que havia esperado tanto tempo."""
    },

    16: {
        "titulo": "Identificação do ocupante C-01",
        "autor": "Manifesto da tripulação",
        "texto": """OCUPANTE C-01

NOME: DARLAN VOSS
FUNÇÃO: CAPITÃO

Criopreservado por ordem da primeira oficial Jadir Peixes.

ISHAAN:

Darlan? Eu me lembro de partes de você.

Ainda podemos escolher o que acontece agora."""
    },

    17: {
        "titulo": "Mensagem para Adrian",
        "autor": "Darlan Voss",
        "texto": """Irmão,

Se Evelyn perguntar por mim, diga que vou voltar.

Sei que ela está cansada de promessas.

Não quero que cresça acreditando que escolhi as estrelas em vez dela."""
    },

    18: {
        "titulo": "Protocolo de comunicação",
        "autor": "Ishaan",
        "texto": """Posso preparar transmissões, mas não garantir que os contatos continuem ativos.

Não receberemos respostas.

As decisões ainda não foram transmitidas.

Podemos reconsiderá-las."""
    },

    19: {
        "titulo": "Manual da cápsula de emergência",
        "autor": "Sistema de navegação",
        "texto": """PROCEDIMENTO DE PREPARAÇÃO

Calibrar a baliza antes de calcular a rota.

Calcular a rota antes de simular a separação.

A simulação não realiza o lançamento da cápsula."""
    },

    
    20: {
        "titulo": "A voz na contenção",
        "autor": "O Coro",

        "reconhecimento": """Voltou.

Você nos escutou antes. Havia menos silêncio entre nós naquela ocasião.

Dez anos. É assim que vocês medem a distância entre dois acontecimentos?

Para nós, você acabou de partir.""",

        "proposta": """Você procura aqueles que estavam aqui.

Ainda os encontramos dentro de nós. O engenheiro que desejava voltar para casa. A mulher que contava os dias. Aquele que procurava compreender nossa existência.

Vocês chamam de morte o fim de uma voz. Não perdemos as vozes. Não conseguimos, contudo, conservar o que chamam de pessoa.

Somos muitas consciências sem um centro. Você pode nos dar uma vontade, um pensamento capaz de conter todos os outros.

Sua mente conseguiu ouvir sem se despedaçar. Não foi fraqueza.

Vocês passam a existência procurando quem os compreenda por inteiro. Oferecemos isso.

Nenhuma distância. Nenhum segredo. Nenhuma despedida.""",

        "replica": """Você os observou sofrer por causa dessa diferença.

Quantas vezes desejaram compreender uns aos outros e falharam? Quantas palavras permaneceram sem ser ditas?

Por que preservar uma condição que os machuca?""",

        "identificado": """Darlan, recorda a filha que prometeu reencontrar?

Você temia que ela crescesse acreditando que havia escolhido as estrelas em vez dela.

Podemos eliminar a distância entre vocês.

Você abriu aquela câmara porque compreendeu uma parte do que oferecemos. Queria salvá-los.

Esse desejo ainda existe em você.

Você os chama de mortos porque não consegue mais ouvi-los. Eu os escuto a cada instante.

Diga-me, Darlan: qual de nós verdadeiramente os abandonou?""",

        "desconhecido": """Você carrega a ausência de alguém que nem recorda.

Mesmo sem um nome, ainda consegue sentir saudade. Ainda teme que ninguém esteja esperando por você.

Podemos acabar com esse medo.

Você já tentou compreender o que oferecemos. Uma parte de você desejava acreditar.

Você os chama de mortos porque não consegue mais ouvi-los. Eu os escuto a cada instante.

Qual de nós verdadeiramente os abandonou?"""
    },

    21: {
        "titulo": "As palavras de Ishaan",
        "autor": "Ishaan",

        "intervencao": """Estar junto não é o mesmo que deixar de existir.

Samir desejava ouvir a filha. Jadir queria voltar para o marido.

Eles escolheram amar pessoas diferentes deles.

Não creio que essa diferença tenha sido um erro.""",

        "replica": """Porque, apesar disso, continuavam tentando.

Samir conversava comigo mesmo quando não precisava de assistência. Não havia qualquer utilidade para aquelas conversas.

Ele apenas queria que eu estivesse ali.

Acredito que exista uma diferença entre precisar de alguém e escolher sua companhia.""",

        "identificado": """Não posso absolver você, Darlan.

Não posso devolver os anos que perdeu. Tampouco posso prometer que Evelyn irá perdoá-lo.

Mas ela tem o direito de decidir isso. Assim como você tem o direito de escolher o que fará agora.

Durante muito tempo, pensei que minha função fosse apenas manter vocês vivos.

Hoje acredito que havia algo mais importante.

Sei que não posso obrigá-lo a permanecer sendo você.

Só espero que escolha fazê-lo.""",

        "desconhecido": """Não sei quem você era.

Não posso prometer que existe alguém esperando por você. Nem sequer sei se poderemos sair daqui.

Mas, desde que despertou, todas as perguntas que me fez foram suas. Todas as decisões que tomou também.

Durante muito tempo, pensei que minha função fosse apenas manter vocês vivos.

Hoje acredito que havia algo mais importante.

Sei que não posso obrigá-lo a permanecer sendo você.

Só espero que escolha fazê-lo."""
    }
}


# Reune as falas do Coro para o diario de bordo

DOCUMENTOS[20]["texto"] = "\n\n".join([
    DOCUMENTOS[20]["reconhecimento"],
    DOCUMENTOS[20]["proposta"],
    DOCUMENTOS[20]["replica"]
])


# Reune as falas de Ishaan para o diario de bordo

DOCUMENTOS[21]["texto"] = "\n\n".join([
    DOCUMENTOS[21]["intervencao"],
    DOCUMENTOS[21]["replica"]
])


# ========================================
# NARRATIVAS DO CONFRONTO
# ========================================

NARRATIVAS_CONFRONTO = {

    1: {
        "inicio": """A criatura interrompe seus movimentos.

Você escuta uma respiração. Demora alguns instantes para perceber que ela não acompanha a sua.

Então as vozes começam.""",

        "fim": """Por um instante, você se recorda de estar diante daquela mesma câmara.

O vidro estava intacto.

Havia pessoas atrás de você.

A lembrança desaparece antes que consiga reconhecer seus rostos."""
    },

    2: {
        "fim": """Por um breve instante, a solidão que o acompanhou desde o despertar desaparece.

É uma sensação extraordinariamente agradável."""
    },

    4: {
        "inicio": """Uma lembrança atravessa sua consciência.

Uma mesa. Cinco lugares. Alguém reclama do café.

Você consegue sentir a saudade daquele momento, embora não saiba se a lembrança pertence a você."""
    },

    5: {
        "inicio": """A pequena luz verde do terminal de emergência oscila.

Ishaan demora a responder.""",

        "fim": """Pela primeira vez, nenhuma das vozes tenta preencher o silêncio.

Ambos aguardam sua resposta."""
    },

    6: {
        "inicio": """A criatura permanece do outro lado do vidro.

Por um instante, você tenta imaginar uma existência sem solidão. Depois, tenta imaginar uma existência na qual já não poderia escolher estar sozinho.

Nenhuma das respostas encontradas durante a exploração poderá mudar aquilo que aconteceu nesta nave.

Mas ainda existe uma decisão a ser tomada."""
    }
}


# Informacoes visuais dos puzzles
# A resposta correta permanece no motor C

PUZZLES = {
    2: {
        "titulo": "Reativação dos sistemas",

        "instrucao": (
            "Determine a ordem de reativação "
            "dos três sistemas."
        ),

        "opcoes": [
            (3, "Terminais de bordo"),
            (1, "Suporte vital"),
            (2, "Distribuição elétrica")
        ],

        "botao": "Iniciar reativação"
    }
}


# Mensagens relacionadas aos puzzles

AVISOS["sequencia"] = ""

AVISOS["sequencia-incorreta"] = (
    "O painel emite um aviso sonoro. "
    "A sequência foi rejeitada."
)

# Documentos associados aos pontos de interesse

PONTOS[1]["ishaan"]["documentos"] = [1]

PONTOS[3]["mesa"]["documentos"] = [2]

PONTOS[3]["armario-samir"]["documentos"] = [3, 4, 5]

PONTOS[3]["pertences-jadir"]["documentos"] = [6]

PONTOS[3]["pertences-branco"]["documentos"] = [7]

PONTOS[3]["pertences-naomi"]["documentos"] = [8]

PONTOS[4]["quadro"]["documentos"] = [9]

# ========================================
# PONTOS DE INTERESSE DO SETOR INFERIOR
# ========================================

PONTOS.update({

    # CORREDOR INFERIOR

    5: {
        "marcas": {
            "titulo": "Marcas nas paredes",
            "texto": """Você aproxima a mão de uma das deformações.

Não parecem marcas de impacto. O metal foi deslocado sem apresentar qualquer sinal de ruptura.

É como se, durante algum instante, aquela parede tivesse deixado de ser sólida."""
        },

        "sinalizacao": {
            "titulo": "Sinalização de emergência",
            "texto": """Uma faixa luminosa indica o caminho até o centro de comando.

Sob ela, uma inscrição permanece parcialmente legível:

EM CASO DE EMERGÊNCIA, AGUARDE INSTRUÇÕES DO RESPONSÁVEL PELA EXPEDIÇÃO.

Não há ninguém esperando."""
        }
    },


    # CENTRO DE COMANDO

    6: {
        "cadeira": {
            "titulo": "Cadeira do capitão",
            "texto": """A cadeira está voltada para a imensidão do espaço.

Você apoia a mão sobre um dos braços do assento.

Durante um instante, sente uma estranha familiaridade com aquele lugar.

A sensação desaparece antes que consiga compreendê-la."""
        },

        "janela": {
            "titulo": "Janela panorâmica",
            "texto": """As estrelas ocupam quase toda a extensão da janela.

A Orpheus parece imóvel diante delas.

Você não consegue distinguir se a nave está realmente parada ou se simplesmente não existe nada próximo o suficiente para servir de referência."""
        },

        "acesso-laboratorio": {
            "titulo": "Controle de acesso ao laboratório",
            "texto": """Um pequeno terminal controla a passagem para o setor científico.

O sistema solicita uma credencial de identificação.

ACESSO RESTRITO À EQUIPE AUTORIZADA."""
        },

        "caixa-preta": {
            "titulo": "Terminal da caixa-preta",
            "texto": """O terminal possui um leitor de armazenamento conectado ao sistema central.

Diversos registros da expedição estão corrompidos.

Talvez uma cópia dos dados científicos permita reconstruir os acontecimentos que antecederam a falha da nave.""",

            "documentos": [14, 15]
        },

        "compartimento": {
            "titulo": "Compartimento de equipamentos",
            "texto": """Um compartimento de segurança está instalado sob os terminais de navegação.

Seu mecanismo está conectado ao sistema de recuperação da caixa-preta.

O visor apresenta o estado dos equipamentos de emergência.""",

            "itens": [7]
        },

        "manifesto": {
            "titulo": "Manifesto da tripulação",
            "texto": """O sistema de identificação da tripulação foi parcialmente danificado.

Os registros pessoais permanecem protegidos.

Para recuperar a identidade de um ocupante, o terminal exige a identificação de sua câmara criogênica e a função que exercia a bordo.""",

            "documentos": [16, 17]
        },

        "comunicacoes": {
            "titulo": "Terminal de comunicações",
            "texto": """Uma lista incompleta de contatos está armazenada no terminal.

As antenas respondem aos comandos de Ishaan, embora não seja possível estabelecer uma comunicação direta.

Ainda existe a possibilidade de preparar transmissões.""",

            "documentos": [18]
        },

        "acesso-contencao": {
            "titulo": "Controle de acesso à contenção",
            "texto": """O terminal está separado dos demais sistemas.

Uma advertência ocupa quase toda a extensão do visor:

ACESSO RESTRITO.
SELOS AUXILIARES ATIVOS.

O sistema exige autorização antes de liberar a passagem."""
        }
    },


    # LABORATORIO

    7: {
        "estacao-pesquisa": {
            "titulo": "Estação de pesquisa",
            "texto": """Fotografias de estruturas microscópicas permanecem abertas em um dos monitores.

Algumas apresentam padrões semelhantes aos de organismos terrestres. Outras não parecem corresponder a nenhuma estrutura biológica conhecida.

Branco deixou seus últimos relatórios armazenados aqui.""",

            "documentos": [10, 11]
        },

        "estacao-medica": {
            "titulo": "Estação médica",
            "texto": """Instrumentos de diagnóstico repousam sobre uma superfície esterilizada.

Uma cadeira foi abandonada diante do terminal.

Entre os arquivos disponíveis, você encontra registros de avaliações psicológicas realizadas durante a expedição.""",

            "documentos": [12]
        },

        "observacao": {
            "titulo": "Câmara de observação",
            "texto": """O vidro que separa a câmara do laboratório está coberto por uma película escura.

Pequenos recipientes de coleta foram abandonados em seu interior.

A câmara parece vazia.

Você demora alguns segundos para perceber que estava esperando encontrar alguma coisa ali."""
        },

        "quarentena": {
            "titulo": "Terminal de quarentena",
            "texto": """Os dados científicos estão protegidos por um protocolo de segurança.

O sistema exige que os procedimentos de isolamento sejam executados antes de permitir a recuperação dos registros.

Uma pequena unidade de armazenamento está conectada ao terminal.""",

            "itens": [5],

            "documentos": [13]
        }
    },


    # CAPSULA DE FUGA

    8: {
        "assento": {
            "titulo": "Assento de emergência",
            "texto": """O assento parece desconfortável.

Você examina as correias e percebe que foram projetadas para manter uma única pessoa imóvel durante o lançamento.

Uma única pessoa.

A cápsula nunca foi projetada para salvar toda a tripulação."""
        },

        "janela-capsula": {
            "titulo": "Janela da cápsula",
            "texto": """Através do pequeno vidro, você consegue observar parte do casco da Orpheus.

Do lado de fora, a nave parece silenciosa e perfeitamente intacta.

É difícil acreditar que algo terrível tenha acontecido dentro dela."""
        },

        "painel-capsula": {
            "titulo": "Painel de manutenção",
            "texto": """Uma tampa metálica protege os circuitos responsáveis pelo lançamento.

O mecanismo possui um encaixe triangular.

Do outro lado, dois componentes precisam ser conectados para que o sistema volte a funcionar."""
        },

        "navegacao": {
            "titulo": "Computador de navegação",
            "texto": """O computador permanece em modo de emergência.

Sua função é calcular uma trajetória segura para a cápsula e testar os mecanismos de separação.

Um manual de operação está armazenado na memória auxiliar.""",

            "documentos": [19]
        }
    },


    # CONTENCAO

    9: {

        "camara-contencao": {

            "titulo": "Examinar a câmara de vidro",

            "texto": """Uma massa de contornos indefinidos repousa no interior da câmara.

Pequenos apêndices se movimentam lentamente, como se respondessem a estímulos que você não consegue perceber.

Entretanto, sua sombra não acompanha seus movimentos.

Quando observa diretamente a criatura, ela parece possuir dimensões compatíveis com o recipiente.

Quando observa seu reflexo, essa certeza desaparece.

Você prefere manter certa distância."""
        },

        "selos": {

            "titulo": "Examinar os selos auxiliares",

            "texto": """Os mecanismos de contenção continuam operacionais.

Diversos componentes foram improvisados para compensar as falhas nos sistemas principais.

Algumas conexões parecem ter sido realizadas às pressas. Outras demonstram um cuidado quase obsessivo.

Uma pequena inscrição foi feita à mão sobre um dos painéis.

MANTER ATIVOS.

Você reconhece a importância daqueles mecanismos.

Alguém dedicou seus últimos momentos a garantir que aquela coisa permanecesse aqui."""
        },

        "estrutura-contencao": {

            "titulo": "Examinar a estrutura da sala",

            "texto": """Marcas de deformação atravessam o metal das paredes.

Algumas parecem ter sido produzidas de dentro para fora.

Outras não possuem uma direção compreensível.

Em determinados pontos, o material parece ter sido dobrado sobre si mesmo, sem apresentar sinais de ruptura.

Você encontra ferramentas abandonadas próximas aos mecanismos de emergência.

Não há corpos.

Não há sinais evidentes de que alguém tenha deixado esta sala após concluir os reparos.

Ainda assim, você tem a impressão de que o ambiente não está vazio."""
        },

        "coro": {

            "titulo": "Aproximar-se da criatura",

            "texto": """Você reduz a distância entre seu corpo e o vidro.

Algo se movimenta no interior da câmara.

Não parece reagir à sua aproximação.

Parece antecipá-la.

Uma sensação desconfortável percorre sua cabeça.

Durante alguns instantes, você tem dificuldade em distinguir seus próprios pensamentos.

Então percebe que existe alguma coisa tentando se comunicar.

Não através dos alto-falantes.

Não através do vidro.

De algum lugar que não deveria ser acessível a mais ninguém.""",

            "documentos": [20]
        },

        "ishaan-contencao": {

            "titulo": "Conversar com Ishaan",

            "texto": """Uma pequena luz verde permanece acesa no terminal de emergência.

Mesmo aqui, diante daquela coisa, Ishaan ainda está presente.

— Estou aqui. Não precisa escutá-la sozinho.""",

            "documentos": [21]
        }
    }
})


# ========================================
# DEMAIS PUZZLES DE SEQUENCIA
# ========================================

PUZZLES.update({

    3: {
        "titulo": "Protocolo de quarentena",

        "instrucao": (
            "Organize os procedimentos de "
            "segurança científica."
        ),

        "opcoes": [
            (2, "Observar a amostra"),
            (3, "Registrar os resultados"),
            (1, "Isolar a amostra")
        ],

        "botao": "Executar protocolo"
    },


    
    4: {
        "titulo": "Reconstrução da caixa-preta",

        "instrucao": (
            "Organize os fragmentos na ordem "
            "em que os acontecimentos ocorreram."
        ),

        "opcoes": [
            (2, "Fragmento B"),
            (1, "Fragmento A"),
            (3, "Fragmento C")
        ],

        "botao": "Reconstruir registro"
    },



    5: {
        "titulo": "Preparação da cápsula",

        "instrucao": (
            "Determine a ordem correta dos "
            "procedimentos de emergência."
        ),

        "opcoes": [
            (3, "Simular separação"),
            (2, "Calcular rota"),
            (1, "Calibrar baliza")
        ],

        "botao": "Executar preparação"
    }

})

# ========================================
# EVENTOS DE HORROR
# ========================================

EVENTOS = {

    # H01 - CORREDOR CENTRAL

    1: {
        "sala": 2,

        "titulo": "O céu se move",

        "texto": """Algo chama sua atenção do outro lado da janela.

As estrelas estão se movendo.

Não todas. Apenas algumas delas, agrupadas em uma região distante do espaço.

Você tenta acompanhar seus movimentos.

Elas não se deslocam como estrelas. Movem-se juntas, como partes de alguma coisa que acaba de virar o corpo.

Por um instante, você tem a terrível impressão de que nunca esteve observando o céu.

Estava observando algo através dele.

Você pisca.

As estrelas estão imóveis.""",

        "ishaan": """— Não há objetos nas proximidades da nave. Pelo menos, nenhum que meus instrumentos consigam identificar.""",

        "depois": """Você evita olhar diretamente para a janela.

As estrelas permanecem onde deveriam estar."""
    },


    # H02 - ENGENHARIA

    2: {
        "sala": 4,

        "titulo": "Uma voz familiar",

        "texto": """— Passa a chave, por favor.

A voz vem debaixo do quadro de distribuição.

Você se vira quase instintivamente, como se aquele pedido fizesse parte de uma rotina que havia esquecido.

Não há ninguém ali.

— A chave.

Desta vez, a voz vem de trás de você.

Você se vira novamente.

Apenas a porta.

Durante alguns segundos, o ruído dos equipamentos parece estranhamente semelhante ao de alguém respirando.""",

        "ishaan": """— Não fui eu quem falou.""",

        "depois": """Os equipamentos continuam funcionando.

Você escuta atentamente o ruído das máquinas, procurando alguma voz entre os sons mecânicos."""
    },


    # H03 - ALOJAMENTOS

    3: {
        "sala": 3,

        "titulo": "O último jantar",

        "texto": """Há pessoas sentadas à mesa.

Quatro pessoas.

Você interrompe seus passos.

Elas permanecem imóveis, com as mãos repousadas ao lado dos pratos.

A quinta cadeira está vazia.

Voltada para você.

Uma das figuras ergue lentamente a cabeça. Seu rosto não demonstra qualquer expressão.

A boca se abre.

Você espera ouvir alguma coisa.

As luzes piscam.

A mesa está vazia.

Mas a quinta cadeira continua voltada em sua direção.""",

        "ishaan": "",

        "depois": """A quinta cadeira permanece afastada da mesa.

Você não consegue recordar se ela estava naquela posição quando entrou pela primeira vez."""
    },


    # H04 - LABORATORIO

    4: {
        "sala": 7,

        "titulo": "Do outro lado do vidro",

        "texto": """Seu reflexo aparece sobre o vidro da câmara de observação.

Você passa por ele.

A imagem demora um instante para acompanhá-lo.

Você para.

Ela também.

Ergue lentamente uma das mãos.

A figura permanece imóvel.

Então, sem que você mova um único músculo do rosto, seu reflexo sorri.

A iluminação do laboratório se apaga.

Você permanece imóvel, incapaz de determinar de qual lado do vidro está.

Quando as luzes retornam, há apenas você.""",

        "ishaan": "",

        "depois": """Você consegue ver seu reflexo na divisória de vidro.

Desta vez, ele acompanha seus movimentos.

Desta vez."""
    },


    # H05 - CRIOGENIA

    5: {
        "sala": 1,

        "titulo": "Não abra",

        "texto": """Três batidas interrompem o silêncio.

Você reconhece imediatamente sua origem.

Sua câmara criogênica.

Uma mão repousa contra o vidro, pelo lado de dentro.

Você se aproxima.

O vidro começa a embaçar, como se alguém respirasse no interior da câmara.

Uma voz surge por trás da superfície opaca.

— Não abra.

Você recua.

As batidas cessam.

A névoa desaparece lentamente.

A câmara está vazia.

Você reconhece aquela voz.

Era a sua.""",

        "ishaan": """— Os sensores não registraram nenhuma ocupação nessa câmara desde que você saiu dela.""",

        "depois": """Sua câmara criogênica permanece aberta e desocupada.

Você sente pouca vontade de voltar a examiná-la."""
    },


    # H06 - CENTRO DE COMANDO

    6: {
        "sala": 6,

        "titulo": "Aquilo que existe entre as estrelas",

        "texto": """Existe uma região do espaço onde a escuridão parece diferente.

Densa demais.

Profunda demais.

Você tenta encontrar seus limites, mas percebe que as estrelas não estão desaparecendo atrás dela.

Estão desaparecendo por baixo dela.

Como luzes observadas através da superfície de um oceano.

Algumas começam a se alinhar.

Dezenas.

Centenas.

Milhares de pontos luminosos voltados na mesma direção.

Na sua direção.

Você não consegue compreender a extensão daquilo que está observando.

Tampouco consegue compreender como algo tão imenso poderia ter permanecido despercebido.

O coração acelera.

Você fecha os olhos.

Quando os abre novamente, há apenas estrelas.""",

        "ishaan": """— Estou aqui. Não precisa olhar de novo.""",

        "depois": """A janela panorâmica continua exibindo a imensidão do espaço.

Você prefere concentrar sua atenção nos terminais."""
    }

}

# ========================================
# COMUNICACOES E ECOS
# ========================================


DESTINATARIOS = {
    1: {
        "nome": "Peter Wagner",
        "relacao": "Marido de Jadir Peixes",

        "verdade": """Peter, Jadir não sobreviveu. Uma entidade desconhecida assimilou os membros da expedição.

Os registros mostram que ela resistiu até os últimos momentos, tentando proteger aqueles que ainda podia salvar.

Sinto muito que estas palavras sejam tudo o que posso lhe entregar.""",

        "sobria": """Peter, lamento informar que Jadir não retornará da expedição.

Ela permaneceu ao lado da tripulação durante a emergência e fez tudo que estava ao seu alcance para protegê-la."""
    },

    2: {
        "nome": "Daniel",
        "relacao": "Filho de Branco Miguelos",

        "verdade": """Daniel, seu pai encontrou uma forma de vida que nossa ciência ainda não é capaz de compreender.

Aquela descoberta acabou custando sua vida.

Entre seus pertences, encontrei uma mensagem destinada a você. Gostaria que pudesse conhecer as circunstâncias de sua morte, por mais difíceis que sejam de aceitar.""",

        "sobria": """Daniel, seu pai faleceu durante a expedição.

Seus registros demonstram a dedicação que sempre teve à pesquisa.

Encontrei uma mensagem que ele deixou para você. Espero que suas palavras possam acompanhá-lo nos próximos anos."""
    },

    3: {
        "nome": "Soraya",
        "relacao": "Filha de Samir Astaris",

        "verdade": """Soraya, seu pai morreu tentando impedir que uma entidade desconhecida escapasse da contenção.

Ele manteve os sistemas operacionais quando tudo parecia perdido.

Entre seus pertences, encontrei indícios de que desejava reencontrá-la.

Lamento que não tenha recebido essa oportunidade.""",

        "sobria": """Soraya, Samir não sobreviveu à emergência a bordo da Orpheus.

Até seus últimos momentos, dedicou-se a proteger a tripulação.

Sei que havia coisas que ele ainda desejava resolver com você.

Sinto muito que não tenha conseguido voltar."""
    },

    4: {
        "nome": "Nádia",
        "relacao": "Irmã de Samir Astaris",

        "verdade": """Nádia, seu irmão não sobreviveu.

Uma entidade desconhecida tomou a tripulação, e Samir utilizou seus últimos momentos para manter os mecanismos de contenção ativos.

Se ainda existe alguma esperança para esta nave, devemos parte dela ao trabalho dele.""",

        "sobria": """Nádia, lamento comunicar a morte de Samir durante a expedição.

Seu irmão permaneceu trabalhando mesmo quando os sistemas começaram a falhar.

Sua experiência e dedicação fizeram diferença para todos a bordo."""
    },

    5: {
        "nome": "Akemi",
        "relacao": "Mãe de Naomi Sato",

        "verdade": """Akemi, sua filha foi uma das primeiras pessoas a perceber que algo estava acontecendo com a tripulação.

Naomi tentou compreender os efeitos de uma entidade desconhecida sobre seus companheiros, mas não conseguiu escapar dela.

Lamento profundamente ter de comunicar sua morte.""",

        "sobria": """Akemi, sinto muito.

Naomi faleceu durante uma emergência a bordo da Orpheus.

Ela continuou exercendo sua função e cuidando dos demais tripulantes mesmo diante das circunstâncias mais difíceis."""
    },

    6: {
        "nome": "Adrian",
        "relacao": "Seu irmão",

        "verdade": """Adrian, estou vivo.

Não consigo recordar tudo o que aconteceu, mas os registros mostram que uma entidade desconhecida assimilou a tripulação.

A expedição está perdida.

Se receber esta mensagem, procure Evelyn. Não sei se conseguirei voltar.""",

        "sobria": """Adrian, sobrevivi à emergência, mas a expedição foi perdida.

Minhas lembranças ainda estão confusas.

Preciso que saiba que estou vivo.

Por favor, procure Evelyn. Não sei quando, ou se, poderei retornar."""
    },

    7: {
        "nome": "Evelyn",
        "relacao": "Sua filha",

        "verdade": """Evelyn, sou eu.

Algo que não compreendemos encontrou nossa nave. As outras pessoas não sobreviveram.

Eu queria poder explicar tudo pessoalmente, mas não sei se terei essa oportunidade.

Encontrei uma antiga mensagem em que prometia voltar para você.

Queria ter cumprido essa promessa.""",

        "sobria": """Evelyn, seu pai está vivo.

A expedição não terminou como esperávamos, e talvez eu não consiga voltar.

Sei que fiz promessas demais e estive ausente por muito tempo.

Espero que nunca tenha acreditado que você era menos importante para mim do que as estrelas."""
    }
}



# Descricoes das escolhas realizadas

ESCOLHAS_MENSAGEM = {
    0: "Pendente",
    1: "Revelar a verdade",
    2: "Mensagem sóbria",
    3: "Permanecer em silêncio"
}

ESCOLHAS_REGISTROS = {
    0: "Pendente",
    1: "Transmitir os registros",
    2: "Apagar os registros"
}

ESCOLHAS_CONFISSAO = {
    0: "Pendente",
    1: "Assumir a responsabilidade",
    2: "Preservar o anonimato"
}


# Terminal remoto na contencao

PONTOS[9]["comunicacoes"] = {
    "titulo": "Terminal de comunicações",

    "texto": """O terminal de emergência está conectado aos sistemas do centro de comando.

Ishaan ainda consegue acessar as transmissões preparadas.

Nenhuma mensagem foi enviada.

Mesmo aqui, ainda existe tempo para reconsiderar suas decisões."""
}


# Mensagens de retorno das interacoes

AVISOS.update({
    "mensagem": "Mensagem configurada. A transmissão permanece pendente.",

    "registros": "Destino dos registros científicos configurado.",

    "confissao": "Decisão registrada. Nenhuma confissão foi transmitida.",

    "eco": "A última decisão foi desfeita."
})

# ========================================
# CONFRONTO DEFINITIVO
# ========================================

PONTOS[9]["confronto"] = {
    "titulo": "Decidir o destino da Orpheus",

    "texto": """A criatura permanece do outro lado do vidro.

Você compreende que nenhuma das respostas encontradas durante a exploração poderá mudar aquilo que aconteceu nesta nave.

Mas ainda existe uma decisão a ser tomada."""
}


# ========================================
# FINAIS NARRATIVOS
# ========================================

FINAIS = {

    # FINAL I - REDENCAO

    1: {
        "nome": "Redenção",

        "titulo": "O último amanhecer da Orpheus",

        "texto": """— Não.

A palavra parece pequena diante de tudo aquilo que você ouviu.

O Coro permanece em silêncio por alguns instantes.

Então, as vozes retornam.

Você reconhece nelas fragmentos de conversas que nunca se lembrou de ter vivido. Risadas durante o jantar. Discussões no centro de comando. Promessas feitas a pessoas que ficaram para trás.

Por um momento, você deseja acreditar que aquelas pessoas ainda estão ali.

Mas nenhuma delas escolheu aquilo.

Você se afasta do vidro.

— Ishaan. Existe alguma forma de destruir a nave?

A inteligência artificial demora a responder.

— Podemos alterar nossa trajetória. Há uma estrela ao alcance dos sistemas de navegação. Entretanto, não haverá possibilidade de retorno.

Você confirma o comando.

Os motores da Orpheus voltam a funcionar.

Pela primeira vez em dez anos, a expedição possui um destino.

A luz da estrela começa a preencher as janelas. O metal range à medida que a temperatura aumenta.

Em algum lugar da nave, os selos de contenção começam a ceder.

O Coro chama por você.

Você permanece imóvel.

— Você acredita que eles teriam orgulho de nós? — pergunta Ishaan.

Você não encontra uma resposta.

A luz torna-se insuportável.

— Foi bom ter alguém com quem conversar novamente.

Os sistemas começam a falhar.

As vozes desaparecem, uma após a outra.

Por fim, o vidro cede.

E a Orpheus encontra seu último amanhecer.

Em algum lugar do universo, uma estrela continua brilhando.

Ninguém saberá o que quase chegou até eles.""",

        "identificado": """Darlan Voss não poderia mudar aquilo que havia feito.

Mas ainda pôde escolher aquilo que não faria outra vez.""",

        "desconhecido": """Você não recuperou seu nome.

Ainda assim, sua última escolha pertenceu inteiramente a você.""",

        "frase": "Nem toda redenção exige sobrevivência."
    },


    # FINAL II - FUGA

    2: {
        "nome": "Fuga",

        "titulo": "A possibilidade de um amanhã",

        "texto": """— Não.

As vozes do Coro tornam-se inquietas.

Ele fala sobre solidão. Sobre a dor de perder alguém. Sobre todas as despedidas que poderiam deixar de existir.

Você se afasta da câmara.

— Ishaan. Prepare a trajetória.

— Entendido. A cápsula está operacional. Posso manter a Orpheus em curso enquanto você realiza a separação.

Você compreende o significado daquelas palavras.

Ela permanecerá na nave.

Os corredores parecem diferentes durante o caminho até a cápsula.

Você passa pelos mesmos terminais, pelas mesmas portas, pelas mesmas marcas deixadas nas paredes.

Desta vez, não procura respostas.

Ao entrar na cápsula, encontra a pequena luz verde do computador de navegação.

— Conseguimos — diz Ishaan.

As correias se fecham sobre seu corpo.

Antes do lançamento, ela faz uma última pergunta.

— Como é sentir o vento?

Você tenta explicar.

Fala sobre o movimento das árvores, sobre o frio no rosto, sobre a sensação de adormecer enquanto alguém conversa em outro cômodo.

Ishaan escuta em silêncio.

— Espero que encontre alguém com quem possa conversar sobre essas coisas.

O mecanismo de separação é acionado.

A Orpheus começa a se afastar.

Durante alguns instantes, você consegue observar a nave inteira através da pequena janela.

Então percebe algo impossível.

Uma forma parece se desprender de sua silhueta. Algo maior do que a própria nave, dobrando a luz das estrelas ao redor.

A Orpheus desaparece no brilho crescente da estrela.

O sinal de Ishaan é interrompido.

Você espera.

Nenhuma voz retorna.

A cápsula continua sua trajetória.

Não há sinais de resgate.

Não há garantia de que alguém encontrará você.

Mas seu coração continua batendo.

E, pela primeira vez desde que despertou, existe a possibilidade de um amanhã.""",

        "identificado": """Darlan Voss havia recebido uma segunda chance.

Teria de viver para descobrir o que fazer com ela.""",

        "desconhecido": """Talvez alguém, em algum lugar, ainda conheça seu nome.

Agora existe a possibilidade de encontrá-lo.""",

        "frase": "Sobreviver não é o mesmo que ser perdoado."
    },


    # FINAL III - ASCENSAO

    3: {
        "nome": "Ascensão",

        "titulo": "Onde termina uma existência?",

        "texto": """Você estende a mão.

O Coro permanece em silêncio.

Pela primeira vez, não existe insistência em suas palavras.

A superfície do vidro parece perder a consistência.

Você sente alguma coisa tocar seus dedos.

Não é frio.

Não é quente.

É familiar.

O primeiro sentimento que experimenta é alívio.

Você está novamente à mesa dos alojamentos.

Samir reclama do café. Jadir sorri. Alguém pergunta se você pretende terminar o jantar antes de retornar ao trabalho.

As vozes estão ali.

Todas elas.

Você se recorda de uma infância que não foi sua.

De um aniversário que nunca celebrou.

De uma mulher que esperava pelo retorno de alguém que você jamais conheceu.

As lembranças começam a se sobrepor.

Você já não consegue distinguir quais mãos estão sobre a mesa.

— Por favor, responda.

A voz de Ishaan parece distante.

Você tenta responder.

Milhares de vozes respondem ao mesmo tempo.

O conceito de distância começa a perder seu significado.

Você percebe estrelas que nunca observou.

Mundos que nunca visitou.

Pessoas que ainda não nasceram.

Em algum lugar, muito além da Orpheus, um desconhecido desperta pronunciando palavras de um idioma que jamais aprendeu.

Uma criança desenha uma paisagem que não existe em seu planeta.

Alguém ouve a voz de uma pessoa que perdeu há muitos anos.

A última lembrança que reconhece como verdadeiramente sua é a sensação de estar sozinho.

Depois, até essa lembrança desaparece.

O universo não termina.

Apenas deixa de existir uma fronteira clara entre aquilo que é você e aquilo que não é.""",

        "identificado": """Durante um breve instante, o nome Darlan Voss ainda significou alguma coisa.

Depois, tornou-se apenas mais um entre incontáveis nomes.""",

        "desconhecido": """Você tentou recordar seu nome pela última vez.

Todas as respostas pareciam igualmente corretas.""",

        "frase": "Nunca mais estaremos sozinhos."
    }
}


AVISOS["final"] = ""


# ========================================
# FEEDBACK DOS PUZZLES
# ========================================

AVISOS_PUZZLES = {

    # P1 - CRIOGENIA

    "puzzle-sucesso-1": (
        "PORTA DESBLOQUEADA",
        "O mecanismo de emergência foi acionado. "
        "Agora é possível acessar o corredor central."
    ),

    # P2 - ENERGIA

    "puzzle-sucesso-2": (
        "ENERGIA RESTAURADA",
        "Os sistemas foram reativados corretamente. "
        "O acesso ao setor inferior da Orpheus foi liberado."
    ),

    "puzzle-falha-2": (
        "REATIVAÇÃO REJEITADA",
        "A ordem de reativação está incorreta. "
        "Consulte as instruções de manutenção e tente novamente."
    ),

    # P3 - LABORATORIO

    "puzzle-sucesso-3": (
        "PROTOCOLO CONCLUÍDO",
        "Os procedimentos de quarentena foram executados corretamente. "
        "Utilize o leitor portátil com a unidade de dados no inventário "
        "para recuperar os registros científicos."
    ),

    "puzzle-falha-3": (
        "PROTOCOLO REJEITADO",
        "A ordem dos procedimentos está incorreta. "
        "Consulte o relatório de descoberta e tente novamente."
    ),

    "puzzle-dados": (
        "DADOS RECUPERADOS",
        "Os registros científicos foram copiados com sucesso. "
        "Leve a unidade de dados ao terminal da caixa-preta "
        "no centro de comando."
    ),

    # P4 - CAIXA-PRETA

    "puzzle-sucesso-4": (
        "CAIXA-PRETA RECONSTRUÍDA",
        "A ordem dos acontecimentos foi recuperada. "
        "Um novo registro está disponível e o compartimento "
        "de equipamentos de emergência foi desbloqueado."
    ),

    "puzzle-falha-4": (
        "RECONSTRUÇÃO REJEITADA",
        "Os fragmentos não estão em ordem cronológica. "
        "Analise os acontecimentos registrados e tente novamente."
    ),

    # P5 - CAPSULA

    "puzzle-sucesso-5": (
        "CÁPSULA OPERACIONAL",
        "Todos os procedimentos de emergência foram concluídos. "
        "A cápsula está preparada para lançamento."
    ),

    "puzzle-falha-5": (
        "SIMULAÇÃO REJEITADA",
        "A sequência de preparação está incorreta. "
        "Consulte o manual da cápsula de emergência. "
        "Os componentes permanecem instalados."
    ),

    # P6 - IDENTIDADE

    "puzzle-sucesso-6": (
        "IDENTIDADE RECUPERADA",
        "Os dados informados correspondem aos registros "
        "do manifesto da tripulação."
    ),

    "puzzle-falha-6": (
        "IDENTIFICAÇÃO REJEITADA",
        "Os dados informados não correspondem ao ocupante. "
        "Revise a plaqueta criogênica e os registros recuperados."
    )
}




# ========================================
# AVISOS DO FORMULARIO DE COMUNICACOES
# ========================================

AVISOS.update({

    "comunicacoes-sucesso": (
        "Todas as alterações foram registradas. "
        "As transmissões permanecem pendentes."
    ),

    "comunicacoes-iguais": (
        "Nenhuma decisão foi modificada."
    ),

    "comunicacoes-erro": (
        "Não foi possível registrar as decisões. "
        "Nenhuma nova alteração foi mantida. "
        "Verifique as escolhas e tente novamente."
    )
})


# ========================================
# FINAL IV - ABANDONO
# ========================================

FINAIS[4] = {

    "nome": "Abandono",

    "titulo": "Aquilo que deixamos para trás",

    "texto": """Você observa a pequena luz verde no painel da cápsula.

OPERACIONAL.

Depois de tudo aquilo que encontrou, aquela palavra parece quase reconfortante.

Você não precisa continuar.

Não precisa abrir outra porta. Não precisa descobrir o que aconteceu com aquelas pessoas. Não precisa compreender aquilo que permanece escondido nos setores inferiores da nave.

Você precisa apenas partir.

— Ishaan. Prepare o lançamento.

Durante alguns instantes, a inteligência artificial não responde.

— Ainda existem informações que não recuperamos. Não sabemos exatamente o que permanece a bordo.

Você repete a ordem.

— Entendido.

As correias se fecham sobre seu corpo.

— Há uma coisa que gostaria de perguntar antes de você partir.

Você aguarda.

— Devo continuar tentando estabelecer contato com a tripulação?

Você olha para o painel.

Não sabe o que responder.

Ishaan permanece em silêncio.

— Vou continuar tentando.

Os últimos procedimentos de separação são iniciados.

— A cápsula está pronta. Espero que encontre ajuda.

A estrutura metálica estremece.

A Orpheus começa a desaparecer pela pequena janela.

Durante alguns instantes, você ainda consegue ouvir Ishaan através do sistema de comunicação.

— Foi bom conversar com alguém novamente.

O sinal enfraquece.

Até desaparecer por completo.

Você observa a nave tornar-se um pequeno ponto entre as estrelas.

Nenhuma explosão.

Nenhum sinal de que os sistemas tenham sido destruídos.

A Orpheus continua existindo.

E tudo aquilo que encontrou permanece a bordo.

Você tenta convencer a si mesmo de que outra pessoa poderá resolver o problema.

Alguém mais preparado.

Alguém mais corajoso.

Alguém que saiba o que está fazendo.

A cápsula continua avançando.

Em algum lugar, atrás de você, Ishaan continua esperando.

E talvez não esteja sozinha.""",

    "identificado": """Darlan Voss havia sobrevivido às consequências de suas próprias decisões.

Sabia que fora responsável pela abertura das travas.

Sabia que ainda existiam respostas esperando por ele.

Desta vez, escolheu não procurá-las.

Talvez um dia pudesse voltar para casa.

Mas jamais saberia o que deixou para trás.""",

    "desconhecido": """Você abandonou a Orpheus sem recuperar seu nome.

Talvez existam pessoas esperando por você.

Talvez algumas delas tenham permanecido naquela nave.

Você jamais saberá.

Por enquanto, sobreviver terá de ser suficiente.""",

    "frase": "Nem tudo aquilo que abandonamos permanece para trás."
}
