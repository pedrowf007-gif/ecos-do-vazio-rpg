#ifndef HISTORICO_H
#define HISTORICO_H

#define ECO_MENSAGEM 1
#define ECO_REGISTROS 2
#define ECO_CONFISSAO 3

// Informacoes sobre uma decisao anterior
typedef struct {
    int tipo;
    int destinatario;
    int valor_anterior;
    int anexo_anterior;
} Decisao;

typedef struct no_historico *Historico;

Historico *criar_historico(void);
void liberar_historico(Historico *hist);
void limpar_historico(Historico *hist);

int historico_vazio(Historico *hist);
int tamanho_historico(Historico *hist);

int inserir_decisao(Historico *hist, Decisao decisao);
int consultar_topo(Historico *hist, Decisao *decisao);
int remover_decisao(Historico *hist, Decisao *decisao);

#endif
