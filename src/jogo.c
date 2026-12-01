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

    // Portas e sistemas
    int saida_aberta;
    int energia_restaurada;
    int laboratorio_aberto;
    int contencao_aberta;

    // Progresso dos puzzles
    int protocolo;
    int dados;
    int caixa_preta;
    int painel_capsula;
    int capsula_pronta;
    int identidade;
    int plaqueta;

    // Documentos e eventos
    int documentos[TOTAL_DOCUMENTOS + 1];
    int eventos[TOTAL_EVENTOS + 1];
    int evento_pendente;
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

    j->sala = CRIOGENIA;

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

int sala_atual(Jogo *j) {
    if (j == NULL)
        return LOCAL_INVALIDO;

    return j->sala;
}

int local_item(Jogo *j, int id) {
    if (j == NULL || id < 1 || id > TOTAL_ITENS)
        return LOCAL_INVALIDO;

    return j->locais[id];
}

int quantidade_itens(Jogo *j) {
    if (j == NULL)
        return 0;

    return tamanho_inventario(j->inv);
}

int item_do_inventario(Jogo *j, int posicao) {
    if (j == NULL)
        return 0;

    return item_na_posicao(j->inv, posicao);
}

// Verifica uma conexao nos dois sentidos
static int conecta(int origem, int destino,
                   int a, int b) {

    return (origem == a && destino == b) ||
           (origem == b && destino == a);
}

// Verifica se a movimentacao e permitida
int pode_mover(Jogo *j, int destino) {
    if (j == NULL || j->evento_pendente != 0)
        return 0;

    int origem = j->sala;

    if (conecta(origem, destino,
                CRIOGENIA, CORREDOR_CENTRAL))
        return j->saida_aberta;

    if (conecta(origem, destino,
                CORREDOR_CENTRAL, ALOJAMENTOS) ||
        conecta(origem, destino,
                CORREDOR_CENTRAL, ENGENHARIA))
        return 1;

    if (conecta(origem, destino,
                CORREDOR_CENTRAL, CORREDOR_INFERIOR) ||
        conecta(origem, destino,
                CORREDOR_INFERIOR, COMANDO) ||
        conecta(origem, destino,
                COMANDO, CAPSULA))
        return j->energia_restaurada;

    if (conecta(origem, destino,
                COMANDO, LABORATORIO))
        return j->laboratorio_aberto;

    if (conecta(origem, destino,
                COMANDO, CONTENCAO))
        return j->contencao_aberta;

    return 0;
}

// Dispara um evento apenas uma vez
static void disparar_evento(Jogo *j, int id) {
    if (!j->eventos[id] && j->evento_pendente == 0) {
        j->eventos[id] = 1;
        j->evento_pendente = id;
    }
}

// Verifica eventos ao entrar em uma sala
static void verificar_evento_entrada(Jogo *j) {
    if (j->sala == CORREDOR_CENTRAL &&
        j->energia_restaurada)
        disparar_evento(j, 1);

    else if (j->sala == ENGENHARIA &&
             j->energia_restaurada)
        disparar_evento(j, 2);

    else if (j->sala == ALOJAMENTOS && j->dados)
        disparar_evento(j, 3);

    else if (j->sala == LABORATORIO && j->dados)
        disparar_evento(j, 4);

    else if (j->sala == CRIOGENIA && j->caixa_preta)
        disparar_evento(j, 5);
}

// Movimenta o jogador
int mover_jogador(Jogo *j, int destino) {
    if (!pode_mover(j, destino))
        return 0;

    j->sala = destino;

    verificar_evento_entrada(j);

    return 1;
}

// Coleta um objeto da sala atual
int coletar_item(Jogo *j, int id) {
    if (j == NULL || j->evento_pendente ||
        local_item(j, id) != j->sala)
        return 0;

    if (!inserir_item(j->inv, id))
        return 0;

    j->locais[id] = NO_INVENTARIO;

    return 1;
}

// Larga um objeto na sala atual
int largar_item(Jogo *j, int id) {
    if (j == NULL || j->evento_pendente ||
        local_item(j, id) != NO_INVENTARIO)
        return 0;

    if (!remover_item(j->inv, id))
        return 0;

    j->locais[id] = j->sala;

    return 1;
}

