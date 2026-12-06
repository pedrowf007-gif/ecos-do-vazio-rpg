
#include <assert.h>
#include <stdio.h>
#include "jogo.h"

// Movimentacao auxiliar para os testes
static void mover_teste(Jogo *j, int sala, int evento) {
    assert(mover_jogador(j, sala));
    assert(sala_atual(j) == sala);
    assert(evento_atual(j) == evento);

    if (evento != 0) {
        assert(evento_visto(j, evento));
        assert(!mover_jogador(j, CORREDOR_CENTRAL));
        assert(continuar_evento(j));
        assert(evento_atual(j) == 0);
        assert(!continuar_evento(j));
    }
}

// Testa todos os puzzles obrigatorios
static Jogo *testar_rota_principal(int visitar_contencao) {
    Jogo *j = criar_jogo();

    assert(j != NULL);
    assert(ano_atual(j) == 0);
    assert(!documento_disponivel(j, 16));
    assert(!ler_documento(j, 17));

    assert(!resolver_sequencia(j, P_ENERGIA, 1, 2, 3));
    assert(!resolver_sequencia(j, P_CAPSULA, 1, 2, 3));
    assert(!examinar_janela(j));
    assert(!identificar_jogador(j, 1, 1));
    assert(!ler_documento(j, -1));
    assert(!ler_documento(j, 22));

    // P1: despertar
    assert(ler_documento(j, 1));
    assert(examinar_plaqueta(j));
    assert(coletar_item(j, CHAVE));
    assert(usar_item(j, CHAVE));
    assert(puzzle_concluido(j, P_DESPERTAR));

    mover_teste(j, CORREDOR_CENTRAL, 0);
    mover_teste(j, ALOJAMENTOS, 0);

    // Documentos pessoais
    for (int id = 2; id <= 8; id++)
        assert(ler_documento(j, id));

    assert(coletar_item(j, FUSIVEL));
    assert(coletar_item(j, CREDENCIAL));
    assert(!usar_item(j, FUSIVEL));

    mover_teste(j, CORREDOR_CENTRAL, 0);
    mover_teste(j, ENGENHARIA, 0);

    // P2: restauracao da energia
    assert(ler_documento(j, 9));
    assert(!resolver_sequencia(j, P_ENERGIA, 1, 2, 3));
    assert(usar_item(j, FUSIVEL));
    assert(local_item(j, FUSIVEL) == INSTALADO);

    // Testa uma sequencia incorreta
    assert(!resolver_sequencia(j, P_ENERGIA, 2, 1, 3));
    assert(!puzzle_concluido(j, P_ENERGIA));
    assert(local_item(j, FUSIVEL) == INSTALADO);

    assert(resolver_sequencia(j, P_ENERGIA, 1, 2, 3));
    assert(!resolver_sequencia(j, P_ENERGIA, 1, 2, 3));

    assert(coletar_item(j, LEITOR));
    assert(coletar_item(j, BATERIA));
    assert(quantidade_itens(j) == 4);

    // Testa os primeiros eventos de terror
    mover_teste(j, CORREDOR_CENTRAL, 1);
    mover_teste(j, ENGENHARIA, 2);

    // Eventos nao devem se repetir
    mover_teste(j, CORREDOR_CENTRAL, 0);
    mover_teste(j, ENGENHARIA, 0);
    mover_teste(j, CORREDOR_CENTRAL, 0);

    mover_teste(j, CORREDOR_INFERIOR, 0);
    mover_teste(j, COMANDO, 0);

    assert(ler_documento(j, 18));

    assert(!mover_jogador(j, LABORATORIO));
    assert(!mover_jogador(j, CONTENCAO));
    assert(!autorizar_contencao(j));

    // P3: laboratorio e quarentena
    assert(usar_item(j, CREDENCIAL));
    mover_teste(j, LABORATORIO, 0);

    for (int id = 10; id <= 12; id++)
        assert(ler_documento(j, id));

    assert(!ler_documento(j, 13));

    // Testa inventario cheio
    assert(!coletar_item(j, UNIDADE_DADOS));
    assert(local_item(j, UNIDADE_DADOS) == LABORATORIO);

    assert(largar_item(j, CREDENCIAL));
    assert(coletar_item(j, UNIDADE_DADOS));

    assert(!usar_item(j, LEITOR));
    assert(!resolver_sequencia(j, P_QUARENTENA, 3, 2, 1));
    assert(resolver_sequencia(j, P_QUARENTENA, 1, 2, 3));

    assert(protocolo_concluido(j));
    assert(!puzzle_concluido(j, P_QUARENTENA));

    assert(usar_item(j, LEITOR));
    assert(dados_carregados(j));
    assert(puzzle_concluido(j, P_QUARENTENA));

    // Os dados permanecem mesmo ao largar o item
    assert(largar_item(j, UNIDADE_DADOS));
    assert(dados_carregados(j));
    assert(coletar_item(j, UNIDADE_DADOS));

    assert(largar_item(j, LEITOR));

    mover_teste(j, COMANDO, 0);

    // Nem a sequencia correta pode ser utilizada
    // antes da instalacao da unidade de dados
    assert(!resolver_sequencia(j, P_CAIXA_PRETA, 3, 1, 2));

    // Testa evento no laboratorio
    mover_teste(j, LABORATORIO, 4);
    mover_teste(j, COMANDO, 0);
    mover_teste(j, LABORATORIO, 0);
    mover_teste(j, COMANDO, 0);

    // P4: caixa-preta
    assert(usar_item(j, UNIDADE_DADOS));
    assert(local_item(j, UNIDADE_DADOS) == INSTALADO);
    assert(ler_documento(j, 14));
    assert(!ler_documento(j, 15));

    // A ordem alfabetica A, B, C deve ser rejeitada
    assert(!resolver_sequencia(j, P_CAIXA_PRETA, 1, 2, 3));

    assert(!puzzle_concluido(j, P_CAIXA_PRETA));
    assert(local_item(j, MODULO) == BLOQUEADO);
    assert(local_item(j, UNIDADE_DADOS) == INSTALADO);
    assert(ano_atual(j) == 0);
    assert(!documento_disponivel(j, 15));

    // Nova sequencia correta: C, A, B
    assert(resolver_sequencia(j, P_CAIXA_PRETA, 3, 1, 2));

    assert(puzzle_concluido(j, P_CAIXA_PRETA));
    assert(ano_atual(j) == 2150);
    assert(local_item(j, MODULO) == COMANDO);
    assert(ler_documento(j, 15));

    // Nao permite resolver novamente
    assert(!resolver_sequencia(j, P_CAIXA_PRETA, 3, 1, 2));

    // Permite testar o abandono sem visitar a contencao
    if (!visitar_contencao)
        return j;

    // Contencao exige o registro de Samir
    assert(!autorizar_contencao(j));

    mover_teste(j, LABORATORIO, 0);
    assert(ler_documento(j, 13));
    mover_teste(j, COMANDO, 0);

    assert(autorizar_contencao(j));

    // Identidade e capsula nao sao obrigatorias
    assert(!puzzle_concluido(j, P_IDENTIDADE));
    assert(!puzzle_concluido(j, P_CAPSULA));

    assert(!ler_documento(j, 16));
    assert(!ler_documento(j, 17));

    mover_teste(j, CONTENCAO, 0);

    // Explora a contencao sem iniciar o confronto
    assert(etapa_confronto_atual(j) == CONFRONTO_INATIVO);

    assert(!ler_documento(j, 20));
    assert(!ler_documento(j, 21));

    assert(!prever_final(j, REJEITAR_CORO));
    assert(!prever_final(j, ACEITAR_CORO));

    // Ainda pode retornar ao comando
    mover_teste(j, COMANDO, 0);

    // O confronto nao pode comecar fora da contencao
    assert(!iniciar_confronto(j));

    return j;
}


