from flask import Flask, jsonify, request, render_template, redirect, url_for
import atexit

from motor import lib, criar_partida, obter_estado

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


# Retorna o estado atual da partida
# Exibe a interface do jogo
@app.get("/")

# Menu principal
@app.get("/")
def inicio():
    return render_template("index.html", estado=None)


# Tela da partida
@app.get("/jogar")
def jogar():
    return render_template(
        "index.html",
        estado=obter_estado(jogo)
    )


# Inicia uma nova partida
@app.post("/nova-partida")
def nova_partida():
    reiniciar()

    return redirect(url_for("jogar"))
    return render_template("index.html")


# Retorna o estado atual da partida
@app.get("/estado")
def estado():
    return jsonify(obter_estado(jogo))


# Recebe uma acao enviada pelo jogador
@app.post("/acao")
def acao():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify(erro="Pedido invalido."), 400

    nome = dados.get("acao")
    argumentos = dados.get("argumentos", [])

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
