# Motor C

Implementação em C11, com alocação dinâmica, ponteiros e liberação explícita da memória.

| Arquivo | Responsabilidade |
|---|---|
| `inventario.h/.c` | Lista encadeada de itens |
| `historico.h/.c` | Pilha de decisões |
| `jogo.h/.c` | Estado e regras da partida |
| `main.c` | Testes das estruturas e motor |
| `testes_puzzles.c` | Testes de puzzles, eventos e finais |

A lista guarda o ID e o ponteiro para o próximo nó. A inserção ocorre no final, e a remoção pode ocorrer em qualquer posição. O limite é quatro objetos. O motor mantém a localização de itens descartados para recuperação posterior.

A pilha guarda a decisão anterior (tipo, destinatário, valor e anexo), permitindo desfazer alterações em ordem LIFO. Inserção, consulta e remoção do topo são O(1); contagem é O(n). As operações de busca e remoção na lista percorrem os nós.

`criar_jogo` usa `calloc` e inicializa as estruturas; `liberar_jogo` libera inventário, histórico e partida. O final limpa os Ecos.

Os comandos de compilação, testes com sanitizadores e criação de `libecos.so` estão no [README principal](../README.md). A biblioteca não inclui main.c nem os testes.