// ==================================================
// TESTE DA PROGRESSAO SEQUENCIAL DO CONFRONTO
// ==================================================

static void testar_confronto(Jogo *j) {
    assert(sala_atual(j) == CONTENCAO);
    assert(etapa_confronto_atual(j) == CONFRONTO_INATIVO);

    // Impede acoes antes do inicio
    assert(!avancar_confronto(j, 1));
    assert(!ler_documento(j, 20));
    assert(!ler_documento(j, 21));

    assert(!confirmar_final(j, ACEITAR_CORO));
    assert(!confirmar_final(j, REJEITAR_CORO));

    // Inicia o confronto
    assert(iniciar_confronto(j));
    assert(etapa_confronto_atual(j) == 1);

    // Impede iniciar novamente
    assert(!iniciar_confronto(j));

    // Impede pular etapas
    assert(!avancar_confronto(j, 5));
    assert(!avancar_confronto(j, 0));
    assert(!avancar_confronto(j, -1));
    assert(!avancar_confronto(j, 7));

    assert(etapa_confronto_atual(j) == 1);

    // Bloqueia a exploracao
    assert(!pode_mover(j, COMANDO));
    assert(!mover_jogador(j, COMANDO));

    // Bloqueia as interacoes com o inventario
    int quantidade = quantidade_itens(j);

    assert(quantidade > 0);

    int item = item_do_inventario(j, 0);

    assert(!largar_item(j, item));
    assert(!usar_item(j, item));

    assert(quantidade_itens(j) == quantidade);

    // Bloqueia os Ecos e as comunicacoes
    int ecos_anteriores = quantidade_ecos(j);
    int registros_anteriores = registros_escolhidos(j);

    int novos_registros = registros_anteriores == REG_TRANSMITIR
                        ? REG_APAGAR
                        : REG_TRANSMITIR;

    assert(!desfazer_eco(j));
    assert(!configurar_registros(j, novos_registros));

    assert(quantidade_ecos(j) == ecos_anteriores);
    assert(registros_escolhidos(j) == registros_anteriores);

    // Bloqueia a leitura de documentos
    assert(!ler_documento(j, 1));
    assert(!ler_documento(j, 20));
    assert(!ler_documento(j, 21));

    // Avanca todas as etapas corretamente
    for (int etapa = 1; etapa < CONFRONTO_DECISAO; etapa++) {

        assert(etapa_confronto_atual(j) == etapa);

        // Os finais continuam bloqueados
        assert(!prever_final(j, REJEITAR_CORO));
        assert(!prever_final(j, ACEITAR_CORO));

        assert(!confirmar_final(j, REJEITAR_CORO));
        assert(!confirmar_final(j, ACEITAR_CORO));

        assert(final_atual(j) == FINAL_NENHUM);

        // Impede a movimentacao durante toda a conversa
        assert(!mover_jogador(j, COMANDO));

        // Avanca para a proxima etapa
        assert(avancar_confronto(j, etapa));

        assert(etapa_confronto_atual(j) == etapa + 1);

        // Impede repetir a etapa anterior
        assert(!avancar_confronto(j, etapa));

        // Verifica quando os dialogos sao registrados
        assert(documento_lido(j, 20) == (etapa >= 4));
        assert(documento_lido(j, 21) == (etapa >= 5));
    }

    // Chegou a ultima decisao
    assert(etapa_confronto_atual(j) == CONFRONTO_DECISAO);

    assert(documento_lido(j, 20));
    assert(documento_lido(j, 21));

    // Nao permite avancar alem da ultima etapa
    assert(!avancar_confronto(j, CONFRONTO_DECISAO));
    assert(!iniciar_confronto(j));

    // A exploracao continua bloqueada
    assert(!mover_jogador(j, COMANDO));
    assert(!largar_item(j, item));

    // As comunicacoes voltam a funcionar
    assert(configurar_registros(j, novos_registros));

    assert(registros_escolhidos(j) == novos_registros);
    assert(quantidade_ecos(j) == ecos_anteriores + 1);

    // Os Ecos tambem voltam a funcionar
    assert(desfazer_eco(j));

    assert(registros_escolhidos(j) == registros_anteriores);
    assert(quantidade_ecos(j) == ecos_anteriores);

    // Os finais agora estao disponiveis
    assert(prever_final(j, REJEITAR_CORO));
    assert(prever_final(j, ACEITAR_CORO));

    // Consultar um final nao encerra a partida
    assert(final_atual(j) == FINAL_NENHUM);

    printf("Progressao sequencial do confronto: OK!\n");
}


