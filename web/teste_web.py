
from app import app
from narrativa import FINAIS, EVENTOS
from werkzeug.datastructures import MultiDict


app.testing = True
cliente = app.test_client()


# ========================================
# FUNCOES AUXILIARES
# ========================================

def estado():
    return cliente.get("/estado").get_json()


def pagina(url="/jogar"):
    resposta = cliente.get(url)

    assert resposta.status_code == 200

    return resposta.get_data(as_text=True)


def agir(nome, argumentos=(), cena=""):

    dados = MultiDict([
        ("acao", nome),
        ("cena", cena)
    ])

    for argumento in argumentos:
        dados.add("argumentos", str(argumento))

    resposta = cliente.post(
        "/interagir",
        data=dados,
        follow_redirects=True
    )

    assert resposta.status_code == 200

    return resposta.get_data(as_text=True)


def verificar_evento():

    id = estado()["evento"]

    if id:

        html = pagina()

        assert EVENTOS[id]["titulo"] in html

        antes = estado()

        # Recarregar nao repete o evento
        pagina()

        assert estado() == antes

        agir("continuar")

        assert estado()["evento"] == 0

        assert (
            estado()["inventario"]
            == antes["inventario"]
        )

        assert id in estado()["eventos_vistos"]


def mover(sala):

    agir("mover", [sala])

    assert estado()["sala"] == sala

    verificar_evento()


def ler(id, cena):

    agir("ler", [id], cena)

    assert id in estado()["documentos_lidos"]


def mensagem(id):

    for registro in estado()["mensagens"]:

        if registro["id"] == id:
            return registro["escolha"]

    return None


# ========================================
# PREPARACAO DA EXPEDICAO
# ========================================

