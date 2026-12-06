
from flask import Flask, jsonify, request, render_template, redirect, url_for, session, g, abort
import atexit
import os
import secrets
from time import monotonic
from threading import Lock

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
from narrativa import NARRATIVAS_CONFRONTO


app = Flask(__name__)


# ========================================
# CONFIGURACAO DAS SESSOES
# ========================================

app.secret_key = (
    os.environ.get("SECRET_KEY")
    or secrets.token_hex(32)
)

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=(
        os.environ.get("ECOS_HTTPS") == "1"
    )
)


# ========================================
# GERENCIAMENTO DAS PARTIDAS INDIVIDUAIS
# ========================================

# Dicionario de partidas armazenadas no servidor
partidas = {}

# Impede acessos simultaneos ao motor C
trava_partidas = Lock()

# Limite de partidas armazenadas
MAX_PARTIDAS = 100

# Tempo maximo de inatividade: seis horas
TEMPO_EXPIRACAO = 6 * 60 * 60


# Libera partidas abandonadas

def limpar_partidas_inativas():

    agora = monotonic()

    expiradas = []

    for id_partida, dados in partidas.items():

        tempo_inativo = agora - dados["ultimo_acesso"]

        if tempo_inativo >= TEMPO_EXPIRACAO:

            expiradas.append(id_partida)

    for id_partida in expiradas:

        lib.liberar_jogo(
            partidas[id_partida]["jogo"]
        )

        del partidas[id_partida]


# Identifica a partida antes de cada requisicao

@app.before_request
def carregar_partida():

    # O menu e os arquivos estaticos
    # nao precisam acessar o motor C

    if request.endpoint in (
        None,
        "inicio",
        "static"
    ):
        return

    # Protege o acesso as partidas

    trava_partidas.acquire()

    g.trava_adquirida = True

    # Remove partidas inativas

    limpar_partidas_inativas()

    # Recupera o identificador do navegador

    id_partida = session.get("partida_id")

    # Cria uma partida caso ainda nao exista

    if id_partida not in partidas:

        if len(partidas) >= MAX_PARTIDAS:

            abort(
                503,
                description="Limite de partidas atingido."
            )

        id_partida = secrets.token_hex(32)

        partidas[id_partida] = {
            "jogo": criar_partida(),
            "ultimo_acesso": monotonic()
        }

        session["partida_id"] = id_partida

    # Atualiza o ultimo acesso

    partidas[id_partida]["ultimo_acesso"] = monotonic()

    # Disponibiliza a partida para esta requisicao

    g.id_partida = id_partida
    g.jogo = partidas[id_partida]["jogo"]


# Impede armazenar paginas antigas da partida no cache

@app.after_request
def evitar_cache(resposta):

    if request.endpoint != "static":

        resposta.headers["Cache-Control"] = "no-store"

    return resposta


# Libera a trava ao terminar a requisicao

@app.teardown_request
def liberar_trava(erro=None):

    if g.pop("trava_adquirida", False):

        trava_partidas.release()


# ========================================
# ACOES PERMITIDAS PELO SERVIDOR
# ========================================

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
    "iniciar_confronto": (lib.iniciar_confronto, 0),
    "avancar_confronto": (lib.avancar_confronto, 1),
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

    return render_template(
        "index.html",
        estado=None
    )