// ==================================================
// PUZZLES OPCIONAIS E EVENTOS DE TERROR
// ==================================================

void testar_puzzles(void) {
    Jogo *j = testar_rota_principal(1);

    printf("Rota obrigatoria sem identidade e capsula: OK!\n");
    printf("Nova sequencia da caixa-preta: OK!\n");

    // Descoberta da identidade
    assert(puzzle_disponivel(j, P_IDENTIDADE));
    assert(!identificar_jogador(j, 2, 1));
    assert(!identificar_jogador(j, 1, 2));

    assert(identificar_jogador(j, 1, 1));
    assert(documento_lido(j, 16));
    assert(ler_documento(j, 17));
    assert(puzzle_concluido(j, P_IDENTIDADE));

    // Evento de terror na janela do comando
    assert(examinar_janela(j));
    assert(evento_atual(j) == 6);
    assert(continuar_evento(j));

    assert(examinar_janela(j));
    assert(evento_atual(j) == 0);

    // P5: preparacao da capsula
    assert(coletar_item(j, MODULO));

    mover_teste(j, CAPSULA, 0);

    assert(ler_documento(j, 19));
    assert(!usar_item(j, BATERIA));
    assert(usar_item(j, CHAVE));
    assert(painel_capsula_aberto(j));

    assert(usar_item(j, MODULO));
    assert(!resolver_sequencia(j, P_CAPSULA, 1, 2, 3));

    assert(usar_item(j, BATERIA));
    assert(!resolver_sequencia(j, P_CAPSULA, 1, 3, 2));

    assert(local_item(j, MODULO) == INSTALADO);
    assert(local_item(j, BATERIA) == INSTALADO);

    assert(resolver_sequencia(j, P_CAPSULA, 1, 2, 3));
    assert(puzzle_concluido(j, P_CAPSULA));
    assert(!coletar_item(j, BATERIA));

    printf("Identidade e preparacao da capsula: OK!\n");

    // Testa eventos restantes
    mover_teste(j, COMANDO, 0);
    mover_teste(j, CORREDOR_INFERIOR, 0);
    mover_teste(j, CORREDOR_CENTRAL, 0);

    mover_teste(j, ALOJAMENTOS, 3);
    mover_teste(j, CORREDOR_CENTRAL, 0);
    mover_teste(j, ALOJAMENTOS, 0);
    mover_teste(j, CORREDOR_CENTRAL, 0);

    mover_teste(j, CRIOGENIA, 5);
    mover_teste(j, CORREDOR_CENTRAL, 0);
    mover_teste(j, CRIOGENIA, 0);

    for (int id = 1; id <= TOTAL_EVENTOS; id++)
        assert(evento_visto(j, id));

    assert(!evento_visto(j, 0));
    assert(!evento_visto(j, 7));

    // Releitura de documento longe do comando
    assert(ler_documento(j, 17));

    liberar_jogo(j);

    // Testa reinicio completo da partida
    j = criar_jogo();

    assert(j != NULL);

    assert(etapa_confronto_atual(j) == CONFRONTO_INATIVO);

    assert(!puzzle_concluido(j, P_IDENTIDADE));
    assert(!puzzle_concluido(j, P_CAPSULA));

    assert(!documento_lido(j, 16));
    assert(!documento_disponivel(j, 17));

    assert(!documento_lido(j, 20));
    assert(!documento_lido(j, 21));

    assert(ano_atual(j) == 0);
    assert(local_item(j, MODULO) == BLOQUEADO);

    for (int id = 1; id <= TOTAL_EVENTOS; id++)
        assert(!evento_visto(j, id));

    liberar_jogo(j);

    printf("Documentos, seis eventos unicos e reinicio: OK!\n");
    printf("Todos os testes de puzzles passaram!\n");
}