def preparar_partida(identidade, capsula):

    cliente.post(
        "/nova-partida",
        follow_redirects=True
    )

    assert estado()["sala"] == 1
    assert estado()["inventario"] == []
    assert estado()["ecos"] == 0
    assert estado()["final"] == 0

    # A porta comeca trancada
    agir("mover", [2])

    assert estado()["sala"] == 1

    ler(1, "ishaan")

    if identidade:
        agir("plaqueta", [], "camara")

    agir("coletar", [1], "armario")

    html = agir("usar", [1], "porta")

    assert "PORTA DESBLOQUEADA" in html

    mover(2)
    mover(3)

    # Documentos pessoais

    ler(2, "mesa")
    ler(3, "armario-samir")
    ler(4, "armario-samir")
    ler(5, "armario-samir")
    ler(6, "pertences-jadir")
    ler(7, "pertences-branco")
    ler(8, "pertences-naomi")

    agir("coletar", [2], "armario-samir")
    agir("coletar", [3], "pertences-branco")

    mover(2)
    mover(4)

    ler(9, "quadro")

    agir("usar", [2], "quadro")

    # Sequencia incorreta

    html = agir(
        "sequencia",
        [2, 3, 2, 1],
        "quadro"
    )

    assert 2 not in estado()["puzzles_concluidos"]
    assert "REATIVAÇÃO REJEITADA" in html

    # Sequencia correta

    html = agir(
        "sequencia",
        [2, 1, 2, 3],
        "quadro"
    )

    assert 2 in estado()["puzzles_concluidos"]
    assert "ENERGIA RESTAURADA" in html

    agir("coletar", [4], "bancada")

    if capsula:
        agir("coletar", [6], "bancada")

    # H01 e H02

    mover(2)
    mover(4)
    mover(2)

    assert 1 in estado()["eventos_vistos"]
    assert 2 in estado()["eventos_vistos"]

    mover(5)
    mover(6)

    ler(18, "comunicacoes")

    # Mensagens antes da caixa-preta

    agir("mensagem", [1, 1, 0], "comunicacoes")

    assert mensagem(1) == 0

    agir("usar", [3], "acesso-laboratorio")

    # Libera espaco para a unidade de dados

    agir("largar", [3])

    assert 3 in estado()["itens_largados"]

    mover(7)

    ler(10, "estacao-pesquisa")
    ler(11, "estacao-pesquisa")
    ler(12, "estacao-medica")

    agir("coletar", [5], "quarentena")

    # Protocolo incorreto

    html = agir(
        "sequencia",
        [3, 3, 2, 1],
        "quarentena"
    )

    assert not estado()["protocolo"]
    assert "PROTOCOLO REJEITADO" in html

    # Protocolo correto

    html = agir(
        "sequencia",
        [3, 1, 2, 3],
        "quarentena"
    )

    assert estado()["protocolo"]
    assert not estado()["dados"]
    assert "PROTOCOLO CONCLUÍDO" in html

    # Recuperacao dos dados

    html = agir("usar", [4], "quarentena")

    assert estado()["dados"]
    assert "DADOS RECUPERADOS" in html

    ler(13, "quarentena")

    # H04

    mover(6)
    mover(7)
    mover(6)

    assert 4 in estado()["eventos_vistos"]

    # ========================================
    # CAIXA-PRETA
    # ========================================

    # Nao permite resolver antes da instalacao

    agir("sequencia", [4, 3, 1, 2], "caixa-preta")

    assert 4 not in estado()["puzzles_concluidos"]

    agir("usar", [5], "caixa-preta")

    ler(14, "caixa-preta")

    # Verifica os novos fragmentos

    html = pagina(
        "/jogar?cena=caixa-preta&documento=14"
    )

    assert "FRAGMENTO B — JADIR PEIXES" in html
    assert "FRAGMENTO C — SISTEMA" in html
    assert "FRAGMENTO A — SAMIR ASTARIS" in html

    # Testa a ordem alfabetica incorreta

    antes = estado()

    html = agir(
        "sequencia",
        [4, 1, 2, 3],
        "caixa-preta"
    )

    assert estado() == antes

    assert 4 not in estado()["puzzles_concluidos"]
    assert estado()["ano"] == 0
    assert 7 not in estado()["itens_sala"]

    assert "RECONSTRUÇÃO REJEITADA" in html

    # Testa a nova sequencia correta: C, A, B

    html = agir(
        "sequencia",
        [4, 3, 1, 2],
        "caixa-preta"
    )

    assert 4 in estado()["puzzles_concluidos"]
    assert "CAIXA-PRETA RECONSTRUÍDA" in html

    assert 7 in estado()["itens_sala"]

    ler(15, "caixa-preta")

    assert estado()["ano"] == 2150

    # Impede a repeticao do puzzle concluido

    antes = estado()

    agir("sequencia", [4, 3, 1, 2], "caixa-preta")

    assert estado() == antes

    # H06

    agir("janela", [], "janela")

    verificar_evento()

    assert 6 in estado()["eventos_vistos"]

    agir("janela", [], "janela")

    assert estado()["evento"] == 0

    # H03 e H05

    mover(5)
    mover(2)
    mover(3)
    mover(2)
    mover(1)

    assert 3 in estado()["eventos_vistos"]
    assert 5 in estado()["eventos_vistos"]

    assert estado()["eventos_vistos"] == [
        1, 2, 3, 4, 5, 6
    ]

    mover(2)
    mover(5)
    mover(6)

    # Identidade opcional

    if identidade:

        # Identificacao incorreta

        html = agir(
            "identificar",
            [2, 1],
            "manifesto"
        )

        assert 6 not in estado()["puzzles_concluidos"]
        assert "IDENTIFICAÇÃO REJEITADA" in html

        # Identificacao correta

        html = agir(
            "identificar",
            [1, 1],
            "manifesto"
        )

        assert 6 in estado()["puzzles_concluidos"]
        assert "IDENTIDADE RECUPERADA" in html

        ler(17, "manifesto")

    # Capsula opcional

    if capsula:

        agir("coletar", [7], "compartimento")

        mover(8)

        ler(19, "navegacao")

        agir("usar", [1], "painel-capsula")
        agir("usar", [6], "painel-capsula")
        agir("usar", [7], "painel-capsula")

        # Preparacao incorreta

        html = agir(
            "sequencia",
            [5, 3, 2, 1],
            "navegacao"
        )

        assert 5 not in estado()["puzzles_concluidos"]

        assert 6 in estado()["instalados"]
        assert 7 in estado()["instalados"]

        assert "SIMULAÇÃO REJEITADA" in html

        # Preparacao correta

        html = agir(
            "sequencia",
            [5, 1, 2, 3],
            "navegacao"
        )

        assert 5 in estado()["puzzles_concluidos"]
        assert "CÁPSULA OPERACIONAL" in html

        mover(6)


