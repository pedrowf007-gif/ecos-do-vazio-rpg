#include <stdlib.h>
#include "jogo.h"
#include "inventario.h"
#include "historico.h"

// Estado atual da partida
struct jogo {
    Inventario *inv;
    Historico *hist;

    int sala;
    int locais[TOTAL_ITENS + 1];

    int saida_aberta;
    int energia_restaurada;
    int laboratorio_aberto;
    int contencao_aberta;
};

// Inicializa uma nova partida
Jogo *criar_jogo(void) {
    Jogo *j = calloc(1, sizeof(Jogo));

    if (j == NULL)
        return NULL;

    j->inv = criar_inventario();
    j->hist = criar_historico();

    if (j->inv == NULL || j->hist == NULL) {
        liberar_jogo(j);
        return NULL;
    }

    // Local inicial do jogador
    j->sala = CRIOGENIA;

    // Localizacao inicial dos objetos
    j->locais[CHAVE] = CRIOGENIA;
    j->locais[FUSIVEL] = ALOJAMENTOS;
    j->locais[CREDENCIAL] = ALOJAMENTOS;
    j->locais[LEITOR] = ENGENHARIA;
    j->locais[UNIDADE_DADOS] = LABORATORIO;
    j->locais[BATERIA] = ENGENHARIA;
    j->locais[MODULO] = BLOQUEADO;

    return j;
}

// Libera toda a memoria da partida
void liberar_jogo(Jogo *j) {
    if (j == NULL)
        return;

    liberar_inventario(j->inv);
    liberar_historico(j->hist);

    free(j);
}

// Retorna a sala atual
int sala_atual(Jogo *j) {
    if (j == NULL)
        return LOCAL_INVALIDO;

    return j->sala;
}

// Retorna a localizacao de um item
int local_item(Jogo *j, int id) {
    if (j == NULL || id < 1 || id > TOTAL_ITENS)
        return LOCAL_INVALIDO;

    return j->locais[id];
}

// Retorna a quantidade de itens carregados
int quantidade_itens(Jogo *j) {
    if (j == NULL)
        return 0;

    return tamanho_inventario(j->inv);
}

// Consulta um item pela posicao no inventario
int item_do_inventario(Jogo *j, int posicao) {
    if (j == NULL)
        return 0;

    return item_na_posicao(j->inv, posicao);
}

// Verifica uma conexao nos dois sentidos
static int conecta(int origem, int destino, int a, int b) {
    return (origem == a && destino == b) ||
           (origem == b && destino == a);
}

// Verifica se o jogador pode acessar uma sala
int pode_mover(Jogo *j, int destino) {
    if (j == NULL)
        return 0;

    int origem = j->sala;

    // Saida da criogenia
    if (conecta(origem, destino,
                CRIOGENIA, CORREDOR_CENTRAL))
        return j->saida_aberta;

    // Primeiro setor da nave
    if (conecta(origem, destino,
                CORREDOR_CENTRAL, ALOJAMENTOS) ||
        conecta(origem, destino,
                CORREDOR_CENTRAL, ENGENHARIA))
        return 1;

    // Segundo setor depende da energia
    if (conecta(origem, destino,
                CORREDOR_CENTRAL, CORREDOR_INFERIOR) ||
        conecta(origem, destino,
                CORREDOR_INFERIOR, COMANDO) ||
        conecta(origem, destino,
                COMANDO, CAPSULA))
        return j->energia_restaurada;

    // Laboratorio
    if (conecta(origem, destino,
                COMANDO, LABORATORIO))
        return j->laboratorio_aberto;

    // Camara de contencao
    if (conecta(origem, destino,
                COMANDO, CONTENCAO))
        return j->contencao_aberta;

    return 0;
}

// Movimenta o jogador
int mover_jogador(Jogo *j, int destino) {
    if (!pode_mover(j, destino))
        return 0;

    j->sala = destino;

    return 1;
}

// Coleta um objeto da sala atual
int coletar_item(Jogo *j, int id) {
    if (j == NULL || local_item(j, id) != j->sala)
        return 0;

    if (!inserir_item(j->inv, id))
        return 0;

    j->locais[id] = NO_INVENTARIO;

    return 1;
}

// Retira um objeto do inventario
// e armazena na sala atual
int largar_item(Jogo *j, int id) {
    if (j == NULL || local_item(j, id) != NO_INVENTARIO)
        return 0;

    if (!remover_item(j->inv, id))
        return 0;

    j->locais[id] = j->sala;

    return 1;
}

// Utiliza um objeto do inventario
int usar_item(Jogo *j, int id) {
    if (j == NULL || local_item(j, id) != NO_INVENTARIO)
        return 0;

    // Puzzle 1: abertura da porta criogenica
    if (j->sala == CRIOGENIA &&
        id == CHAVE &&
        !j->saida_aberta) {

        j->saida_aberta = 1;

        return 1;
    }

    return 0;
}
