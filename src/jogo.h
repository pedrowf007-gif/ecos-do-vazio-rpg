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

// Identificadores dos puzzles
#define P_DESPERTAR 1
#define P_ENERGIA 2
#define P_QUARENTENA 3
#define P_CAIXA_PRETA 4
#define P_CAPSULA 5
#define P_IDENTIDADE 6

#define TOTAL_DOCUMENTOS 21
#define TOTAL_EVENTOS 6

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

// Puzzles
int puzzle_disponivel(Jogo *j, int puzzle);
int puzzle_concluido(Jogo *j, int puzzle);
int resolver_sequencia(Jogo *j, int puzzle,
                       int a, int b, int c);

int protocolo_concluido(Jogo *j);
int dados_carregados(Jogo *j);
int painel_capsula_aberto(Jogo *j);
int autorizar_contencao(Jogo *j);

// Identidade do protagonista
int examinar_plaqueta(Jogo *j);
int plaqueta_examinada(Jogo *j);
int identificar_jogador(Jogo *j, int camara, int cargo);
int ano_atual(Jogo *j);

// Documentos
int documento_disponivel(Jogo *j, int id);
int ler_documento(Jogo *j, int id);
int documento_lido(Jogo *j, int id);

// Eventos de terror
int evento_atual(Jogo *j);
int evento_visto(Jogo *j, int id);
int continuar_evento(Jogo *j);
int examinar_janela(Jogo *j);

#endif