# ========================================
# TESTE DOS ECOS
# ========================================

def testar_ecos():

    agir("mensagem", [1, 2, 0], "comunicacoes")
    agir("mensagem", [3, 1, 1], "comunicacoes")
    agir("registros", [1], "comunicacoes")

    assert estado()["ecos"] == 3

    # Altera uma decisao existente

    agir("mensagem", [3, 2, 0], "comunicacoes")

    assert estado()["ecos"] == 4
    assert mensagem(3) == 2
    assert estado()["anexo_soraya"] == 0

    # POP 1

    agir("eco", [], "comunicacoes")

    assert mensagem(3) == 1
    assert estado()["anexo_soraya"] == 1
    assert estado()["ecos"] == 3

    # POP 2

    agir("eco", [], "comunicacoes")

    assert estado()["registros"] == 0
    assert estado()["ecos"] == 2

    # POP 3

    agir("eco", [], "comunicacoes")

    assert mensagem(3) == 0
    assert estado()["anexo_soraya"] == 0
    assert estado()["ecos"] == 1

    # POP 4

    agir("eco", [], "comunicacoes")

    assert mensagem(1) == 0
    assert estado()["ecos"] == 0

    # Pilha vazia

    agir("eco", [], "comunicacoes")

    assert estado()["ecos"] == 0


# ========================================
# TESTE DO FORMULARIO UNIFICADO
# ========================================

def testar_comunicacoes_unificadas():

    antes = estado()

    assert antes["ecos"] == 0

    # Prepara varias decisoes simultaneamente

    dados = {
        "mensagem_1": "2",
        "mensagem_3": "1",
        "anexo_soraya": "1",
        "registros": "1"
    }

    identidade = 6 in antes["puzzles_concluidos"]

    if identidade:
        dados["confissao"] = "1"

    resposta = cliente.post(
        "/comunicacoes",
        data=dados,
        follow_redirects=True
    )

    assert resposta.status_code == 200

    html = resposta.get_data(as_text=True)

    assert "Todas as alterações foram registradas." in html

    # Verifica as decisoes armazenadas

    assert mensagem(1) == 2
    assert mensagem(3) == 1
    assert estado()["anexo_soraya"] == 1
    assert estado()["registros"] == 1

    quantidade = 3

    if identidade:

        assert estado()["confissao"] == 1

        quantidade = 4

    assert estado()["ecos"] == quantidade

    # Nenhuma mensagem foi transmitida ainda

    for registro in estado()["mensagens"]:
        assert not registro["enviada"]

    assert not estado()["registros_transmitidos"]
    assert not estado()["confissao_transmitida"]

    # Repetir o formulario nao cria novos Ecos

    salvo = estado()

    resposta = cliente.post(
        "/comunicacoes",
        data=dados,
        follow_redirects=True
    )

    html = resposta.get_data(as_text=True)

    assert "Nenhuma decisão foi modificada." in html

    assert estado() == salvo

    # Verifica se uma falha desfaz as alteracoes
    # realizadas anteriormente no mesmo formulario

    resposta = cliente.post(
        "/comunicacoes",
        data={
            "mensagem_1": "1",
            "mensagem_3": "0",
            "anexo_soraya": "0"
        },
        follow_redirects=True
    )

    html = resposta.get_data(as_text=True)

    assert "Não foi possível registrar as decisões." in html

    assert estado() == salvo

    # Desfaz as decisoes na ordem inversa

    if identidade:

        agir("eco", [], "comunicacoes")

        assert estado()["confissao"] == 0
        assert estado()["ecos"] == 3

    # Desfaz os registros cientificos

    agir("eco", [], "comunicacoes")

    assert estado()["registros"] == 0
    assert estado()["ecos"] == 2

    # Desfaz a mensagem de Soraya e seu anexo

    agir("eco", [], "comunicacoes")

    assert mensagem(3) == 0
    assert estado()["anexo_soraya"] == 0
    assert estado()["ecos"] == 1

    # Desfaz a mensagem de Peter

    agir("eco", [], "comunicacoes")

    assert mensagem(1) == 0
    assert estado()["ecos"] == 0

    # Todas as decisoes anteriores foram recuperadas

    assert estado() == antes

    # Verifica uma tentativa de usar um campo
    # indisponivel antes de descobrir a identidade

    if not identidade:

        cliente.post(
            "/comunicacoes",
            data={"confissao": "1"},
            follow_redirects=True
        )

        assert estado() == antes

    print("Formulario unificado e Ecos: OK!")



