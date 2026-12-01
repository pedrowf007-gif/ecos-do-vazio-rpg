# 05 — Mecânicas

## Inventário — lista encadeada dinâmica em C
Quatro slots, um por item. Coletar, consultar, largar, recuperar e usar em equipamento compatível. Pode remover qualquer posição. Objetos não se duplicam; um item está em uma sala, no inventário ou instalado/consumido. Se cheio, coleta falha sem mover o objeto. Documentos descobertos não ocupam slots. Itens essenciais nunca são descartados permanentemente por engano. Não há combate.

## Ecos — pilha dinâmica em C
Escolhas narrativas selecionadas geram um nó contendo tipo da decisão e valor anterior. Última decisão é a primeira a ser revertida. Consulta do topo e verificação de vazio. O Eco desfaz apenas decisões pendentes (rascunhos de transmissão, destino dos registros, confissão), não movimento, itens ou puzzles. Reverter restaura o valor anterior e remove o nó. Uma escolha nova pode ser empilhada após desfazer. Confirmar a escolha final sela as decisões, envia transmissões programadas e limpa o histórico. Nenhuma mensagem já enviada é desfeita. Essa solução evita restaurar toda a memória do jogo e paradoxos. Apresentar como fenômeno de percepção/memória causado pela entidade, sem afirmar que o passado físico mudou.

## Escolhas
- Familiares: programar mensagem verdadeira, mensagem sóbria de falecimento ou silêncio. Sem respostas; destinatários podem ser selecionados individualmente após desbloquear os registros. A situação atual dos familiares não é confirmada.
- Registros científicos: preservar cópia protegida para estudo futuro ou apagar ao finalizar. Não bloquear puzzles necessários; a cópia é separada dos dados de navegação.
- Confissão: se identidade descoberta, incluir confissão ou permanecer anônimo na transmissão final. Não envia automaticamente caso o jogador opte por silêncio; pode usar canal de emergência separado, mediante escolha.
- Final: destruir a nave ou unir-se à entidade. Irreversível.

Sem pontos de moralidade. Decisões menores podem variar frases do epílogo, sem gerar novos finais. Interface deixa claro quando ações estão pendentes e quando serão confirmadas.
