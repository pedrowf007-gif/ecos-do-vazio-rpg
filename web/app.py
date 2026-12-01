from flask import Flask, jsonify, request, render_template, redirect, url_for
import atexit

from motor import lib, criar_partida, obter_estado
from narrativa import SALAS, CONEXOES, DESCRICOES, ITENS
from narrativa import PONTOS, PERGUNTAS, AVISOS


app = Flask(__name__)


# Ponteiro da partida armazenada em C
jogo = criar_partida()


# Acoes permitidas pelo servidor
# Nome da acao: (funcao C, numero de argumentos)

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


# Menu principal
@app.get("/")
def inicio():
    return render_template("index.html", estado=None)


# Apresenta a sala ou o ponto de interesse selecionado
@app.get("/jogar")
def jogar():
    estado_atual = obter_estado(jogo)
    sala = estado_atual["sala"]

    pontos = PONTOS.get(sala, {})
    cena = request.args.get("cena", "")
    ponto = pontos.get(cena)

    # Verifica se a cena pertence a sala atual
    if ponto is None:
        cena = ""

    pergunta = None

    # Consulta os dialogos de Ishaan
    if cena == "ishaan":
        pergunta = PERGUNTAS.get(
            request.args.get("pergunta")
        )

    # Objetos encontrados no ponto de interesse
    encontrados = []

    if ponto is not None:
        encontrados = [
            id for id in ponto.get("itens", [])
            if id in estado_atual["itens_sala"]
            and id not in estado_atual["itens_largados"]
        ]

    # Mensagem da ultima interacao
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
        aviso=AVISOS.get(aviso, ""),
        erro=aviso in ("erro", "cheio")
    )


# Inicia uma nova partida
@app.post("/nova-partida")
def nova_partida():
    reiniciar()

    return redirect(url_for("jogar"), code=303)


# Recebe as interacoes dos formularios HTML
@app.post("/interagir")
def acao_pagina():
    nome = request.form.get("acao")
    cena = request.form.get("cena", "")

    estado_atual = obter_estado(jogo)
    pontos = PONTOS.get(estado_atual["sala"], {})

    # Verifica se a cena pertence a sala atual
    if cena not in pontos:
        cena = ""

    # Verifica se a acao existe
    if nome not in ACOES:
        return redirect(
            url_for("jogar", cena=cena, aviso="erro"),
            code=303
        )

    funcao, quantidade = ACOES[nome]

    # Converte os argumentos recebidos em inteiros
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

    # Valida os argumentos antes de acessar o C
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

    # Objetos originais devem ser encontrados
    # em seus respectivos pontos de interesse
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

    # Executa a acao diretamente no motor C
    resultado = funcao(jogo, *argumentos)

    # Verifica se a acao foi realizada
    if resultado:

        # Ao mudar de sala, retorna para a visao geral
        if nome in ("mover", "continuar"):
            cena = ""

        return redirect(
            url_for("jogar", cena=cena, aviso=nome),
            code=303
        )

    # Mensagem especifica de inventario cheio
    if nome == "coletar":
        if (
            len(estado_atual["inventario"]) == 4
            and argumentos[0] in estado_atual["itens_sala"]
        ):
            return redirect(
                url_for("jogar", cena=cena, aviso="cheio"),
                code=303
            )

    # A acao nao foi permitida pelo motor
    return redirect(
        url_for("jogar", cena=cena, aviso="erro"),
        code=303
    )


# ========================================
# ROTAS DE INTEGRACAO E TESTES
# ========================================


# Retorna o estado atual da partida
@app.get("/estado")
def estado():
    return jsonify(obter_estado(jogo))


# Recebe uma acao no formato JSON
@app.post("/acao")
def acao():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify(erro="Pedido invalido."), 400

    nome = dados.get("acao")
    argumentos = dados.get("argumentos", [])

    # Verifica se a acao existe
    if not isinstance(nome, str) or nome not in ACOES:
        return jsonify(erro="Acao desconhecida."), 400

    funcao, quantidade = ACOES[nome]

    # Verifica os argumentos antes de chamar o C
    if (
        not isinstance(argumentos, list)
        or len(argumentos) != quantidade
        or any(
            type(v) is not int
            or not -2147483648 <= v <= 2147483647
            for v in argumentos
        )
    ):
        return jsonify(erro="Argumentos invalidos."), 400

    # Executa a funcao diretamente no motor C
    resultado = funcao(jogo, *argumentos)

    return jsonify(
        ok=bool(resultado),
        resultado=resultado,
        estado=obter_estado(jogo)
    ), 200 if resultado else 409


# Reinicia a partida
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


# Libera a memoria ao encerrar o servidor normalmente
@atexit.register
def encerrar():
    global jogo

    if jogo:
        lib.liberar_jogo(jogo)
        jogo = None


# Inicializa o servidor Flask
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        threaded=False,
        use_reloader=False
    )
