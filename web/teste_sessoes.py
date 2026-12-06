from app import app, partidas, TEMPO_EXPIRACAO
import teste_web as testes


app.testing = True


# Consulta o estado de um jogador especifico

def consultar(jogador):

    resposta = jogador.get("/estado")

    assert resposta.status_code == 200

    return resposta.get_json()


# ========================================
# TESTE DAS PARTIDAS INDIVIDUAIS
# ========================================

def testar_sessoes():

    jogador_a = app.test_client()
    jogador_b = app.test_client()

    cliente_original = testes.cliente

    try:

        # Cria duas partidas independentes

        inicial_a = consultar(jogador_a)
        inicial_b = consultar(jogador_b)

        assert inicial_a == inicial_b

        assert inicial_a["sala"] == 1
        assert inicial_b["sala"] == 1

        assert inicial_a["inventario"] == []
        assert inicial_b["inventario"] == []

        print("Criacao de sessoes independentes: OK!")


        # ========================================
        # INVENTARIOS INDEPENDENTES
        # ========================================

        resposta = jogador_a.post(
            "/acao",
            json={
                "acao": "coletar",
                "argumentos": [1]
            }
        )

        assert resposta.status_code == 200

        assert consultar(jogador_a)["inventario"] == [1]

        assert consultar(jogador_b)["inventario"] == []

        print("Inventarios independentes: OK!")


        # ========================================
        # PROGRESSOS INDEPENDENTES
        # ========================================

        testes.cliente = jogador_a

        testes.preparar_partida(False, False)

        estado_a = consultar(jogador_a)

        assert estado_a["sala"] == 6

        assert consultar(jogador_b) == inicial_b

        # Prepara uma partida diferente para B

        testes.cliente = jogador_b

        testes.preparar_partida(True, True)

        estado_b = consultar(jogador_b)

        assert 6 in estado_b["puzzles_concluidos"]
        assert 5 in estado_b["puzzles_concluidos"]

        assert 6 not in estado_a["puzzles_concluidos"]
        assert 5 not in estado_a["puzzles_concluidos"]

        assert consultar(jogador_a) == estado_a

        print("Progressos independentes: OK!")


        # ========================================
        # DECISOES E ECOS INDEPENDENTES
        # ========================================

        testes.cliente = jogador_a

        testes.agir(
            "mensagem",
            [1, 2, 0],
            "comunicacoes"
        )

        assert consultar(jogador_a)["ecos"] == 1

        assert consultar(jogador_b) == estado_b

        testes.cliente = jogador_b

        testes.agir(
            "registros",
            [2],
            "comunicacoes"
        )

        estado_b = consultar(jogador_b)

        assert estado_b["registros"] == 2
        assert estado_b["ecos"] == 1

        assert consultar(jogador_a)["registros"] == 0

        print("Decisoes e Ecos independentes: OK!")


        # ========================================
        # FINAL INDEPENDENTE
        # ========================================

        testes.cliente = jogador_a

        testes.testar_final(1, 1, False)

        assert consultar(jogador_a)["final"] == 1

        assert consultar(jogador_b) == estado_b

        assert consultar(jogador_b)["final"] == 0

        print("Finais independentes: OK!")


        # ========================================
        # REINICIO INDEPENDENTE
        # ========================================

        resposta = jogador_a.post(
            "/nova-partida",
            follow_redirects=True
        )

        assert resposta.status_code == 200

        assert consultar(jogador_a) == inicial_a

        assert consultar(jogador_b) == estado_b

        print("Reinicio independente: OK!")


        # ========================================
        # PERSISTENCIA ENTRE PAGINAS
        # ========================================

        jogador_b.get("/")
        jogador_b.get("/jogar")

        assert consultar(jogador_b) == estado_b

        print("Persistencia entre requisicoes: OK!")


        # ========================================
        # EXPIRACAO DE PARTIDAS INATIVAS
        # ========================================

        with jogador_b.session_transaction() as sessao:

            id_b = sessao["partida_id"]

        # Simula seis horas de inatividade

        partidas[id_b]["ultimo_acesso"] -= (
            TEMPO_EXPIRACAO + 1
        )

        # Uma nova requisicao remove a partida expirada

        assert consultar(jogador_a) == inicial_a

        assert id_b not in partidas

        # O jogador B recebe uma nova partida

        assert consultar(jogador_b) == inicial_b

        print("Liberacao de partidas inativas: OK!")

    finally:

        testes.cliente = cliente_original


if __name__ == "__main__":

    testar_sessoes()

    print()
    print("TODOS OS TESTES DE SESSOES PASSARAM!")