@app.get("/jogar")
def jogar():

    jogo = g.jogo

    estado_atual = obter_estado(jogo)
    sala = estado_atual["sala"]

    pontos = PONTOS.get(sala, {})
    cena = request.args.get("cena", "")

    # Consulta a etapa atual do confronto

    etapa = estado_atual["etapa_confronto"]

    if sala == 9:

        # Exploracao antes do confronto

        if etapa == 0:

            pontos = {
                chave: dados
                for chave, dados in pontos.items()
                if chave in (
                    "camara-contencao",
                    "selos",
                    "estrutura-contencao",
                    "coro"
                )
            }

        # Dialogo em andamento

        elif etapa < 6:

            cena = "confronto"

        # Ultima decisao

        elif cena != "comunicacoes":

            cena = "confronto"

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

    # Suspende a leitura durante o confronto

    if etapa:

        diario = False
        documento = None

    # Consulta o evento de terror pendente

    evento = EVENTOS.get(
        estado_atual["evento"]
    )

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

    # Finais disponiveis na contencao

    if sala == 9 and cena == "confronto":

        for escolha in (1, 2):

            if lib.prever_final(jogo, escolha):

                escolhas_finais.append(escolha)

    # Final alternativo na capsula

    elif sala == 8 and cena == "navegacao":

        if lib.prever_final(jogo, 3):

            escolhas_finais.append(3)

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
        narrativas_confronto=NARRATIVAS_CONFRONTO,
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
            "sequencia-incorreta",
            "comunicacoes-erro"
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

    jogo = g.jogo

    nome = request.form.get("acao")
    cena = request.form.get("cena", "")

    estado_atual = obter_estado(jogo)
    pontos = PONTOS.get(estado_atual["sala"], {})

    if cena not in pontos:

        cena = ""

    # Verifica se a acao existe

    if nome not in ACOES:

        return redirect(
            url_for(
                "jogar",
                cena=cena,
                aviso="erro"
            ),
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
            url_for(
                "jogar",
                cena=cena,
                aviso="erro"
            ),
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
            url_for(
                "jogar",
                cena=cena,
                aviso="erro"
            ),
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
                url_for(
                    "jogar",
                    cena=cena,
                    aviso="erro"
                ),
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
                url_for(
                    "jogar",
                    cena=cena,
                    aviso="erro"
                ),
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

            codigo_aviso = (
                f"puzzle-sucesso-{argumentos[0]}"
            )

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

        # Mantem a progressao do confronto

        elif nome in (
            "iniciar_confronto",
            "avancar_confronto"
        ):

            cena = "confronto"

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
        url_for(
            "jogar",
            cena=cena,
            aviso="erro"
        ),
        code=303
    )


# ========================================
# FORMULARIO UNIFICADO DE COMUNICACOES
# ========================================

