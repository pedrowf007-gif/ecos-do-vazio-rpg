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

    9: """Uma estrutura circular ocupa o centro da sala.

No interior de uma câmara de vidro rachado, alguma coisa se move lentamente.

Seu reflexo parece grande demais para caber naquele lugar."""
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

    "quem": {
        "pergunta": "Quem sou eu?",
        "resposta": """— Não consigo consultar o manifesto da tripulação. Não quero inventar uma resposta para uma pergunta tão importante."""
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
        "texto": """FRAGMENTO C — JADIR PEIXES

Com os selos auxiliares ainda ativos, levamos o capitão para a criogenia.

FRAGMENTO A — SISTEMA

Travas principais abertas por autorização do capitão.

FRAGMENTO B — SAMIR ASTARIS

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
        "texto": """Voltou.

Você nos escutou antes.

Por que chama de silêncio aquilo que não compreende?

Vocês chamam de morte o fim de uma voz. Não perdemos as vozes. Não conseguimos, contudo, conservar o que chamam de pessoa.

Somos muitas consciências sem um centro. Você pode nos dar uma vontade, um pensamento capaz de conter todos os outros.

Sua mente conseguiu ouvir sem se despedaçar. Não foi fraqueza.

Vocês passam a existência procurando quem os compreenda por inteiro.

Oferecemos isso.

Nenhuma distância. Nenhum segredo. Nenhuma despedida.""",

        "identificado": """Darlan, recorda a filha que prometeu reencontrar? Podemos eliminar a distância entre vocês.

Você os chama de mortos porque não consegue mais ouvi-los. Eu os escuto a cada instante.

Diga-me, Darlan: qual de nós verdadeiramente os abandonou?""",

        "desconhecido": """Você carrega a ausência de alguém que nem recorda.

Você os chama de mortos porque não consegue mais ouvi-los. Eu os escuto a cada instante.

Qual de nós verdadeiramente os abandonou?"""
    },

    21: {
        "titulo": "As palavras de Ishaan",
        "autor": "Ishaan",
        "texto": """Estar junto não é o mesmo que deixar de existir.

Eles escolheram amar pessoas diferentes deles.

Não creio que essa diferença tenha sido um erro.""",

        "identificado": """Não posso absolver você, Darlan.

Mas o que escolhe agora ainda importa.""",

        "desconhecido": """Não sei quem você era.

Sei que ainda pode escolher quem deseja ser."""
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