# ========================================
# TESTE DA EXPLORACAO DA CONTENCAO
# ========================================

def testar_exploracao_contencao():

    assert estado()["sala"] == 9
    assert 20 not in estado()["documentos_lidos"]
    assert 21 not in estado()["documentos_lidos"]

    antes = estado()

    html = pagina()

    # Pontos de interesse iniciais

    assert "Examinar a câmara de vidro" in html
    assert "Examinar os selos auxiliares" in html
    assert "Examinar a estrutura da sala" in html
    assert "Aproximar-se da criatura" in html

    # As decisoes finais ainda nao aparecem

    assert "Decidir o destino da Orpheus" not in html
    assert "Conversar com Ishaan" not in html
    assert "Terminal de comunicações" not in html

    # Investiga livremente a sala

    pagina("/jogar?cena=camara-contencao")
    pagina("/jogar?cena=selos")
    pagina("/jogar?cena=estrutura-contencao")

    assert estado() == antes

    # Aproximar-se ainda nao registra o dialogo

    html = pagina("/jogar?cena=coro")

    assert "Escutar o Coro" in html
    assert estado() == antes

    # Permite retornar ao centro de comando

    mover(6)

    assert estado()["sala"] == 6

    # Retorna a contencao

    mover(9)

    assert estado()["sala"] == 9
    assert estado() == antes

    print("Exploracao inicial da contencao: OK!")



# ========================================
# TESTE DOS FINAIS
# ========================================


