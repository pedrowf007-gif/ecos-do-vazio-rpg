# Mecânicas — Versão 1.0

## Inventário — lista encadeada dinâmica

Capacidade de quatro espaços e sete objetos únicos. A coleta insere um nó ao final; consultar percorre a lista; remover permite qualquer posição. Um objeto largado permanece na sala e pode ser recuperado. Documentos não ocupam espaço.

Estados de localização no motor: sala 1–9, 0 no inventário, -1 instalado, -2 bloqueado e -3 inválido. O indicador de item largado diferencia objetos abandonados pelo jogador. Chave, credencial e leitor são reutilizáveis; fusível, unidade de dados, bateria e módulo são instalados. A mídia mantém seu estado ao ser largada e recuperada.

## Ecos — pilha dinâmica

Cada nó guarda tipo, destinatário, valor anterior e anexo anterior. Uma alteração válida insere o estado anterior no topo; pop restaura a alteração mais recente, em LIFO. Escolhas idênticas não criam Eco. A consulta do topo não altera a pilha. A contagem percorre os nós; a limpeza libera todos.

Os Ecos desfazem apenas mensagens, destino dos registros e confissão, não movimento, itens, puzzles, documentos ou eventos. Disponíveis no comando ou na etapa 6 do confronto na contenção, com energia restaurada, sem evento pendente e antes do final.

## Comunicações

| ID | Destinatário | Requisito após restaurar energia |
|---:|---|---|
| 1 | Peter Wagner | D06 |
| 2 | Daniel | D07 |
| 3 | Soraya | D04 |
| 4 | Nádia | D05 |
| 5 | Akemi | D08 |
| 6 | Adrian | P6 e D17 |
| 7 | Evelyn | P6 e D17 |

Mensagens: 0 pendente, 1 verdade, 2 sóbria, 3 silêncio. Verdade e sóbria exigem D15; silêncio pode ser escolhido antes. Só Soraya pode receber D04 como anexo, desde que a escolha não seja silêncio. Adrian e Evelyn recebem mensagem de alguém vivo.

Registros: 0 pendente, 1 transmitir, 2 destinar ao descarte; exige dados recuperados. Confissão: 0 pendente, 1 assumir responsabilidade, 2 preservar anonimato; exige identidade.

O formulário unificado registra apenas escolhas alteradas. Se alguma operação falhar, as mudanças realizadas naquele envio são desfeitas pela pilha. É possível revisar as escolhas antes da decisão final. Nenhum envio ocorre durante a exploração. Na confirmação de qualquer final, as mensagens verdadeiras ou sóbrias preparadas, os registros escolhidos para transmissão e a confissão escolhida são considerados transmitidos. São indicadores fictícios, sem envio externo, descarte real de arquivos ou confirmação de recebimento.

## Puzzles e eventos

Puzzles 2–5 usam três seletores HTML, validados pelo C. Tentativas incorretas não consomem os componentes. P5 e P6 são opcionais.

Há seis eventos de terror únicos, sem dano, combate, sorteio ou temporizador. Enquanto um evento está pendente, o motor bloqueia ações de exploração e decisão até Continuar. Recarregar não repete o gatilho.

## Encerramento e sessão

A exploração inicial da contenção permite retorno ao comando. Escutar o Coro inicia um diálogo sequencial de cinco etapas, com bloqueio das ações de exploração. D20 e D21 são registrados automaticamente após as etapas 4 e 5; a etapa 6 libera revisão das comunicações e decisão final. O Abandono é uma alternativa disponível na cápsula preparada, sem exigir confronto. Consultar um final possível não modifica o estado. A interface oferece confirmação antes de encerrar; o C bloqueia ações posteriores e limpa os Ecos. O relatório final exibe documentos, puzzles, eventos, identidade, cápsula, correspondências e decisões. Não há pontuação moral.

Cada sessão possui uma partida independente em memória. Iniciar nova expedição libera somente a partida daquele navegador. O limite é 100 partidas; sessões inativas por seis horas são liberadas na próxima requisição de jogo. Não há multiplayer cooperativo, conta ou salvamento persistente. Reinicializações do servidor apagam as partidas.
