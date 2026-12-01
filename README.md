# Ecos do Vazio — RPG textual

Projeto da **Prova Prática 02 — Estrutura de Dados Aplicada**, do professor Jean Nunes.

## Proposta

RPG textual curto de investigação, enigmas e horror cósmico, ambientado em uma nave de exploração espacial aparentemente abandonada. O jogador desperta sem memória, administra seu inventário, consulta registros e conversa com a IA de bordo, Ixan.

## Estruturas de dados planejadas

- **Lista encadeada dinâmica em C:** inventário limitado, consulta, inserção e remoção de qualquer item.
- **Pilha dinâmica em C:** Ecos, histórico LIFO de decisões narrativas reversíveis.

O uso de ambas as estruturas foi autorizado pelo professor. A lógica e o estado do jogo serão mantidos em C. A interface web deverá utilizar Python (Flask) e ctypes para chamar uma biblioteca compartilhada em C.

## Organização

- [docs/](docs/README.md): planejamento narrativo e técnico (contém spoilers).
- [src/](src/README.md): futuro núcleo em C, incluindo testes de terminal.
- [web/](web/README.md): futura interface web.

## Status

Em planejamento. Ainda não existem código executável nem comandos de compilação validados. O nome do aluno e as instruções completas de execução serão incluídos antes da entrega.
