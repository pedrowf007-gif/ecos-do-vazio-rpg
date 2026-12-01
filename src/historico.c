#include <stdlib.h>
#include "historico.h"

// Estrutura de cada no da pilha
struct no_historico {
    Decisao dado;
    struct no_historico *prox;
};

// Cria uma pilha vazia
Historico *criar_historico(void) {
    Historico *hist = malloc(sizeof(Historico));

    if (hist != NULL)
        *hist = NULL;

    return hist;
}

// Verifica se a pilha esta vazia
int historico_vazio(Historico *hist) {
    return hist == NULL || *hist == NULL;
}

// Conta a quantidade de decisoes
int tamanho_historico(Historico *hist) {
    if (hist == NULL)
        return 0;

    int qtd = 0;
    struct no_historico *atual = *hist;

    while (atual != NULL) {
        qtd++;
        atual = atual->prox;
    }

    return qtd;
}

// Insere uma decisao no topo (push)
int inserir_decisao(Historico *hist, Decisao decisao) {
    if (hist == NULL)
        return 0;

    struct no_historico *novo =
        malloc(sizeof(struct no_historico));

    if (novo == NULL)
        return 0;

    novo->dado = decisao;
    novo->prox = *hist;
    *hist = novo;

    return 1;
}

// Consulta a decisao do topo sem remover
int consultar_topo(Historico *hist, Decisao *decisao) {
    if (historico_vazio(hist) || decisao == NULL)
        return 0;

    *decisao = (*hist)->dado;

    return 1;
}

// Remove e recupera a decisao do topo (pop)
int remover_decisao(Historico *hist, Decisao *decisao) {
    if (historico_vazio(hist) || decisao == NULL)
        return 0;

    struct no_historico *aux = *hist;

    *decisao = aux->dado;
    *hist = aux->prox;

    free(aux);

    return 1;
}

// Remove todas as decisoes da pilha
void limpar_historico(Historico *hist) {
    if (hist == NULL)
        return;

    Decisao descartada;

    while (!historico_vazio(hist))
        remover_decisao(hist, &descartada);
}

// Libera a pilha e seus elementos
void liberar_historico(Historico *hist) {
    if (hist == NULL)
        return;

    limpar_historico(hist);
    free(hist);
}