def testar_confronto_web():

    assert estado()["sala"] == 9
    assert estado()["etapa_confronto"] == 0

    antes = estado()

    # ========================================
    # ANTES DO CONFRONTO
    # ========================================

    # Impede acessar o final pela URL
    html = pagina(
        "/jogar?cena=confronto&confirmar=1"
    )

    assert "Confirmar decisão definitiva" not in html

    # Impede descobrir os dialogos antecipadamente
    agir("ler", [20], "coro")
    agir("ler", [21], "ishaan-contencao")

    # Impede avancar antes de iniciar
    agir("avancar_confronto", [5], "confronto")

    assert estado() == antes


    # ========================================
    # INICIO DO CONFRONTO
    # ========================================

    html = agir(
        "iniciar_confronto",
        [],
        "coro"
    )

    assert estado()["etapa_confronto"] == 1
    assert "O reconhecimento" in html
    assert "Prosseguir" in html

    antes = estado()

    # Impede movimentacao
    agir("mover", [6])

    # Impede iniciar novamente
    agir("iniciar_confronto", [], "coro")

    # Impede pular etapas
    agir("avancar_confronto", [5], "confronto")

    # Impede finalizar antecipadamente
    agir("final", [1], "confronto")
    agir("final", [2], "confronto")

    # Impede alterar decisoes
    agir("eco")
    agir("registros", [2], "comunicacoes")

    assert estado() == antes


    # ========================================
    # PROTECAO DA API JSON
    # ========================================

    resposta = cliente.post(
        "/acao",
        json={
            "acao": "avancar_confronto",
            "argumentos": [5]
        }
    )

    assert resposta.status_code == 409
    assert estado() == antes


    # ========================================
    # PROTECAO DA NAVEGACAO
    # ========================================

    enderecos = [
        "/jogar",
        "/jogar?cena=comunicacoes",
        "/jogar?diario=1",
        "/jogar?documento=1",
        "/jogar?cena=selos",
        "/jogar?cena=confronto&confirmar=1"
    ]

    for endereco in enderecos:

        html = pagina(endereco)

        assert "O reconhecimento" in html
        assert "Confirmar decisão definitiva" not in html
        assert estado() == antes


    # ========================================
    # FORMULARIO DE COMUNICACOES BLOQUEADO
    # ========================================

    cliente.post(
        "/comunicacoes",
        data={"registros": "2"},
        follow_redirects=True
    )

    assert estado() == antes


    # ========================================
    # PROGRESSAO SEQUENCIAL
    # ========================================

    titulos = {
        1: "O reconhecimento",
        2: "A proposta",
        3: "A intervenção",
        4: "A tentação",
        5: "A última resposta",
        6: "A última decisão"
    }

    for etapa in range(1, 6):

        assert estado()["etapa_confronto"] == etapa

        html = pagina("/jogar")

        assert titulos[etapa] in html

        # Impede finalizar durante o dialogo
        antes = estado()

        agir("final", [1], "confronto")
        agir("final", [2], "confronto")

        assert estado() == antes

        # Avanca corretamente
        html = agir(
            "avancar_confronto",
            [etapa],
            "confronto"
        )

        assert estado()["etapa_confronto"] == etapa + 1

        assert titulos[etapa + 1] in html

        antes = estado()

        # Impede repetir a etapa anterior
        agir(
            "avancar_confronto",
            [etapa],
            "confronto"
        )

        assert estado() == antes

        # Verifica a descoberta dos dialogos
        assert (
            20 in estado()["documentos_lidos"]
        ) == (etapa >= 4)

        assert (
            21 in estado()["documentos_lidos"]
        ) == (etapa >= 5)


    # ========================================
    # CONFRONTO CONCLUIDO
    # ========================================

    assert estado()["etapa_confronto"] == 6

    assert 20 in estado()["documentos_lidos"]
    assert 21 in estado()["documentos_lidos"]

    assert estado()["final"] == 0

    html = pagina("/jogar?cena=confronto")

    assert "Rejeitar a proposta do Coro" in html
    assert "Aceitar a proposta do Coro" in html

    # A movimentacao permanece bloqueada
    antes = estado()

    agir("mover", [6])
    agir("avancar_confronto", [6], "confronto")

    assert estado() == antes


    # ========================================
    # REVISAO DAS TRANSMISSOES
    # ========================================

    html = pagina("/jogar?cena=comunicacoes")

    assert "Últimas transmissões" in html
    assert "Retornar à decisão final" in html

    assert estado() == antes

    # Guarda as escolhas anteriores

    registros = antes["registros"]
    escolha_peter = mensagem(1)

    nova_opcao = 2 if registros == 1 else 1

    nova_mensagem = 2 if escolha_peter == 1 else 1

    # Modifica duas decisoes pelo formulario unificado

    resposta = cliente.post(
        "/comunicacoes",
        data={
            "mensagem_1": str(nova_mensagem),
            "registros": str(nova_opcao)
        },
        follow_redirects=True
    )

    assert resposta.status_code == 200

    html = resposta.get_data(as_text=True)

    assert "Todas as alterações foram registradas." in html

    assert mensagem(1) == nova_mensagem

    assert estado()["registros"] == nova_opcao

    assert estado()["ecos"] == antes["ecos"] + 2

    assert estado()["etapa_confronto"] == 6

    assert estado()["final"] == 0

    # Nenhuma transmissao aconteceu

    for registro in estado()["mensagens"]:
        assert not registro["enviada"]

    assert not estado()["registros_transmitidos"]
    assert not estado()["confissao_transmitida"]

    salvo = estado()

    # Repetir o formulario nao cria novos Ecos

    resposta = cliente.post(
        "/comunicacoes",
        data={
            "mensagem_1": str(nova_mensagem),
            "registros": str(nova_opcao)
        },
        follow_redirects=True
    )

    assert resposta.status_code == 200

    assert estado() == salvo

    # Testa uma alteracao invalida

    outra_mensagem = 2 if nova_mensagem == 1 else 1

    resposta = cliente.post(
        "/comunicacoes",
        data={
            "mensagem_1": str(outra_mensagem),
            "registros": "3"
        },
        follow_redirects=True
    )

    assert resposta.status_code == 200

    html = resposta.get_data(as_text=True)

    assert "Não foi possível registrar as decisões." in html

    # A falha nao pode manter alteracoes parciais

    assert estado() == salvo

    # Desfaz os registros cientificos

    agir("eco", [], "comunicacoes")

    assert estado()["registros"] == registros

    assert mensagem(1) == nova_mensagem

    assert estado()["ecos"] == antes["ecos"] + 1

    # Desfaz a mensagem pessoal

    agir("eco", [], "comunicacoes")

    assert mensagem(1) == escolha_peter

    assert estado() == antes

    # Registra novamente uma mensagem
    # que devera ser transmitida no final

    resposta = cliente.post(
        "/comunicacoes",
        data={
            "mensagem_1": str(nova_mensagem)
        },
        follow_redirects=True
    )

    assert resposta.status_code == 200

    assert mensagem(1) == nova_mensagem

    assert estado()["final"] == 0

    # Retorna para a decisao final

    salvo = estado()

    html = pagina("/jogar?cena=confronto")

    assert "A última decisão" in html

    assert estado() == salvo

    print("Revisao final das transmissoes e Ecos: OK!")
    print("Confronto sequencial e bloqueios: OK!")


