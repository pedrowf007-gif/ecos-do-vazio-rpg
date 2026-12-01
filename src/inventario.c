#include <stdlib.h>
#include "inventario.h"

// Estrutura de cada elemento da lista
struct no {
    int id;
    struct no *prox;
};

// Cria um inventario vazio
Inventario *criar_inventario(void) {
    Inventario *inv = malloc(sizeof(Inventario));

    if (inv != NULL)
        *inv = NULL;

    return inv;
}

// Conta a quantidade de itens
int tamanho_inventario(Inventario *inv) {
    if (inv == NULL)
        return 0;

    int qtd = 0;
    struct no *atual = *inv;

    while (atual != NULL) {
        qtd++;
        atual = atual->prox;
    }

    return qtd;
}

// Verifica se o inventario esta vazio
int inventario_vazio(Inventario *inv) {
    return tamanho_inventario(inv) == 0;
}

// Verifica se o limite foi atingido
int inventario_cheio(Inventario *inv) {
    return tamanho_inventario(inv) >= LIMITE_INVENTARIO;
}

// Procura um item pelo seu ID
int consultar_item(Inventario *inv, int id) {
    if (inv == NULL)
        return 0;

    struct no *atual = *inv;

    while (atual != NULL) {
        if (atual->id == id)
            return 1;

        atual = atual->prox;
    }

    return 0;
}

// Insere um novo item no final da lista
int inserir_item(Inventario *inv, int id) {
    if (inv == NULL || id <= 0 ||
        inventario_cheio(inv) ||
        consultar_item(inv, id))
        return 0;

    struct no *novo = malloc(sizeof(struct no));

    if (novo == NULL)
        return 0;

    novo->id = id;
    novo->prox = NULL;

    if (*inv == NULL) {
        *inv = novo;
    } else {
        struct no *atual = *inv;

        while (atual->prox != NULL)
            atual = atual->prox;

        atual->prox = novo;
    }

    return 1;
}

// Remove um item de qualquer posicao
int remover_item(Inventario *inv, int id) {
    if (inv == NULL)
        return 0;

    struct no *atual = *inv;
    struct no *anterior = NULL;

    while (atual != NULL && atual->id != id) {
        anterior = atual;
        atual = atual->prox;
    }

    if (atual == NULL)
        return 0;

    if (anterior == NULL)
        *inv = atual->prox;
    else
        anterior->prox = atual->prox;

    free(atual);

    return 1;
}

// Consulta o ID de um item pela posicao
// A primeira posicao corresponde a zero
int item_na_posicao(Inventario *inv, int posicao) {
    if (inv == NULL || posicao < 0)
        return 0;

    struct no *atual = *inv;

    while (atual != NULL && posicao > 0) {
        atual = atual->prox;
        posicao--;
    }

    if (atual == NULL)
        return 0;

    return atual->id;
}

// Libera todos os elementos e o inventario
void liberar_inventario(Inventario *inv) {
    if (inv == NULL)
        return;

    struct no *atual = *inv;

    while (atual != NULL) {
        struct no *prox = atual->prox;

        free(atual);

        atual = prox;
    }

    free(inv);
}