// ==================================================
// ESCOLHAS, ECOS E FINAIS
// ==================================================

void testar_finais(void) {
    Jogo *j = criar_jogo();

    assert(j != NULL);

    assert(etapa_confronto_atual(j) == CONFRONTO_INATIVO);

    assert(!iniciar_confronto(j));
    assert(!avancar_confronto(j, 1));

    assert(!destinatario_disponivel(j, PETER));
    assert(!configurar_mensagem(j, PETER, MSG_VERDADE, 0));
    assert(!desfazer_eco(j));
    assert(!confirmar_final(j, ACEITAR_CORO));

    liberar_jogo(j);


    // ========================================
    // FINAL I - REDENCAO
    // ========================================

    // Sem identidade nem capsula
    j = testar_rota_principal(1);

    assert(destinatario_disponivel(j, SORAYA));
    assert(!destinatario_disponivel(j, EVELYN));
    assert(!configurar_confissao(j, CONF_ASSUMIR));

    // Testa mensagens e anexos invalidos
    assert(!configurar_mensagem(j, PETER, MSG_VERDADE, 1));
    assert(!configurar_mensagem(j, SORAYA, MSG_SILENCIO, 1));

    // Cria decisoes pendentes
    assert(configurar_mensagem(j, SORAYA, MSG_VERDADE, 1));
    assert(!configurar_mensagem(j, SORAYA, MSG_VERDADE, 1));
    assert(configurar_mensagem(j, SORAYA, MSG_SOBRIA, 0));
    assert(configurar_registros(j, REG_TRANSMITIR));

    assert(quantidade_ecos(j) == 3);

    // Nenhuma transmissao aconteceu ainda
    assert(!mensagem_enviada(j, SORAYA));
    assert(!registros_transmitidos(j));

    // Desfaz na ordem inversa, inclusive o anexo
    assert(desfazer_eco(j));
    assert(registros_escolhidos(j) == REG_PENDENTE);

    assert(desfazer_eco(j));
    assert(mensagem_escolhida(j, SORAYA) == MSG_VERDADE);
    assert(anexo_soraya(j));

    assert(desfazer_eco(j));
    assert(mensagem_escolhida(j, SORAYA) == MSG_PENDENTE);
    assert(!anexo_soraya(j));

    assert(!desfazer_eco(j));

    // Ecos nao desfazem puzzles nem objetos
    assert(configurar_mensagem(j, SORAYA, MSG_VERDADE, 1));
    assert(configurar_registros(j, REG_APAGAR));

    assert(largar_item(j, CHAVE));
    assert(desfazer_eco(j));

    assert(local_item(j, CHAVE) == COMANDO);
    assert(puzzle_concluido(j, P_CAIXA_PRETA));

    assert(configurar_registros(j, REG_TRANSMITIR));

    // Nao permite concluir o jogo fora da contencao
    assert(!confirmar_final(j, REJEITAR_CORO));

    mover_teste(j, CONTENCAO, 0);

    // Testa o novo confronto sequencial
    testar_confronto(j);

    // Previsao nao encerra a partida
    assert(prever_final(j, REJEITAR_CORO) == FINAL_REDENCAO);
    assert(final_atual(j) == FINAL_NENHUM);

    // Confirma o final Redencao
    assert(confirmar_final(j, REJEITAR_CORO) == FINAL_REDENCAO);

    assert(mensagem_enviada(j, SORAYA));
    assert(anexo_soraya(j));
    assert(registros_transmitidos(j));
    assert(!confissao_transmitida(j));

    // A pilha foi esvaziada
    assert(quantidade_ecos(j) == 0);

    // Nenhuma nova acao apos o final
    assert(!desfazer_eco(j));
    assert(!mover_jogador(j, COMANDO));
    assert(!largar_item(j, BATERIA));
    assert(!ler_documento(j, 20));
    assert(!configurar_registros(j, REG_APAGAR));
    assert(!confirmar_final(j, ACEITAR_CORO));

    assert(!iniciar_confronto(j));
    assert(!avancar_confronto(j, 1));

    liberar_jogo(j);

    printf("Redencao, Ecos e transmissoes: OK!\n");


    // ========================================
    // FINAIS II E III - FUGA E ASCENSAO
    // ========================================

    // Ambas as rotas com capsula preparada
    for (int escolha = REJEITAR_CORO;
         escolha <= ACEITAR_CORO;
         escolha++) {

        j = testar_rota_principal(1);

        assert(!destinatario_disponivel(j, ADRIAN));

        // Descobre a identidade
        assert(identificar_jogador(j, 1, 1));
        assert(!destinatario_disponivel(j, ADRIAN));

        assert(ler_documento(j, 17));
        assert(destinatario_disponivel(j, EVELYN));

        // Prepara transmissoes
        assert(configurar_mensagem(j, EVELYN, MSG_SOBRIA, 0));
        assert(configurar_mensagem(j, PETER, MSG_SILENCIO, 0));

        assert(configurar_confissao(j, CONF_ASSUMIR));
        assert(configurar_confissao(j, CONF_ANONIMO));

        // Desfaz a escolha de permanecer anonimo
        assert(desfazer_eco(j));
        assert(confissao_escolhida(j) == CONF_ASSUMIR);

        assert(configurar_registros(j, REG_APAGAR));

        // Prepara a capsula
        assert(coletar_item(j, MODULO));

        mover_teste(j, CAPSULA, 0);

        assert(usar_item(j, CHAVE));
        assert(usar_item(j, MODULO));
        assert(usar_item(j, BATERIA));

        assert(resolver_sequencia(j, P_CAPSULA, 1, 2, 3));

        mover_teste(j, COMANDO, 0);
        mover_teste(j, CONTENCAO, 0);

        // Testa o novo confronto sequencial
        testar_confronto(j);

        // Resultado esperado para cada escolha
        int esperado = escolha == REJEITAR_CORO
                     ? FINAL_FUGA
                     : FINAL_ASCENSAO;

        assert(prever_final(j, escolha) == esperado);
        assert(final_atual(j) == FINAL_NENHUM);

        assert(confirmar_final(j, escolha) == esperado);

        assert(mensagem_enviada(j, EVELYN));
        assert(!mensagem_enviada(j, PETER));
        assert(confissao_transmitida(j));
        assert(!registros_transmitidos(j));
        assert(!desfazer_eco(j));

        assert(!iniciar_confronto(j));
        assert(!avancar_confronto(j, 1));

        liberar_jogo(j);
    }

    printf("Fuga e Ascensao: OK!\n");


    // ========================================
    // REINICIO DAS DECISOES E DO CONFRONTO
    // ========================================

    j = criar_jogo();

    assert(j != NULL);

    assert(etapa_confronto_atual(j) == CONFRONTO_INATIVO);
    assert(final_atual(j) == FINAL_NENHUM);
    assert(quantidade_ecos(j) == 0);

    assert(mensagem_escolhida(j, SORAYA) == MSG_PENDENTE);
    assert(!anexo_soraya(j));
    assert(!registros_transmitidos(j));

    assert(!documento_lido(j, 20));
    assert(!documento_lido(j, 21));

    assert(!iniciar_confronto(j));
    assert(!avancar_confronto(j, 1));

    liberar_jogo(j);

    printf("Reinicio das decisoes e do confronto: OK!\n");


    // ========================================
    // FINAL IV - ABANDONO
    // ========================================

    j = testar_rota_principal(0);

    assert(j != NULL);

    assert(etapa_confronto_atual(j) == CONFRONTO_INATIVO);

    // Nao permite abandonar pelo centro de comando
    assert(!prever_final(j, ABANDONAR_ORPHEUS));

    // Identidade e contencao ainda desconhecidas
    assert(!puzzle_concluido(j, P_IDENTIDADE));
    assert(!documento_lido(j, 20));
    assert(!documento_lido(j, 21));

    // Prepara decisoes antes de partir
    assert(configurar_mensagem(j, SORAYA, MSG_VERDADE, 1));
    assert(configurar_registros(j, REG_TRANSMITIR));

    assert(quantidade_ecos(j) == 2);

    assert(coletar_item(j, MODULO));

    mover_teste(j, CAPSULA, 0);

    // Nao permite partir com a capsula despreparada
    assert(!confirmar_final(j, ABANDONAR_ORPHEUS));
    assert(final_atual(j) == FINAL_NENHUM);

    // Instala os componentes
    assert(usar_item(j, CHAVE));
    assert(usar_item(j, BATERIA));
    assert(usar_item(j, MODULO));

    assert(resolver_sequencia(j, P_CAPSULA, 1, 2, 3));

    // A previsao nao encerra a partida
    assert(prever_final(j, ABANDONAR_ORPHEUS)
           == FINAL_ABANDONO);

    assert(final_atual(j) == FINAL_NENHUM);

    // Confirma a partida
    assert(confirmar_final(j, ABANDONAR_ORPHEUS)
           == FINAL_ABANDONO);

    assert(final_atual(j) == FINAL_ABANDONO);

    // Nenhuma visita a contencao foi necessaria
    assert(!documento_lido(j, 20));
    assert(!documento_lido(j, 21));

    assert(etapa_confronto_atual(j) == CONFRONTO_INATIVO);

    // As decisoes preparadas foram transmitidas
    assert(mensagem_enviada(j, SORAYA));
    assert(anexo_soraya(j));
    assert(registros_transmitidos(j));

    // A pilha foi esvaziada
    assert(quantidade_ecos(j) == 0);

    // Impede novas acoes
    assert(!mover_jogador(j, COMANDO));
    assert(!desfazer_eco(j));
    assert(!confirmar_final(j, REJEITAR_CORO));

    assert(!iniciar_confronto(j));
    assert(!avancar_confronto(j, 1));

    liberar_jogo(j);

    printf("Abandono sem identidade e contencao: OK!\n");

    printf("Todos os testes de decisoes e finais passaram!\n");
}
