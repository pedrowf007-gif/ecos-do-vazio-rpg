import ctypes
from pathlib import Path

# Localizacao da biblioteca compartilhada
caminho = Path(__file__).resolve().parent / "libecos.so"
lib = ctypes.CDLL(str(caminho))

Ponteiro = ctypes.c_void_p
Inteiro = ctypes.c_int

# Criacao e liberacao da partida
lib.criar_jogo.argtypes = []
lib.criar_jogo.restype = Ponteiro

lib.liberar_jogo.argtypes = [Ponteiro]
lib.liberar_jogo.restype = None

# Funcoes agrupadas pela quantidade de argumentos
# inteiros recebidos depois do ponteiro do jogo
funcoes = {
    0: [
        "sala_atual",
        "quantidade_itens",
        "protocolo_concluido",
        "dados_carregados",
        "painel_capsula_aberto",
        "autorizar_contencao",
        "etapa_confronto_atual",
        "iniciar_confronto",
        "examinar_plaqueta",
        "plaqueta_examinada",
        "ano_atual",
        "evento_atual",
        "continuar_evento",
        "examinar_janela",
        "anexo_soraya",
        "registros_escolhidos",
        "confissao_escolhida",
        "quantidade_ecos",
        "desfazer_eco",
        "final_atual",
        "registros_transmitidos",
        "confissao_transmitida"
    ],

        1: [
        "local_item",
        "item_largado",
        "item_do_inventario",
        "pode_mover",
        "mover_jogador",
        "coletar_item",
        "largar_item",
        "usar_item",
        "puzzle_disponivel",
        "puzzle_concluido",
        "documento_disponivel",
        "ler_documento",
        "documento_lido",
        "evento_visto",
        "destinatario_disponivel",
        "configurar_registros",
        "configurar_confissao",
        "mensagem_escolhida",
        "prever_final",
        "avancar_confronto",
        "confirmar_final",
        "mensagem_enviada"
    ],

    2: [
        "identificar_jogador"
    ],

    3: [
        "configurar_mensagem"
    ],

    4: [
        "resolver_sequencia"
    ]
}

# Configura os tipos de cada funcao C
for quantidade, nomes in funcoes.items():
    for nome in nomes:
        funcao = getattr(lib, nome)

        funcao.argtypes = [Ponteiro] + [Inteiro] * quantidade
        funcao.restype = Inteiro


# Cria uma partida utilizando o motor C
def criar_partida():
    jogo = lib.criar_jogo()

    if not jogo:
        raise MemoryError("Nao foi possivel criar a partida em C.")

    return jogo


# Consulta o estado atual diretamente no C
def obter_estado(jogo):
    sala = lib.sala_atual(jogo)
    quantidade = lib.quantidade_itens(jogo)

    return {
        "sala": sala,

        "ano": lib.ano_atual(jogo),

        "inventario": [
            lib.item_do_inventario(jogo, i)
            for i in range(quantidade)
        ],

        "itens_sala": [
            i for i in range(1, 8)
            if lib.local_item(jogo, i) == sala
        ],

                "itens_largados": [
            i for i in range(1, 8)
            if lib.local_item(jogo, i) == sala
            and lib.item_largado(jogo, i)
        ],

        "saidas": [
            i for i in range(1, 10)
            if lib.pode_mover(jogo, i)
        ],

        "documentos_disponiveis": [
            i for i in range(1, 22)
            if lib.documento_disponivel(jogo, i)
        ],

        "documentos_lidos": [
            i for i in range(1, 22)
            if lib.documento_lido(jogo, i)
        ],

        "puzzles_disponiveis": [
            i for i in range(1, 7)
            if lib.puzzle_disponivel(jogo, i)
        ],

        "puzzles_concluidos": [
            i for i in range(1, 7)
            if lib.puzzle_concluido(jogo, i)
        ],

        "evento": lib.evento_atual(jogo),

        "eventos_vistos": [
            i for i in range(1, 7)
            if lib.evento_visto(jogo, i)
        ],

        "plaqueta": lib.plaqueta_examinada(jogo),

        "protocolo": lib.protocolo_concluido(jogo),

        "dados": lib.dados_carregados(jogo),

        "painel": lib.painel_capsula_aberto(jogo),

        "instalados": [
            i for i in range(1, 8)
            if lib.local_item(jogo, i) == -1
        ],

        "mensagens": [
            {
                "id": i,
                "escolha": lib.mensagem_escolhida(jogo, i),
                "enviada": lib.mensagem_enviada(jogo, i)
            }
            for i in range(1, 8)
            if lib.destinatario_disponivel(jogo, i)
        ],

        "anexo_soraya": lib.anexo_soraya(jogo),

        "registros": lib.registros_escolhidos(jogo),

        "confissao": lib.confissao_escolhida(jogo),

        "ecos": lib.quantidade_ecos(jogo),

        "etapa_confronto": lib.etapa_confronto_atual(jogo),

        "final": lib.final_atual(jogo),

        "registros_transmitidos": lib.registros_transmitidos(jogo),

        "confissao_transmitida": lib.confissao_transmitida(jogo)
    }
