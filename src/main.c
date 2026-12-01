#include <stdio.h>
#include <assert.h>
#include "inventario.h"
#include "historico.h"
#include "jogo.h"

// Funcao implementada em testes_puzzles.c
void testar_puzzles(void);
void testar_finais(void);

void testar_jogo(void) {
    Jogo *j = criar_jogo();

    assert(j != NULL);

    // Verifica o estado inicial
    assert(sala_atual(j) == CRIOGENIA);
    assert(quantidade_itens(j) == 0);

    // Testa porta trancada e acoes invalidas
    assert(!mover_jogador(j, CORREDOR_CENTRAL));
    assert(!coletar_item(j, BATERIA));
    assert(!usar_item(j, CHAVE));
    assert(!coletar_item(j, -1));
    assert(!coletar_item(j, 8));
    assert(local_item(j, MODULO) == BLOQUEADO);

    // Resolve o primeiro puzzle
    assert(coletar_item(j, CHAVE));
    assert(!coletar_item(j, CHAVE));
    assert(usar_item(j, CHAVE));
    assert(local_item(j, CHAVE) == NO_INVENTARIO);

    // Testa movimentacao
    assert(mover_jogador(j, CORREDOR_CENTRAL));
    assert(!mover_jogador(j, CORREDOR_INFERIOR));
    assert(!mover_jogador(j, COMANDO));
    assert(mover_jogador(j, ALOJAMENTOS));

    // Coleta objetos dos alojamentos
    assert(coletar_item(j, FUSIVEL));
    assert(coletar_item(j, CREDENCIAL));

    // Vai ate a engenharia
    assert(mover_jogador(j, CORREDOR_CENTRAL));
    assert(mover_jogador(j, ENGENHARIA));
    assert(coletar_item(j, LEITOR));

    // Testa inventario cheio
    assert(quantidade_itens(j) == 4);
    assert(!coletar_item(j, BATERIA));
    assert(local_item(j, BATERIA) == ENGENHARIA);

    // Larga o fusivel na engenharia
    assert(largar_item(j, FUSIVEL));
    assert(local_item(j, FUSIVEL) == ENGENHARIA);
    assert(!largar_item(j, FUSIVEL));
    assert(quantidade_itens(j) == 3);
    assert(item_do_inventario(j, 1) == CREDENCIAL);

    // Coleta a bateria
    assert(coletar_item(j, BATERIA));

    // Sai da engenharia
    assert(mover_jogador(j, CORREDOR_CENTRAL));

    // Nao pode coletar o fusivel de outra sala
    assert(!coletar_item(j, FUSIVEL));

    // Larga a bateria nos alojamentos
    assert(mover_jogador(j, ALOJAMENTOS));
    assert(largar_item(j, BATERIA));
    assert(local_item(j, BATERIA) == ALOJAMENTOS);

    // Retorna para recuperar o fusivel
    assert(mover_jogador(j, CORREDOR_CENTRAL));
    assert(mover_jogador(j, ENGENHARIA));
    assert(coletar_item(j, FUSIVEL));

    assert(local_item(j, FUSIVEL) == NO_INVENTARIO);
    assert(quantidade_itens(j) == 4);

    // Encerra a partida
    liberar_jogo(j);

    // Testa uma nova partida
    j = criar_jogo();

    assert(j != NULL);
    assert(quantidade_itens(j) == 0);
    assert(local_item(j, FUSIVEL) == ALOJAMENTOS);
    assert(local_item(j, BATERIA) == ENGENHARIA);
    assert(!mover_jogador(j, CORREDOR_CENTRAL));

    liberar_jogo(j);

    printf("Todos os testes de salas e objetos passaram!\n");
}



void testar_historico(void) {
    Historico *hist = criar_historico();

    assert(hist != NULL);

    Decisao recuperada;

    // Testa a pilha vazia
    assert(historico_vazio(hist));
    assert(!consultar_topo(hist, &recuperada));
    assert(!remover_decisao(hist, &recuperada));

    // Cria tres decisoes para os testes
    Decisao mensagem = {ECO_MENSAGEM, 3, 0, 0};
    Decisao registros = {ECO_REGISTROS, 0, 1, 0};
    Decisao confissao = {ECO_CONFISSAO, 0, 0, 0};

    // Testa insercao
    assert(inserir_decisao(hist, mensagem));
    assert(inserir_decisao(hist, registros));
    assert(inserir_decisao(hist, confissao));

    assert(tamanho_historico(hist) == 3);

    // Consulta o topo sem remover
    assert(consultar_topo(hist, &recuperada));
    assert(recuperada.tipo == ECO_CONFISSAO);
    assert(tamanho_historico(hist) == 3);

    // Testa a ordem LIFO
    assert(remover_decisao(hist, &recuperada));
    assert(recuperada.tipo == ECO_CONFISSAO);

    assert(remover_decisao(hist, &recuperada));
    assert(recuperada.tipo == ECO_REGISTROS);
    assert(recuperada.valor_anterior == 1);

    assert(remover_decisao(hist, &recuperada));
    assert(recuperada.tipo == ECO_MENSAGEM);
    assert(recuperada.destinatario == 3);

    assert(historico_vazio(hist));

    // Testa a recuperacao de uma mensagem
    // que possuia um documento anexado
    Decisao revisao = {ECO_MENSAGEM, 3, 1, 1};

    assert(inserir_decisao(hist, revisao));
    assert(remover_decisao(hist, &recuperada));
    assert(recuperada.valor_anterior == 1);
    assert(recuperada.anexo_anterior == 1);

    // Testa a limpeza da pilha
    assert(inserir_decisao(hist, mensagem));
    assert(inserir_decisao(hist, registros));

    limpar_historico(hist);

    assert(historico_vazio(hist));

    // Testa a liberacao de uma pilha nao vazia
    assert(inserir_decisao(hist, confissao));

    liberar_historico(hist);

    printf("Todos os testes do historico passaram!\n");
}


int main(void) {
    Inventario *inv = criar_inventario();

    if (inv == NULL)
        return 1;

    // Testa inventario vazio
    assert(inventario_vazio(inv));

    // Testa insercao e duplicacao
    assert(inserir_item(inv, 1));
    assert(!inserir_item(inv, 1));
    assert(inserir_item(inv, 2));
    assert(inserir_item(inv, 3));
    assert(inserir_item(inv, 4));

    // Testa o limite de itens
    assert(inventario_cheio(inv));
    assert(!inserir_item(inv, 5));

    // Testa consultas
    assert(consultar_item(inv, 3));
    assert(item_na_posicao(inv, 0) == 1);

    // Testa remocao no meio
    assert(remover_item(inv, 2));
    assert(item_na_posicao(inv, 1) == 3);

    // Testa remocao no inicio e final
    assert(remover_item(inv, 1));
    assert(remover_item(inv, 4));

    // Testa remocao de item inexistente
    assert(!remover_item(inv, 9));

    // Testa nova insercao
    assert(inserir_item(inv, 5));
    assert(tamanho_inventario(inv) == 2);

    // Esvazia o inventario
    assert(remover_item(inv, 3));
    assert(remover_item(inv, 5));
    assert(inventario_vazio(inv));
    assert(item_na_posicao(inv, 0) == 0);

    // Libera a memoria
    liberar_inventario(inv);

    printf("Todos os testes do inventario passaram!\n");

    testar_historico();
    testar_jogo();
    testar_puzzles();
    testar_finais();

    return 0;
}