// Instala um componente em um equipamento
static int instalar_item(Jogo *j, int id) {
    if (!remover_item(j->inv, id))
        return 0;

    j->locais[id] = INSTALADO;

    return 1;
}

// Utiliza um objeto em um puzzle
int usar_item(Jogo *j, int id) {
    if (j == NULL || j->evento_pendente ||
        local_item(j, id) != NO_INVENTARIO)
        return 0;

    // P1: abre a porta criogenica
    if (j->sala == CRIOGENIA &&
        id == CHAVE && !j->saida_aberta) {

        j->saida_aberta = 1;

        return 1;
    }

    // P2: instala o fusivel
    if (j->sala == ENGENHARIA && id == FUSIVEL)
        return instalar_item(j, id);

    // P3: abre o laboratorio
    if (j->sala == COMANDO &&
        id == CREDENCIAL &&
        !j->laboratorio_aberto) {

        j->laboratorio_aberto = 1;

        return 1;
    }

    // P3: recupera os dados do laboratorio
    if (j->sala == LABORATORIO &&
        id == LEITOR &&
        j->protocolo &&
        !j->dados &&
        local_item(j, UNIDADE_DADOS) == NO_INVENTARIO) {

        j->dados = 1;

        return 1;
    }

    // P4: instala a unidade de dados
    if (j->sala == COMANDO &&
        id == UNIDADE_DADOS && j->dados)
        return instalar_item(j, id);

    // P5: abre o painel da capsula
    if (j->sala == CAPSULA &&
        id == CHAVE && !j->painel_capsula) {

        j->painel_capsula = 1;

        return 1;
    }

    // P5: instala os componentes da capsula
    if (j->sala == CAPSULA &&
        j->painel_capsula &&
        (id == BATERIA || id == MODULO))
        return instalar_item(j, id);

    return 0;
}

// Consulta o resultado de cada puzzle
int puzzle_concluido(Jogo *j, int puzzle) {
    if (j == NULL)
        return 0;

    switch (puzzle) {
        case P_DESPERTAR:
            return j->saida_aberta;

        case P_ENERGIA:
            return j->energia_restaurada;

        case P_QUARENTENA:
            return j->dados;

        case P_CAIXA_PRETA:
            return j->caixa_preta;

        case P_CAPSULA:
            return j->capsula_pronta;

        case P_IDENTIDADE:
            return j->identidade;

        default:
            return 0;
    }
}

int protocolo_concluido(Jogo *j) {
    return j != NULL && j->protocolo;
}

int dados_carregados(Jogo *j) {
    return j != NULL && j->dados;
}

int painel_capsula_aberto(Jogo *j) {
    return j != NULL && j->painel_capsula;
}

// Verifica os requisitos de cada puzzle
int puzzle_disponivel(Jogo *j, int puzzle) {
    if (j == NULL || j->evento_pendente ||
        puzzle_concluido(j, puzzle))
        return 0;

    switch (puzzle) {
        case P_DESPERTAR:
            return j->sala == CRIOGENIA &&
                   local_item(j, CHAVE) == NO_INVENTARIO;

        case P_ENERGIA:
            return j->sala == ENGENHARIA &&
                   local_item(j, FUSIVEL) == INSTALADO;

        case P_QUARENTENA:
            return j->sala == LABORATORIO &&
                   !j->protocolo;

        case P_CAIXA_PRETA:
            return j->sala == COMANDO &&
                   local_item(j, UNIDADE_DADOS) == INSTALADO;

        case P_CAPSULA:
            return j->sala == CAPSULA &&
                   j->painel_capsula &&
                   local_item(j, BATERIA) == INSTALADO &&
                   local_item(j, MODULO) == INSTALADO;

        case P_IDENTIDADE:
            return j->sala == COMANDO &&
                   j->caixa_preta &&
                   j->plaqueta &&
                   j->documentos[12] &&
                   j->documentos[15];

        default:
            return 0;
    }
}

