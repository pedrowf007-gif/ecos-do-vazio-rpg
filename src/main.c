#include <stdio.h>
#include <assert.h>
#include "inventario.h"
#include "historico.h"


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

    return 0;
}
