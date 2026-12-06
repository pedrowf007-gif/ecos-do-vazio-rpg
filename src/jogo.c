
#include <stdlib.h>
#include "jogo.h"
#include "inventario.h"
#include "historico.h"

// ==================================================
// ESTADO DA PARTIDA
// ==================================================

struct jogo {
    Inventario *inv;
    Historico *hist;

    int sala;
    int locais[TOTAL_ITENS + 1];
    int largados[TOTAL_ITENS + 1];

    // Portas e sistemas
    int saida_aberta;
    int energia_restaurada;
    int laboratorio_aberto;
    int contencao_aberta;
    int etapa_confronto;

    // Progresso dos puzzles
    int protocolo;
    int dados;
    int caixa_preta;
    int painel_capsula;
    int capsula_pronta;
    int identidade;
    int plaqueta;

    // Documentos e eventos de terror
    int documentos[TOTAL_DOCUMENTOS + 1];
    int eventos[TOTAL_EVENTOS + 1];
    int evento_pendente;

    // Decisoes e encerramento
    int mensagens[TOTAL_DESTINATARIOS + 1];
    int anexo_soraya;
    int registros;
    int confissao;
    int final;
};


// ==================================================
// GERENCIAMENTO DA PARTIDA
// ==================================================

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


// ==================================================
// CONSULTAS
// ==================================================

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


// ==================================================
// MOVIMENTACAO
// ==================================================

// Verifica uma conexao nos dois sentidos
static int conecta(int origem, int destino,
                   int a, int b) {

    return (origem == a && destino == b) ||
           (origem == b && destino == a);
}

// Verifica se a movimentacao e permitida
int pode_mover(Jogo *j, int destino) {
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->etapa_confronto != CONFRONTO_INATIVO ||
        j->evento_pendente != 0)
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


// ==================================================
// GATILHOS DOS EVENTOS DE TERROR
// ==================================================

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


// ==================================================
// INVENTARIO E OBJETOS
// ==================================================

// Coleta um objeto da sala atual
int coletar_item(Jogo *j, int id) {
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->etapa_confronto != CONFRONTO_INATIVO ||
        j->evento_pendente ||
        local_item(j, id) != j->sala)
        return 0;

    if (!inserir_item(j->inv, id))
        return 0;

    j->locais[id] = NO_INVENTARIO;
    j->largados[id] = 0;

    return 1;
}

// Larga um objeto na sala atual
int largar_item(Jogo *j, int id) {
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->etapa_confronto != CONFRONTO_INATIVO ||
        j->evento_pendente ||
        local_item(j, id) != NO_INVENTARIO)
        return 0;

    if (!remover_item(j->inv, id))
        return 0;

    j->locais[id] = j->sala;
    j->largados[id] = 1;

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
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->etapa_confronto != CONFRONTO_INATIVO ||
        j->evento_pendente ||
        local_item(j, id) != NO_INVENTARIO)
        return 0;

    // P1: abre a porta criogenica
    if (j->sala == CRIOGENIA &&
        id == CHAVE &&
        !j->saida_aberta) {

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
        id == UNIDADE_DADOS &&
        j->dados)
        return instalar_item(j, id);

    // P5: abre o painel da capsula
    if (j->sala == CAPSULA &&
        id == CHAVE &&
        !j->painel_capsula) {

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


// ==================================================
// PUZZLES E PROGRESSAO
// ==================================================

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

// Verifica se o protocolo foi realizado
int protocolo_concluido(Jogo *j) {
    return j != NULL && j->protocolo;
}

// Verifica se os dados foram recuperados
int dados_carregados(Jogo *j) {
    return j != NULL && j->dados;
}

// Verifica se o painel da capsula foi aberto
int painel_capsula_aberto(Jogo *j) {
    return j != NULL && j->painel_capsula;
}

// Verifica os requisitos de cada puzzle
int puzzle_disponivel(Jogo *j, int puzzle) {
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->evento_pendente ||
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

    // Verifica se o puzzle esta disponivel
    if (!puzzle_disponivel(j, puzzle))
        return 0;

    // A caixa-preta utiliza uma sequencia diferente
    if (puzzle == P_CAIXA_PRETA) {

        if (a != 3 || b != 1 || c != 2)
            return 0;

    } else {

        // Sequencia dos demais puzzles
        if (a != 1 || b != 2 || c != 3)
            return 0;
    }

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
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->evento_pendente ||
        j->sala != COMANDO ||
        !j->caixa_preta ||
        !j->documentos[13] ||
        j->contencao_aberta)
        return 0;

    j->contencao_aberta = 1;

    return 1;
}


// ==================================================
// IDENTIDADE DO PROTAGONISTA
// ==================================================

// Examina a identificacao da camara criogenica
int examinar_plaqueta(Jogo *j) {
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->evento_pendente ||
        j->sala != CRIOGENIA)
        return 0;

    j->plaqueta = 1;

    return 1;
}

// Verifica se a plaqueta foi examinada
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


