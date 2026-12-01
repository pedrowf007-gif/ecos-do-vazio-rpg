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
    9: {
        "titulo": "Instruções de manutenção",
        "autor": "Engenharia",
        "texto": """Reativar suporte vital antes da distribuição.

Terminais dependem da distribuição."""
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

