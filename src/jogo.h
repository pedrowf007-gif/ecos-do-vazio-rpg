#ifndef JOGO_H
#define JOGO_H

// Identificadores das salas
#define CRIOGENIA 1
#define CORREDOR_CENTRAL 2
#define ALOJAMENTOS 3
#define ENGENHARIA 4
#define CORREDOR_INFERIOR 5
#define COMANDO 6
#define LABORATORIO 7
#define CAPSULA 8
#define CONTENCAO 9

// Identificadores dos itens
#define CHAVE 1
#define FUSIVEL 2
#define CREDENCIAL 3
#define LEITOR 4
#define UNIDADE_DADOS 5
#define BATERIA 6
#define MODULO 7
#define TOTAL_ITENS 7

// Estados dos itens
#define NO_INVENTARIO 0
#define INSTALADO -1
#define BLOQUEADO -2
#define LOCAL_INVALIDO -3

typedef struct jogo Jogo;

// Gerenciamento da partida
Jogo *criar_jogo(void);
void liberar_jogo(Jogo *j);

// Consultas
int sala_atual(Jogo *j);
int local_item(Jogo *j, int id);
int quantidade_itens(Jogo *j);
int item_do_inventario(Jogo *j, int posicao);

// Movimentacao
int pode_mover(Jogo *j, int destino);
int mover_jogador(Jogo *j, int destino);

// Interacao com itens
int coletar_item(Jogo *j, int id);
int largar_item(Jogo *j, int id);
int usar_item(Jogo *j, int id);

#endif
