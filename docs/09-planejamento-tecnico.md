# Arquitetura e implementação técnica — Beta 0.9

Este documento descreve a implementação atual; o planejamento original permanece no histórico do GitHub.

## Requisitos acadêmicos

Motor C com ponteiros, alocação dinâmica, operações essenciais, modularização e versionamento. Modalidade web com CPython, Flask e ctypes. Lista e pilha autorizadas pelo professor. Pesos: ED 20%, aplicação 10%, modularização 15%, GitHub 15%, apresentação 20%, integração 20%.

## Arquitetura

```text
Navegador — HTML/CSS e formulários
       |
Flask/Jinja — app.py e templates
       |
ctypes — motor.py
       |
libecos.so — inventario.c, historico.c, jogo.c
```

C é a fonte das regras e do estado. Python consulta o motor e renderiza textos por IDs. A narrativa fica em narrativa.py. Os documentos internos não são servidos ao jogador. O servidor acadêmico mantém uma partida, sem autenticação ou persistência; manter a porta privada.

| Arquivos | Responsabilidade |
|---|---|
| src/inventario.h e .c | Lista encadeada de quatro itens |
| src/historico.h e .c | Pilha de decisões |
| src/jogo.h e .c | Estado opaco Jogo, regras e validações |
| src/main.c | Testes em C, não CLI jogável |
| src/testes_puzzles.c | Progressão, eventos, decisões e finais |
| web/motor.py | Tipos ctypes e consulta de estado |
| web/app.py | Rotas, validação, ações e ciclo de vida |
| web/narrativa.py | Ambientes, registros, eventos e finais |
| web/templates e static | Interface HTML/Jinja e CSS |
| web/teste_integracao.py | Teste Python/C |
| web/teste_web.py | Testes pelo cliente Flask |

## Estruturas e memória

Lista com IDs e ponteiros para os próximos nós. Inserção ao final, busca e remoção O(n). Pilha com inserção, consulta e remoção do topo O(1); contagem O(n). Decisao armazena tipo, destinatário, valor anterior e anexo anterior.

Criar partida usa calloc; criar estruturas usa malloc; remoção usa free. Falhas de criação são tratadas. Confirmar final limpa histórico; reinício e encerramento normal do servidor liberam as duas estruturas e a partida.

## Estado e IDs

Salas 1–9; itens 1–7; puzzles 1–6 (P5 cápsula e P6 identidade opcionais); documentos 1–21; eventos 1–6; destinatários 1–7; finais 0–3 (0 = nenhum). O motor mantém localização, portas, componentes, energia, protocolo, dados, identidade, documentos, eventos e escolhas. Seletores enviam três inteiros, sem armazenar uma sequência parcial no motor.

## Rotas

- GET / e /jogar: menu e interface.
- POST /interagir e /nova-partida: formulários e reinício.
- GET /estado, POST /acao e /reiniciar: consulta e ações JSON para integração.

A lista de ações associa funções C e quantidade de argumentos. Os formulários validam inteiros, intervalos e associação de documentos/itens aos pontos de interesse. O C valida regras, bloqueia ações depois do final e durante eventos pendentes. O ponteiro não é exposto.

## Testes

Lista vazia/cheia, remoção, recuperação, pilha vazia, push/pop, LIFO, limpeza, puzzles, identidade, cápsula, três finais, eventos, reinício. Testes C, integração Python/C e web aprovados no Codespace do desenvolvedor. Playtest manual iniciado; instalação em ambiente limpo pendente.

Comandos atuais: [README principal](../README.md), [motor C](../src/README.md), [interface web](../web/README.md).
