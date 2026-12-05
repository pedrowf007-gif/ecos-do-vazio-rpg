
from flask import Flask, jsonify, request, render_template, redirect, url_for
import atexit
from narrativa import EVENTOS
from motor import lib, criar_partida, obter_estado
from narrativa import DESTINATARIOS
from narrativa import ESCOLHAS_MENSAGEM
from narrativa import ESCOLHAS_REGISTROS
from narrativa import ESCOLHAS_CONFISSAO
from narrativa import SALAS, CONEXOES, DESCRICOES, ITENS
from narrativa import PONTOS, PERGUNTAS, AVISOS
from narrativa import DOCUMENTOS, PUZZLES
from narrativa import FINAIS
from narrativa import AVISOS_PUZZLES


app = Flask(__name__)

# Ponteiro da partida armazenada em C
jogo = criar_partida()


# Acoes permitidas pelo servidor

ACOES = {
    "mover": (lib.mover_jogador, 1),
    "coletar": (lib.coletar_item, 1),
    "largar": (lib.largar_item, 1),
    "usar": (lib.usar_item, 1),
    "sequencia": (lib.resolver_sequencia, 4),
    "identificar": (lib.identificar_jogador, 2),
    "ler": (lib.ler_documento, 1),
    "plaqueta": (lib.examinar_plaqueta, 0),
    "janela": (lib.examinar_janela, 0),
    "continuar": (lib.continuar_evento, 0),
    "autorizar": (lib.autorizar_contencao, 0),
    "mensagem": (lib.configurar_mensagem, 3),
    "registros": (lib.configurar_registros, 1),
    "confissao": (lib.configurar_confissao, 1),
    "eco": (lib.desfazer_eco, 0),
    "final": (lib.confirmar_final, 1)
}


# ========================================
# INTERFACE WEB
# ========================================

@app.get("/")
def inicio():
    return render_template("index.html", estado=None)


@app.get("/jogar")
def jogar():

    estado_atual = obter_estado(jogo)
    sala = estado_atual["sala"]

    pontos = PONTOS.get(sala, {})
    cena = request.args.get("cena", "")
    ponto = pontos.get(cena)

    if ponto is None:
        cena = ""

    pergunta = None

    # Dialogos de Ishaan

    if cena == "ishaan":
        pergunta = PERGUNTAS.get(
            request.args.get("pergunta")
        )

    # Objetos encontrados

    encontrados = []

    if ponto is not None:
        encontrados = [
            id for id in ponto.get("itens", [])
            if id in estado_atual["itens_sala"]
            and id not in estado_atual["itens_largados"]
        ]

    # Navegacao pelo diario de bordo

    diario = request.args.get("diario") == "1"

    documento = request.args.get(
        "documento",
        type=int
    )

    # Impede a leitura de documentos nao descobertos

    if (
        documento not in DOCUMENTOS
        or documento not in estado_atual["documentos_lidos"]
    ):
        documento = None

    # Consulta o evento de terror pendente

    evento = EVENTOS.get(estado_atual["evento"])

    # Verifica as consequencias narrativas
    # dos eventos que ja aconteceram

    descricao_extra = ""

    for id in estado_atual["eventos_vistos"]:

        dados_evento = EVENTOS.get(id)

        if (
            dados_evento is not None
            and dados_evento["sala"] == sala
        ):
            descricao_extra = dados_evento["depois"]

    # Consulta as escolhas finais permitidas pelo motor C

    escolhas_finais = []

    if sala == 9 and cena == "confronto":

        for escolha in (1, 2):

            if lib.prever_final(jogo, escolha):
                escolhas_finais.append(escolha)

    # Consulta a escolha que aguarda confirmacao

    confirmacao = request.args.get(
        "confirmar",
        default=0,
        type=int
    )

    if confirmacao not in escolhas_finais:
        confirmacao = 0

    # Consulta os avisos das interacoes e dos puzzles

    aviso = request.args.get("aviso", "")

    return render_template(
        "index.html",
        estado=estado_atual,
        salas=SALAS,
        conexoes=CONEXOES,
        descricoes=DESCRICOES,
        itens=ITENS,
        pontos=pontos,
        ponto=ponto,
        cena=cena,
        perguntas=PERGUNTAS,
        pergunta=pergunta,
        encontrados=encontrados,
        documentos=DOCUMENTOS,
        puzzles=PUZZLES,
        diario=diario,
        documento=documento,
        evento=evento,
        descricao_extra=descricao_extra,
        destinatarios=DESTINATARIOS,
        escolhas_mensagem=ESCOLHAS_MENSAGEM,
        escolhas_registros=ESCOLHAS_REGISTROS,
        escolhas_confissao=ESCOLHAS_CONFISSAO,
        finais=FINAIS,
        escolhas_finais=escolhas_finais,
        confirmacao=confirmacao,
        aviso=AVISOS.get(aviso, ""),
        aviso_puzzle=AVISOS_PUZZLES.get(aviso),
        erro=aviso in (
            "erro",
            "cheio",
            "sequencia-incorreta"
        ) or aviso.startswith("puzzle-falha-")
    )


# Inicia uma nova partida

@app.post("/nova-partida")
def nova_partida():

    reiniciar()

    return redirect(
        url_for("jogar"),
        code=303
    )


# Recebe as interacoes dos formularios HTML

