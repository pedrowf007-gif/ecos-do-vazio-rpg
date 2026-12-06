
from motor import lib, criar_partida, obter_estado

jogo = criar_partida()


# Movimentacao auxiliar para os testes
def mover(sala):
    assert lib.mover_jogador(jogo, sala)

    if lib.evento_atual(jogo):
        assert lib.continuar_evento(jogo)


try:
    # Testa o estado inicial
    assert obter_estado(jogo)["sala"] == 1
    assert obter_estado(jogo)["inventario"] == []

    # Testa a porta trancada
    assert not lib.mover_jogador(jogo, 2)

    # Abre a porta criogenica
    assert lib.coletar_item(jogo, 1)
    assert lib.usar_item(jogo, 1)

    mover(2)

    # Testa largar e recuperar objetos
    assert lib.largar_item(jogo, 1)

    mover(3)

    assert not lib.coletar_item(jogo, 1)

    # Coleta itens e documentos dos alojamentos
    assert lib.ler_documento(jogo, 4)
    assert lib.coletar_item(jogo, 2)
    assert lib.coletar_item(jogo, 3)

    mover(2)

    assert lib.coletar_item(jogo, 1)

    print("Python + inventario + salas: OK!")

    # Restaura a energia
    mover(4)

    assert lib.usar_item(jogo, 2)
    assert not lib.resolver_sequencia(jogo, 2, 2, 1, 3)
    assert lib.resolver_sequencia(jogo, 2, 1, 2, 3)

    assert lib.coletar_item(jogo, 4)

    mover(2)
    mover(5)
    mover(6)

    # Abre o laboratorio
    assert lib.usar_item(jogo, 3)

    mover(7)

    # Recupera os dados
    assert lib.resolver_sequencia(jogo, 3, 1, 2, 3)
    assert lib.coletar_item(jogo, 5)
    assert lib.usar_item(jogo, 4)
    assert lib.ler_documento(jogo, 13)

    mover(6)

    # Caixa-preta bloqueada antes da instalacao
    assert not lib.resolver_sequencia(jogo, 4, 3, 1, 2)

    # Instala a unidade de dados
    assert lib.usar_item(jogo, 5)

    # Testa a ordem alfabetica incorreta: A, B, C
    assert not lib.resolver_sequencia(jogo, 4, 1, 2, 3)

    assert 4 not in obter_estado(jogo)["puzzles_concluidos"]
    assert obter_estado(jogo)["ano"] == 0
    assert lib.local_item(jogo, 7) == -2
    assert lib.local_item(jogo, 5) == -1

    # Testa a nova sequencia correta: C, A, B
    assert lib.resolver_sequencia(jogo, 4, 3, 1, 2)

    assert 4 in obter_estado(jogo)["puzzles_concluidos"]
    assert lib.local_item(jogo, 7) == 6

    assert lib.ler_documento(jogo, 15)

    assert obter_estado(jogo)["ano"] == 2150

    # Impede a repeticao do puzzle concluido
    assert not lib.resolver_sequencia(jogo, 4, 3, 1, 2)

    print("Nova sequencia da caixa-preta: OK!")
    print("Python + puzzles: OK!")

    # Testa a pilha de Ecos
    assert lib.configurar_mensagem(jogo, 3, 1, 1)
    assert lib.configurar_mensagem(jogo, 3, 2, 0)

    assert obter_estado(jogo)["ecos"] == 2

    assert lib.desfazer_eco(jogo)

    assert lib.mensagem_escolhida(jogo, 3) == 1
    assert lib.anexo_soraya(jogo)

    # Acessa a contencao
    assert lib.autorizar_contencao(jogo)

    mover(9)

   
    # ========================================
    # CONFRONTO SEQUENCIAL
    # ========================================

    assert obter_estado(jogo)["etapa_confronto"] == 0

    # Impede a leitura antecipada dos dialogos
    assert not lib.ler_documento(jogo, 20)
    assert not lib.ler_documento(jogo, 21)

    # Impede finalizar antes do confronto
    assert not lib.confirmar_final(jogo, 1)

    # Inicia a conversa
    assert lib.iniciar_confronto(jogo)

    assert obter_estado(jogo)["etapa_confronto"] == 1

    # Impede iniciar novamente
    assert not lib.iniciar_confronto(jogo)

    # Impede sair da contencao
    assert not lib.mover_jogador(jogo, 6)

    # Impede pular etapas
    assert not lib.avancar_confronto(jogo, 5)

    # Avanca sequencialmente
    for etapa in range(1, 6):

        assert obter_estado(jogo)["etapa_confronto"] == etapa

        assert not lib.confirmar_final(jogo, 1)

        assert lib.avancar_confronto(jogo, etapa)

        # Impede repetir a mesma etapa
        assert not lib.avancar_confronto(jogo, etapa)

        assert obter_estado(jogo)["etapa_confronto"] == etapa + 1

    # Verifica a conclusao do confronto
    assert obter_estado(jogo)["etapa_confronto"] == 6

    assert lib.documento_lido(jogo, 20)
    assert lib.documento_lido(jogo, 21)

    assert not lib.avancar_confronto(jogo, 6)

    print("Python + confronto sequencial: OK!")


    # Final Redencao
    assert lib.confirmar_final(jogo, 1) == 1

    assert obter_estado(jogo)["final"] == 1
    assert lib.mensagem_enviada(jogo, 3)
    assert obter_estado(jogo)["ecos"] == 0

    # Impede novas acoes apos o final
    assert not lib.mover_jogador(jogo, 6)

    print("Python + Ecos + final: OK!")

finally:
    # Libera a memoria mesmo se um teste falhar
    lib.liberar_jogo(jogo)


print("Todos os testes de integracao passaram!")