// ==================================================
// DOCUMENTOS
// ==================================================

// Verifica a disponibilidade dos documentos
int documento_disponivel(Jogo *j, int id) {
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->evento_pendente ||
        id < 1 || id > TOTAL_DOCUMENTOS)
        return 0;

        // Suspende a leitura durante o confronto
    if (j->etapa_confronto != CONFRONTO_INATIVO)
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

        // Os dialogos sao registrados automaticamente
    if (id == 20 || id == 21)
        return 0;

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


// ==================================================
// EVENTOS DE TERROR
// ==================================================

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
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        !j->evento_pendente)
        return 0;

    j->evento_pendente = 0;

    return 1;
}

// Examina as janelas da nave
int examinar_janela(Jogo *j) {
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->evento_pendente ||
        (j->sala != COMANDO &&
         j->sala != CORREDOR_CENTRAL))
        return 0;

    if (j->sala == COMANDO && j->caixa_preta)
        disparar_evento(j, 6);

    return 1;
}


// ==================================================
// DECISOES E COMUNICACOES
// ==================================================


// Verifica se o terminal de decisoes pode ser usado
static int pode_decidir(Jogo *j) {
    return j != NULL &&
           j->final == FINAL_NENHUM &&
           !j->evento_pendente &&
           j->energia_restaurada &&
           (j->sala == COMANDO ||
            (j->sala == CONTENCAO &&
             j->etapa_confronto == CONFRONTO_DECISAO));
}


// Libera destinatarios conforme os registros descobertos
int destinatario_disponivel(Jogo *j, int id) {
    if (j == NULL || !j->energia_restaurada)
        return 0;

    switch (id) {
        case PETER:
            return j->documentos[6];

        case DANIEL:
            return j->documentos[7];

        case SORAYA:
            return j->documentos[4];

        case NADIA:
            return j->documentos[5];

        case AKEMI:
            return j->documentos[8];

        case ADRIAN:
        case EVELYN:
            return j->identidade && j->documentos[17];

        default:
            return 0;
    }
}

// Consulta a mensagem escolhida
int mensagem_escolhida(Jogo *j, int id) {
    if (j == NULL || id < 1 || id > TOTAL_DESTINATARIOS)
        return MSG_PENDENTE;

    return j->mensagens[id];
}

// Consulta o anexo da mensagem de Soraya
int anexo_soraya(Jogo *j) {
    return j != NULL && j->anexo_soraya;
}

// Consulta o destino dos registros cientificos
int registros_escolhidos(Jogo *j) {
    if (j == NULL)
        return REG_PENDENTE;

    return j->registros;
}

// Consulta a escolha sobre a confissao
int confissao_escolhida(Jogo *j) {
    if (j == NULL)
        return CONF_PENDENTE;

    return j->confissao;
}

// Salva a escolha anterior antes de alterar a mensagem
int configurar_mensagem(Jogo *j, int id,
                        int opcao, int anexo) {

    if (!pode_decidir(j) ||
        !destinatario_disponivel(j, id))
        return 0;

    if (opcao < MSG_VERDADE || opcao > MSG_SILENCIO)
        return 0;

    // Evita anunciar o destino da tripulacao
    // antes de descobrir a caixa-preta
    if (opcao != MSG_SILENCIO && !j->documentos[15])
        return 0;

    if (anexo != 0 && anexo != 1)
        return 0;

    // Somente Soraya pode receber o rascunho
    if (anexo &&
        (id != SORAYA || opcao == MSG_SILENCIO))
        return 0;

    int anterior = 0;

    if (id == SORAYA)
        anterior = j->anexo_soraya;

    // Nao cria Ecos para escolhas identicas
    if (j->mensagens[id] == opcao && anterior == anexo)
        return 0;

    Decisao d = {
        ECO_MENSAGEM,
        id,
        j->mensagens[id],
        anterior
    };

    if (!inserir_decisao(j->hist, d))
        return 0;

    j->mensagens[id] = opcao;

    if (id == SORAYA)
        j->anexo_soraya = anexo;

    return 1;
}

// Define o destino da copia dos registros cientificos
int configurar_registros(Jogo *j, int opcao) {
    if (!pode_decidir(j) ||
        !j->dados ||
        (opcao != REG_TRANSMITIR &&
         opcao != REG_APAGAR) ||
        j->registros == opcao)
        return 0;

    Decisao d = {
        ECO_REGISTROS,
        0,
        j->registros,
        0
    };

    if (!inserir_decisao(j->hist, d))
        return 0;

    j->registros = opcao;

    return 1;
}

// Define se o protagonista confessara sua responsabilidade
int configurar_confissao(Jogo *j, int opcao) {
    if (!pode_decidir(j) ||
        !j->identidade ||
        (opcao != CONF_ASSUMIR &&
         opcao != CONF_ANONIMO) ||
        j->confissao == opcao)
        return 0;

    Decisao d = {
        ECO_CONFISSAO,
        0,
        j->confissao,
        0
    };

    if (!inserir_decisao(j->hist, d))
        return 0;

    j->confissao = opcao;

    return 1;
}