# ========================================
# VERIFICACAO DAS TRANSMISSOES FINAIS
# ========================================

def verificar_transmissoes_finais(antes, depois):

    assert antes["final"] == 0
    assert depois["final"] != 0

    assert depois["ecos"] == 0

    # Verifica todas as correspondencias pessoais

    assert len(antes["mensagens"]) == len(depois["mensagens"])

    for anterior in antes["mensagens"]:

        assert not anterior["enviada"]

        for mensagem_final in depois["mensagens"]:

            if mensagem_final["id"] == anterior["id"]:

                assert (
                    mensagem_final["escolha"]
                    == anterior["escolha"]
                )

                enviada = anterior["escolha"] in (1, 2)

                assert bool(mensagem_final["enviada"]) == enviada

                break

        else:

            raise AssertionError(
                "Correspondencia ausente no final."
            )

    # Verifica o anexo da carta

    assert (
        depois["anexo_soraya"]
        == antes["anexo_soraya"]
    )

    # Verifica os registros cientificos

    assert not antes["registros_transmitidos"]

    assert depois["registros"] == antes["registros"]

    assert bool(depois["registros_transmitidos"]) == (
        antes["registros"] == 1
    )

    # Verifica a confissao

    assert not antes["confissao_transmitida"]

    assert depois["confissao"] == antes["confissao"]

    assert bool(depois["confissao_transmitida"]) == (
        antes["confissao"] == 1
    )


def testar_final(escolha, esperado, identidade):

    agir("mensagem", [3, 1, 1], "comunicacoes")
    agir("registros", [1], "comunicacoes")

    if identidade:
        agir("confissao", [1], "comunicacoes")

    agir("autorizar", [], "acesso-contencao")

    mover(9)

    testar_exploracao_contencao()


    # Final bloqueado antes dos dialogos

    agir("final", [escolha], "confronto")

    assert estado()["final"] == 0

    testar_confronto_web()

    antes = estado()

    html = pagina(
        f"/jogar?cena=confronto&confirmar={escolha}"
    )

    assert "Confirmar decisão definitiva" in html
    assert "Últimas decisões registradas" in html

    # Consultar o final nao altera a partida

    assert estado() == antes

    html = agir("final", [escolha], "confronto")

    depois = estado()

    verificar_transmissoes_finais(antes, depois)

    assert depois["final"] == esperado
    assert depois["ecos"] == 0
    assert depois["registros_transmitidos"] == 1

    assert FINAIS[esperado]["titulo"] in html

    assert "REGISTRO FINAL DA EXPEDIÇÃO" in html

    if identidade:

        assert "Darlan Voss" in html
        assert depois["confissao_transmitida"] == 1

    else:

        assert "Darlan Voss" not in html

    # O jogo nao pode mudar depois do final

    agir("eco")
    agir("mover", [6])
    agir("final", [2])

    assert estado() == depois

    print(f"Final {FINAIS[esperado]['nome']}: OK!")


