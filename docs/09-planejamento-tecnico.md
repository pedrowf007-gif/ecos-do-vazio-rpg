# Arquitetura e implementação técnica — Versão 1.0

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

C é a fonte das regras e do estado. Python consulta o motor e renderiza textos por IDs. A narrativa fica em narrativa.py. Os documentos internos não são servidos ao jogador. O Flask associa cada cookie assinado a uma partida C independente em memória. Gunicorn atende a aplicação no Render com um worker. Não há autenticação por conta nem persistência em disco.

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
| web/teste_sessoes.py | Testes de isolamento, reinício e expiração |
| web/requirements.txt | Flask e Gunicorn |

## Estruturas e memória

Lista com IDs e ponteiros para os próximos nós. Inserção ao final, busca e remoção O(n). Pilha com inserção, consulta e remoção do topo O(1); contagem O(n). Decisao armazena tipo, destinatário, valor anterior e anexo anterior.

Criar partida usa calloc; criar estruturas usa malloc; remoção usa free. Falhas de criação são tratadas. Confirmar final limpa histórico; reinício individual, expiração de sessões e encerramento normal do servidor liberam as estruturas e partidas correspondentes. Uma trava protege o motor durante cada requisição. A limpeza por inatividade ocorre na próxima requisição de jogo.

## Estado e IDs

Salas 1–9; itens 1–7; puzzles 1–6 (P5 cápsula e P6 identidade opcionais); documentos 1–21; eventos 1–6; destinatários 1–7; finais 0–4 (0 = nenhum); etapas de confronto 0–6 (0 = não iniciado, 1–5 = diálogo, 6 = decisão). O motor mantém localização, portas, componentes, energia, protocolo, dados, identidade, documentos, eventos e escolhas. Seletores enviam três inteiros, sem armazenar uma sequência parcial no motor.

## Rotas

- GET / e /jogar: menu e interface.
- POST /interagir, /comunicacoes e /nova-partida: formulários, decisões unificadas e reinício individual.
- GET /estado, POST /acao e /reiniciar: consulta e ações JSON para integração.

A lista de ações associa funções C e quantidade de argumentos. Os formulários validam inteiros, intervalos e associação de documentos/itens aos pontos de interesse. O C valida regras, bloqueia ações depois do final e durante eventos pendentes. O ponteiro não é exposto.

## Testes

Lista vazia/cheia, remoção, recuperação, pilha vazia, push/pop, LIFO, limpeza, puzzles, identidade, cápsula, quatro finais, eventos, reinício, comunicação unificada, progressão sequencial e sessões independentes. Testes C aprovados na etapa anterior; integração Python/C, web e sessões aprovadas em 07/12/2026. Playtest interno sem ocorrências relatadas. Primeiro deploy do Render bem-sucedido e resposta HTTP 200; avaliação externa pendente.

Comandos atuais: [README principal](../README.md), [motor C](../src/README.md), [interface web](../web/README.md).

## Hospedagem

A implantação usa um worker do Gunicorn, biblioteca compilada no build e variáveis de ambiente SECRET_KEY e ECOS_HTTPS. Limite de 100 partidas e expiração após seis horas sem acesso. O estado não sobrevive a reinicialização do processo. Veja [12 — Hospedagem](12-hospedagem.md).
