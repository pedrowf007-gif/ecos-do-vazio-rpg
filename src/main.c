
#include <stdio.h>
#include <assert.h>
#include "inventario.h"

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

    return 0;
}