# ========================================
# TESTE DO FINAL ABANDONO
# ========================================

def testar_abandono(identidade):

    # Verifica o bloqueio sem preparar a capsula

    preparar_partida(False, False)

    mover(8)

    agir("final", [3], "navegacao")

    assert estado()["final"] == 0

    # Prepara uma nova partida com a capsula

    preparar_partida(identidade, True)

    assert 20 not in estado()["documentos_lidos"]
    assert 21 not in estado()["documentos_lidos"]

    agir("mensagem", [3, 1, 1], "comunicacoes")
    agir("registros", [1], "comunicacoes")

    if identidade:
        agir("confissao", [1], "comunicacoes")

    # Nao permite abandonar pelo comando

    agir("final", [3], "comunicacoes")

    assert estado()["final"] == 0

    mover(8)

    html = pagina("/jogar?cena=navegacao")

    assert "Abandonar a Orpheus" in html

    antes = estado()

    # Abre a confirmacao

    html = pagina(
        "/jogar?cena=navegacao&confirmar=3"
    )

    assert "Confirmar partida" in html
    assert "Continuar investigando" in html
    assert "Últimas decisões registradas" in html

    assert estado() == antes

    # Cancela a confirmacao

    pagina("/jogar?cena=navegacao")

    assert estado() == antes

    # Confirma o final

    html = agir("final", [3], "navegacao")

    depois = estado()

    verificar_transmissoes_finais(antes, depois)

    assert depois["final"] == 4
    assert depois["ecos"] == 0

    assert "FINAL IV" in html
    assert FINAIS[4]["titulo"] in html

    assert 20 not in depois["documentos_lidos"]
    assert 21 not in depois["documentos_lidos"]

    assert depois["registros_transmitidos"] == 1

    if identidade:

        assert "Darlan Voss" in html
        assert depois["confissao_transmitida"] == 1

    else:

        assert "Darlan Voss" not in html
        assert depois["confissao_transmitida"] == 0

    # Impede novas acoes apos o final

    agir("mover", [6])
    agir("eco")
    agir("final", [3])

    assert estado() == depois

    print(f"Final Abandono (identidade={identidade}): OK!")


# ========================================
# EXECUCAO DOS TESTES
# ========================================

if __name__ == "__main__":

    for arquivo in app.jinja_env.list_templates():
        app.jinja_env.get_template(arquivo)

    print("Templates: OK!")

 # Final Redencao

    preparar_partida(False, False)

    testar_comunicacoes_unificadas()

    testar_ecos()

    print("Pilha de Ecos e ordem LIFO: OK!")

    testar_final(1, 1, False)

 # Final Fuga e exploracao completa

    preparar_partida(True, True)

    testar_comunicacoes_unificadas()

    testar_final(1, 2, True)

    assert len(estado()["documentos_lidos"]) == 21
    assert len(estado()["puzzles_concluidos"]) == 6
    assert len(estado()["eventos_vistos"]) == 6

    print("Exploracao completa: OK!")
    print("Feedback de todos os puzzles: OK!")
    print("Nova sequencia da caixa-preta: OK!")

    # Final Ascensao

    preparar_partida(False, True)

    testar_final(2, 3, False)

        # Final Abandono

    testar_abandono(False)
    testar_abandono(True)

    # Reinicio

    cliente.post(
        "/nova-partida",
        follow_redirects=True
    )

    assert estado()["final"] == 0
    assert estado()["ecos"] == 0
    assert estado()["sala"] == 1
    assert estado()["inventario"] == []
    assert estado()["documentos_lidos"] == []
    assert estado()["eventos_vistos"] == []
    assert estado()["etapa_confronto"] == 0
   

    print("Reinicio: OK!")

    print("\nTODOS OS TESTES WEB PASSARAM!")
