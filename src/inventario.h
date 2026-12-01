#ifndef INVENTARIO_H
#define INVENTARIO_H

#define LIMITE_INVENTARIO 4

typedef struct no *Inventario;

// Criacao e liberacao do inventario
Inventario *criar_inventario(void);
void liberar_inventario(Inventario *inv);

// Informacoes do inventario
int tamanho_inventario(Inventario *inv);
int inventario_vazio(Inventario *inv);
int inventario_cheio(Inventario *inv);

// Operacoes da lista encadeada
int consultar_item(Inventario *inv, int id);
int inserir_item(Inventario *inv, int id);
int remover_item(Inventario *inv, int id);
int item_na_posicao(Inventario *inv, int posicao);

#endif
