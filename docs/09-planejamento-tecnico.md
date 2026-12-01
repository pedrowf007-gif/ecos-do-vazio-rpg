# 09 — Planejamento técnico

## Requisitos da prova
Lógica base em C; alocação dinâmica com malloc/calloc/free e ponteiros; modularização em main.c, headers e implementações; criar, inserir, remover, consultar, verificar vazio e destruir ambas as estruturas. GitHub com commits reais de progresso e README com autoria e comandos validados. Modalidade extra: interface web Python, biblioteca dinâmica C chamada por ctypes. Pesos: ED 20%, aplicação 10%, modularização 15%, GitHub 15%, apresentação 20%, integração 20%.

## Arquivos planejados (ainda não implementados)
- src/inventario.h e .c: Item, nó, lista, operações e limite de 4.
- src/historico.h e .c: decisão, nó, pilha, push/pop/top/vazia/destruir.
- src/jogo.h e .c: estado, salas, localização dos itens, flags, regras de puzzles e finais; chama lista e pilha.
- src/main.c: testes de terminal e demonstração das ED.
- web/app.py: Flask, rotas simples e ctypes; web/templates e web/static: interface textual.
- Textos do jogo podem ficar em dados de apresentação, liberados por flags retornadas pelo C; docs internos não devem ser servidos.

## Estratégia simples
O motor em C é fonte de verdade para inventário, decisões, localização e progresso. Python chama funções de C e renderiza o estado retornado. Um único jogador local na versão acadêmica; reiniciar libera o estado anterior. Não expor ponteiros internos diretamente à interface: usar identificadores e funções de consulta. Validar argumentos e resultados de alocação; liberar nós ao remover/destruir. Históricos guardam valores anteriores de escolhas pequenas, não cópias do inventário. Limitar ações a estados válidos e evitar duplicação.

## Testes previstos
Lista vazia, coleta até quatro, coleta quando cheia, remoção início/meio/fim, recuperação de item largado, item incorreto, destruir lista. Pilha vazia, push de várias decisões, top, pop LIFO, restauração de decisão, selar/limpar, destruir. Puzzles em ordem, itens opcionais, falhas recuperáveis, identidade ignorada, todos os três finais, reinício sem vazamento. Testar GCC com warnings e sanitizers e chamadas ctypes. Comandos concretos só após implementação e validação.

## Etapas
1. Revisar roteiro e puzzle/itens.
2. Implementar e testar inventário e pilha em C.
3. Motor e main de demonstração.
4. Biblioteca compartilhada e integração Python.
5. Interface web, textos e testes de ponta a ponta.
6. README de entrega e preparação da apresentação.

Manter o nível de complexidade compatível com as aulas e documentar alterações por commits. Nenhum código foi criado nesta etapa.