@app.post("/comunicacoes")
def salvar_comunicacoes():

    jogo = g.jogo

    estado_atual = obter_estado(jogo)

    # Retorna ao terminal com um aviso

    def voltar(aviso):

        return redirect(
            url_for(
                "jogar",
                cena="comunicacoes",
                aviso=aviso
            ),
            code=303
        )

    # Verifica se o terminal pode ser utilizado

    if (
        estado_atual["sala"] not in (6, 9)
        or estado_atual["evento"]
        or estado_atual["final"]
        or (
            estado_atual["sala"] == 9
            and estado_atual["etapa_confronto"] != 6
        )
        or 2 not in estado_atual["puzzles_concluidos"]
    ):

        return voltar("erro")

    # Valores atuais das escolhas disponiveis

    campos = {}

    for mensagem in estado_atual["mensagens"]:

        id = mensagem["id"]

        campos[f"mensagem_{id}"] = mensagem["escolha"]

    # O anexo pertence exclusivamente a Soraya

    if (
        "mensagem_3" in campos
        and 15 in estado_atual["documentos_lidos"]
    ):

        campos["anexo_soraya"] = (
            estado_atual["anexo_soraya"]
        )

    # Registros cientificos recuperados

    if estado_atual["dados"]:

        campos["registros"] = (
            estado_atual["registros"]
        )

    # Confissao disponivel apos descobrir a identidade

    if 6 in estado_atual["puzzles_concluidos"]:

        campos["confissao"] = (
            estado_atual["confissao"]
        )

    # Impede o envio de campos indisponiveis
    # ou de valores duplicados para o mesmo campo

    for campo in request.form:

        if (
            campo not in campos
            or len(request.form.getlist(campo)) != 1
        ):

            return voltar("comunicacoes-erro")

    # Recebe e valida os valores do formulario

    try:

        valores = {}

        for campo, anterior in campos.items():

            valores[campo] = int(
                request.form.get(campo, anterior)
            )

            if valores[campo] not in (0, 1, 2, 3):

                return voltar("comunicacoes-erro")

    except ValueError:

        return voltar("comunicacoes-erro")

    # Lista temporaria de alteracoes
    # Apenas decisoes diferentes serao executadas

    alteracoes = []

    # ========================================
    # MENSAGENS PESSOAIS
    # ========================================

    for mensagem in estado_atual["mensagens"]:

        id = mensagem["id"]
        anterior = mensagem["escolha"]

        escolha = valores[f"mensagem_{id}"]

        anexo = 0
        anexo_anterior = 0

        if id == 3:

            anexo_anterior = estado_atual["anexo_soraya"]

            anexo = valores.get(
                "anexo_soraya",
                anexo_anterior
            )

            if anexo not in (0, 1):

                return voltar("comunicacoes-erro")

            # Silencio nao permite anexos

            if escolha == 3:

                anexo = 0

            # Nao permite anexar sem escolher uma mensagem

            if escolha == 0 and anexo:

                return voltar("comunicacoes-erro")

        # Registra apenas escolhas modificadas

        if (
            escolha != anterior
            or anexo != anexo_anterior
        ):

            alteracoes.append((
                lib.configurar_mensagem,
                (id, escolha, anexo)
            ))

    # ========================================
    # REGISTROS CIENTIFICOS
    # ========================================

    if "registros" in valores:

        escolha = valores["registros"]

        if escolha != estado_atual["registros"]:

            alteracoes.append((
                lib.configurar_registros,
                (escolha,)
            ))

    # ========================================
    # CONFISSAO
    # ========================================

    if "confissao" in valores:

        escolha = valores["confissao"]

        if escolha != estado_atual["confissao"]:

            alteracoes.append((
                lib.configurar_confissao,
                (escolha,)
            ))

    # Nenhuma escolha foi modificada

    if not alteracoes:

        return voltar("comunicacoes-iguais")

    # ========================================
    # EXECUTA AS DECISOES NO MOTOR C
    # ========================================

    aplicadas = 0

    for funcao, argumentos in alteracoes:

        resultado = funcao(jogo, *argumentos)

        if not resultado:

            # Se alguma decisao falhar, desfaz somente
            # as alteracoes realizadas neste formulario

            for i in range(aplicadas):

                lib.desfazer_eco(jogo)

            return voltar("comunicacoes-erro")

        aplicadas += 1

    # Todas as decisoes foram registradas

    return voltar("comunicacoes-sucesso")


# ========================================
# ROTAS DE INTEGRACAO E TESTES
# ========================================

@app.get("/estado")
def estado():

    return jsonify(
        obter_estado(g.jogo)
    )


@app.post("/acao")
def acao():

    jogo = g.jogo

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


# ========================================
# REINICIO INDIVIDUAL DA PARTIDA
# ========================================

@app.post("/reiniciar")
def reiniciar():

    id_partida = g.id_partida

    anterior = g.jogo

    # Cria uma nova partida antes de liberar a antiga

    novo = criar_partida()

    # Atualiza somente a partida deste jogador

    partidas[id_partida]["jogo"] = novo

    partidas[id_partida]["ultimo_acesso"] = monotonic()

    g.jogo = novo

    # Libera a memoria da partida anterior

    lib.liberar_jogo(anterior)

    return jsonify(
        ok=True,
        estado=obter_estado(novo)
    )


# ========================================
# GERENCIAMENTO DO SERVIDOR
# ========================================

@atexit.register
def encerrar():

    with trava_partidas:

        for dados in partidas.values():

            lib.liberar_jogo(dados["jogo"])

        partidas.clear()


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        threaded=False,
        use_reloader=False
    )
