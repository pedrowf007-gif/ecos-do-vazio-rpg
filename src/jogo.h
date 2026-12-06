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


// Destinatarios das mensagens
#define PETER 1
#define DANIEL 2
#define SORAYA 3
#define NADIA 4
#define AKEMI 5
#define ADRIAN 6
#define EVELYN 7
#define TOTAL_DESTINATARIOS 7

// Tipos de mensagens
#define MSG_PENDENTE 0
#define MSG_VERDADE 1
#define MSG_SOBRIA 2
#define MSG_SILENCIO 3

// Destino dos registros cientificos
#define REG_PENDENTE 0
#define REG_TRANSMITIR 1
#define REG_APAGAR 2

// Confissao do protagonista
#define CONF_PENDENTE 0
#define CONF_ASSUMIR 1
#define CONF_ANONIMO 2


// Escolhas definitivas
#define REJEITAR_CORO 1
#define ACEITAR_CORO 2
#define ABANDONAR_ORPHEUS 3

// Finais possiveis
#define FINAL_NENHUM 0
#define FINAL_REDENCAO 1
#define FINAL_FUGA 2
#define FINAL_ASCENSAO 3
#define FINAL_ABANDONO 4


// Decisoes e Ecos
int destinatario_disponivel(Jogo *j, int id);
int configurar_mensagem(Jogo *j, int id, int opcao, int anexo);
int configurar_registros(Jogo *j, int opcao);
int configurar_confissao(Jogo *j, int opcao);
int mensagem_escolhida(Jogo *j, int id);
int anexo_soraya(Jogo *j);
int registros_escolhidos(Jogo *j);
int confissao_escolhida(Jogo *j);
int quantidade_ecos(Jogo *j);
int desfazer_eco(Jogo *j);


// Progressao do confronto
#define CONFRONTO_INATIVO 0
#define CONFRONTO_DECISAO 6

int etapa_confronto_atual(Jogo *j);
int iniciar_confronto(Jogo *j);
int avancar_confronto(Jogo *j, int etapa);


// Finais e transmissoes
int prever_final(Jogo *j, int escolha);
int confirmar_final(Jogo *j, int escolha);
int final_atual(Jogo *j);
int mensagem_enviada(Jogo *j, int id);
int registros_transmitidos(Jogo *j);
int confissao_transmitida(Jogo *j);

// Verifica se um objeto foi largado pelo jogador
int item_largado(Jogo *j, int id);

#endif