// Verifica a sequencia selecionada pelo jogador
int resolver_sequencia(Jogo *j, int puzzle,
                       int a, int b, int c) {

    if (!puzzle_disponivel(j, puzzle) ||
        a != 1 || b != 2 || c != 3)
        return 0;

    switch (puzzle) {
        case P_ENERGIA:
            j->energia_restaurada = 1;
            return 1;

        case P_QUARENTENA:
            j->protocolo = 1;
            return 1;

        case P_CAIXA_PRETA:
            j->caixa_preta = 1;
            j->locais[MODULO] = COMANDO;
            return 1;

        case P_CAPSULA:
            j->capsula_pronta = 1;
            return 1;

        default:
            return 0;
    }
}

// Autoriza o acesso a contencao
int autorizar_contencao(Jogo *j) {
    if (j == NULL || j->evento_pendente ||
        j->sala != COMANDO ||
        !j->caixa_preta ||
        !j->documentos[13] ||
        j->contencao_aberta)
        return 0;

    j->contencao_aberta = 1;

    return 1;
}

// Examina a identificacao da camara criogenica
int examinar_plaqueta(Jogo *j) {
    if (j == NULL || j->evento_pendente ||
        j->sala != CRIOGENIA)
        return 0;

    j->plaqueta = 1;

    return 1;
}

int plaqueta_examinada(Jogo *j) {
    return j != NULL && j->plaqueta;
}

// Puzzle opcional de identidade
// Camara 1 = C-01
// Cargo 1 = capitao
int identificar_jogador(Jogo *j,
                        int camara, int cargo) {

    if (!puzzle_disponivel(j, P_IDENTIDADE) ||
        camara != 1 || cargo != 1)
        return 0;

    j->identidade = 1;
    j->documentos[16] = 1;

    return 1;
}

// Retorna o ano quando ele for descoberto
int ano_atual(Jogo *j) {
    if (j == NULL || !j->caixa_preta)
        return 0;

    return 2150;
}

// Verifica a disponibilidade dos documentos
int documento_disponivel(Jogo *j, int id) {
    if (j == NULL || j->evento_pendente ||
        id < 1 || id > TOTAL_DOCUMENTOS)
        return 0;

    // Documentos encontrados podem ser relidos
    if (j->documentos[id])
        return 1;

    if (id == 1)
        return j->sala == CRIOGENIA;

    if (id >= 2 && id <= 8)
        return j->sala == ALOJAMENTOS;

    if (id == 9)
        return j->sala == ENGENHARIA;

    if (id >= 10 && id <= 12)
        return j->sala == LABORATORIO;

    if (id == 13)
        return j->sala == LABORATORIO && j->dados;

    if (id == 14)
        return j->sala == COMANDO &&
               local_item(j, UNIDADE_DADOS) == INSTALADO;

    if (id == 15)
        return j->sala == COMANDO && j->caixa_preta;

    if (id == 16 || id == 17)
        return j->sala == COMANDO && j->identidade;

    if (id == 18)
        return j->sala == COMANDO &&
               j->energia_restaurada;

    if (id == 19)
        return j->sala == CAPSULA;

    if (id == 20 || id == 21)
        return j->sala == CONTENCAO;

    return 0;
}

// Registra a descoberta de um documento
int ler_documento(Jogo *j, int id) {
    if (!documento_disponivel(j, id))
        return 0;

    j->documentos[id] = 1;

    return 1;
}

// Verifica se um documento ja foi descoberto
int documento_lido(Jogo *j, int id) {
    if (j == NULL || id < 1 || id > TOTAL_DOCUMENTOS)
        return 0;

    return j->documentos[id];
}

// Consulta o evento de terror atual
int evento_atual(Jogo *j) {
    if (j == NULL)
        return 0;

    return j->evento_pendente;
}

// Verifica se um evento ja aconteceu
int evento_visto(Jogo *j, int id) {
    if (j == NULL || id < 1 || id > TOTAL_EVENTOS)
        return 0;

    return j->eventos[id];
}

// Encerra o evento e retoma a exploracao
int continuar_evento(Jogo *j) {
    if (j == NULL || !j->evento_pendente)
        return 0;

    j->evento_pendente = 0;

    return 1;
}

// Examina as janelas da nave
int examinar_janela(Jogo *j) {
    if (j == NULL || j->evento_pendente ||
        (j->sala != COMANDO &&
         j->sala != CORREDOR_CENTRAL))
        return 0;

    if (j->sala == COMANDO && j->caixa_preta)
        disparar_evento(j, 6);

    return 1;
}