// ==================================================
// MECANICA DE ECOS - PILHA DINAMICA
// ==================================================

// Retorna a quantidade de decisoes reversiveis
int quantidade_ecos(Jogo *j) {
    if (j == NULL)
        return 0;

    return tamanho_historico(j->hist);
}

// Recupera a ultima decisao e restaura seu estado anterior
int desfazer_eco(Jogo *j) {
    if (!pode_decidir(j))
        return 0;

    Decisao d;

    if (!remover_decisao(j->hist, &d))
        return 0;

    switch (d.tipo) {
        case ECO_MENSAGEM:
            j->mensagens[d.destinatario] = d.valor_anterior;

            if (d.destinatario == SORAYA)
                j->anexo_soraya = d.anexo_anterior;

            return 1;

        case ECO_REGISTROS:
            j->registros = d.valor_anterior;
            return 1;

        case ECO_CONFISSAO:
            j->confissao = d.valor_anterior;
            return 1;

        default:
            return 0;
    }
}


// ==================================================
// FINAIS
// ==================================================


// Consulta a etapa atual do confronto
int etapa_confronto_atual(Jogo *j) {
    if (j == NULL)
        return CONFRONTO_INATIVO;

    return j->etapa_confronto;
}


// Inicia voluntariamente o confronto
int iniciar_confronto(Jogo *j) {
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->evento_pendente ||
        j->sala != CONTENCAO ||
        !j->contencao_aberta ||
        j->etapa_confronto != CONFRONTO_INATIVO)
        return 0;

    j->etapa_confronto = 1;

    return 1;
}


// Avanca somente a etapa atual do confronto
int avancar_confronto(Jogo *j, int etapa) {
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->evento_pendente ||
        j->sala != CONTENCAO ||
        etapa < 1 ||
        etapa >= CONFRONTO_DECISAO ||
        etapa != j->etapa_confronto)
        return 0;

    // Registra o dialogo completo do Coro
    if (etapa == 4)
        j->documentos[20] = 1;

    // Registra a ultima resposta de Ishaan
    if (etapa == 5)
        j->documentos[21] = 1;

    // Avanca para a proxima etapa
    j->etapa_confronto++;

    return 1;
}



// Calcula o final sem alterar a partida
int prever_final(Jogo *j, int escolha) {

    // Verifica o estado geral da partida
    if (j == NULL ||
        j->final != FINAL_NENHUM ||
        j->evento_pendente)
        return FINAL_NENHUM;

    // Final IV: Abandono
    if (escolha == ABANDONAR_ORPHEUS) {

        if (j->sala == CAPSULA &&
            j->capsula_pronta)
            return FINAL_ABANDONO;

        return FINAL_NENHUM;
    }

        // Os demais finais exigem o confronto completo
    if (!pode_decidir(j) ||
        j->sala != CONTENCAO ||
        j->etapa_confronto != CONFRONTO_DECISAO ||
        !j->documentos[20] ||
        !j->documentos[21])
        return FINAL_NENHUM;

    // Final III: Ascensao
    if (escolha == ACEITAR_CORO)
        return FINAL_ASCENSAO;

    if (escolha == REJEITAR_CORO) {

        // Final II: Fuga
        if (j->capsula_pronta)
            return FINAL_FUGA;

        // Final I: Redencao
        return FINAL_REDENCAO;
    }

    return FINAL_NENHUM;
}

// Confirma a escolha definitiva do jogador
int confirmar_final(Jogo *j, int escolha) {
    int resultado = prever_final(j, escolha);

    if (resultado == FINAL_NENHUM)
        return FINAL_NENHUM;

    j->final = resultado;

    // As decisoes nao podem mais ser desfeitas
    limpar_historico(j->hist);

    return resultado;
}

// Consulta o final alcancado
int final_atual(Jogo *j) {
    if (j == NULL)
        return FINAL_NENHUM;

    return j->final;
}


// ==================================================
// TRANSMISSOES FINAIS
// ==================================================

// Verifica se uma mensagem foi transmitida
int mensagem_enviada(Jogo *j, int id) {
    if (final_atual(j) == FINAL_NENHUM)
        return 0;

    int opcao = mensagem_escolhida(j, id);

    return opcao == MSG_VERDADE ||
           opcao == MSG_SOBRIA;
}

// Verifica se a copia cientifica foi transmitida
int registros_transmitidos(Jogo *j) {
    return final_atual(j) != FINAL_NENHUM &&
           registros_escolhidos(j) == REG_TRANSMITIR;
}

// Verifica se a confissao foi transmitida
int confissao_transmitida(Jogo *j) {
    return final_atual(j) != FINAL_NENHUM &&
           confissao_escolhida(j) == CONF_ASSUMIR;
}

// Verifica se um objeto foi largado pelo jogador
int item_largado(Jogo *j, int id) {
    if (j == NULL || id < 1 || id > TOTAL_ITENS)
        return 0;

    return j->largados[id];
}
