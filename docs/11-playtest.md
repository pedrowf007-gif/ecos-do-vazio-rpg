# Playtest e refinamento — Beta 0.9

Objetivo: avaliar a experiência de jogo além dos testes automatizados. Registrar problemas antes de modificar o código.

## Roteiro

- Jogar do menu até um final sem consultar soluções.
- Avaliar clareza das pistas, inventário cheio, descarte, recuperação e uso de objetos.
- Observar ritmo, narrativa, horror e relação com Ishaan.
- Testar comunicações, Ecos, identidade e preparação opcional da cápsula.
- Avaliar os três desfechos e consequências.
- Testar retorno ao menu, retomada, reinício e diferentes tamanhos de janela.

## Registro de ocorrências

```text
ID:
Categoria: bug / interface / narrativa / balanceamento / conteúdo extra
Localidade ou momento:
O que aconteceu:
Resultado esperado ou sugestão:
Passos para reproduzir:
Prioridade: crítica / alta / média / baixa
Estado: aberto / em correção / corrigido / validado / adiado
```

Crítica: impede continuar ou perde progresso indevidamente. Alta: prejudica uma função importante. Média: dificulta compreensão ou ritmo. Baixa: ajuste visual, textual ou opcional.

## Registro atual

Playtest manual iniciado pelo desenvolvedor. Nenhuma ocorrência foi registrada neste arquivo até o momento. A clareza dos puzzles, o ritmo de deslocamento, a legibilidade da interface e a força dos finais são hipóteses de avaliação, não bugs confirmados.

## Critério de conclusão

Registrar ocorrências, priorizar problemas que comprometem a entrega, selecionar melhorias e repetir as rotas afetadas. A versão 1.0 não foi publicada.

## Após as correções

Reexecutar testes C com sanitizadores, recompilar a biblioteca, executar `teste_integracao.py` e `teste_web.py` e reproduzir manualmente cada problema corrigido. Separar bugs obrigatórios de ideias extras.