@app.post("/interagir")
def acao_pagina():

    nome = request.form.get("acao")
    cena = request.form.get("cena", "")

    estado_atual = obter_estado(jogo)
    pontos = PONTOS.get(estado_atual["sala"], {})

    if cena not in pontos:
        cena = ""

    # Verifica se a acao existe

    if nome not in ACOES:
        return redirect(
            url_for("jogar", cena=cena, aviso="erro"),
            code=303
        )

    funcao, quantidade = ACOES[nome]

    # Converte os argumentos em inteiros

    try:
        argumentos = [
            int(valor)
            for valor in request.form.getlist("argumentos")
        ]

    except ValueError:
        return redirect(
            url_for("jogar", cena=cena, aviso="erro"),
            code=303
        )

    # Valida os argumentos

    if (
        len(argumentos) != quantidade
        or any(
            not -2147483648 <= valor <= 2147483647
            for valor in argumentos
        )
    ):
        return redirect(
            url_for("jogar", cena=cena, aviso="erro"),
            code=303
        )

    # Objetos precisam ser encontrados
    # nos pontos de interesse correspondentes

    if nome == "coletar":

        id = argumentos[0]

        objetos_ponto = pontos.get(
            cena, {}
        ).get("itens", [])

        if (
            id not in objetos_ponto
            and id not in estado_atual["itens_largados"]
        ):
            return redirect(
                url_for("jogar", cena=cena, aviso="erro"),
                code=303
            )

    # Documentos precisam ser descobertos
    # nos pontos de interesse correspondentes

    if nome == "ler":

        id = argumentos[0]

        documentos_ponto = pontos.get(
            cena, {}
        ).get("documentos", [])

        if (
            id not in documentos_ponto
            and id not in estado_atual["documentos_lidos"]
        ):
            return redirect(
                url_for("jogar", cena=cena, aviso="erro"),
                code=303
            )

    # Executa a acao diretamente no motor C

    resultado = funcao(jogo, *argumentos)

    # ========================================
    # ACOES REALIZADAS COM SUCESSO
    # ========================================

    if resultado:

        codigo_aviso = nome

        # Puzzles de sequencia

        if nome == "sequencia":

            codigo_aviso = f"puzzle-sucesso-{argumentos[0]}"

        # Recuperacao de identidade

        elif nome == "identificar":

            codigo_aviso = "puzzle-sucesso-6"

        # Puzzles que dependem do uso de objetos

        elif nome == "usar":

            # Abertura da porta criogenica

            if (
                estado_atual["sala"] == 1
                and argumentos[0] == 1
            ):

                codigo_aviso = "puzzle-sucesso-1"

            # Recuperacao dos dados cientificos

            elif (
                estado_atual["sala"] == 7
                and argumentos[0] == 4
            ):

                codigo_aviso = "puzzle-dados"

        # Retorna a descricao da localidade

        if nome in ("mover", "continuar"):
            cena = ""

        # Abre a pagina do documento encontrado.
        # D01 e D09 permanecem em suas cenas originais.

        if nome == "ler" and argumentos[0] not in (1, 9):

            return redirect(
                url_for(
                    "jogar",
                    cena=cena,
                    documento=argumentos[0]
                ),
                code=303
            )

        return redirect(
            url_for(
                "jogar",
                cena=cena,
                aviso=codigo_aviso
            ),
            code=303
        )

    # ========================================
    # FALHAS NOS PUZZLES
    # ========================================

    # Sequencia incorreta de um puzzle disponivel

    if (
        nome == "sequencia"
        and argumentos[0] in (2, 3, 4, 5)
        and argumentos[0] in estado_atual["puzzles_disponiveis"]
    ):

        return redirect(
            url_for(
                "jogar",
                cena=cena,
                aviso=f"puzzle-falha-{argumentos[0]}"
            ),
            code=303
        )

    # Tentativa incorreta de recuperar a identidade

    if (
        nome == "identificar"
        and 6 in estado_atual["puzzles_disponiveis"]
    ):

        return redirect(
            url_for(
                "jogar",
                cena=cena,
                aviso="puzzle-falha-6"
            ),
            code=303
        )

    # Inventario cheio

    if nome == "coletar":

        if (
            len(estado_atual["inventario"]) == 4
            and argumentos[0] in estado_atual["itens_sala"]
        ):

            return redirect(
                url_for(
                    "jogar",
                    cena=cena,
                    aviso="cheio"
                ),
                code=303
            )

    # Acao nao permitida pelo motor

    return redirect(
        url_for("jogar", cena=cena, aviso="erro"),
        code=303
    )


# ========================================
# ROTAS DE INTEGRACAO E TESTES
# ========================================

@app.get("/estado")
def estado():
    return jsonify(obter_estado(jogo))


@app.post("/acao")
def acao():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):

        return jsonify(
            erro="Pedido invalido."
        ), 400

    nome = dados.get("acao")
    argumentos = dados.get("argumentos", [])

    if not isinstance(nome, str) or nome not in ACOES:

        return jsonify(
            erro="Acao desconhecida."
        ), 400

    funcao, quantidade = ACOES[nome]

    if (
        not isinstance(argumentos, list)
        or len(argumentos) != quantidade
        or any(
            type(v) is not int
            or not -2147483648 <= v <= 2147483647
            for v in argumentos
        )
    ):

        return jsonify(
            erro="Argumentos invalidos."
        ), 400

    resultado = funcao(jogo, *argumentos)

    return jsonify(
        ok=bool(resultado),
        resultado=resultado,
        estado=obter_estado(jogo)
    ), 200 if resultado else 409


@app.post("/reiniciar")
def reiniciar():

    global jogo

    novo = criar_partida()

    lib.liberar_jogo(jogo)

    jogo = novo

    return jsonify(
        ok=True,
        estado=obter_estado(jogo)
    )


# ========================================
# GERENCIAMENTO DO SERVIDOR
# ========================================

@atexit.register
def encerrar():

    global jogo

    if jogo:

        lib.liberar_jogo(jogo)
        jogo = None


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        threaded=False,
        use_reloader=False
    )
