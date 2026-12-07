# Playtest e refinamento — Versão 1.0

Objetivo: avaliar a experiência de jogo além dos testes automatizados. Registrar problemas antes de modificar o código.

## Roteiro

- Jogar do menu até um final sem consultar soluções.
- Avaliar clareza das pistas, inventário cheio, descarte, recuperação e uso de objetos.
- Observar ritmo, narrativa, horror e relação com Ishaan.
- Testar comunicações, Ecos, identidade e preparação opcional da cápsula.
- Avaliar os quatro desfechos e consequências.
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

- Playtest interno finalizado: desenvolvedor relatou que o jogo rodou perfeitamente; nenhuma correção adicional foi solicitada nessa rodada.
- 07/12/2026: testes de integração, interface web e sessões individuais aprovados no Codespace.
- 07/12/2026: Gunicorn inicializado localmente; primeiro deploy do Render concluído com sucesso, HTTP 200.
- Validação online: desenvolvedor relatou sucesso, sem resultados detalhados de cada caso.
- Playtest externo: pendente de feedback; não há avaliações externas registradas.

## Critério de conclusão

Registrar ocorrências, priorizar problemas que comprometem a entrega, selecionar melhorias e repetir as rotas afetadas. A versão 1.0 está publicada para avaliação externa. Registrar novos problemas se forem encontrados, sem confundir sugestões com bugs.

## Após as correções

Reexecutar testes C com sanitizadores, recompilar a biblioteca, executar `teste_integracao.py`, `teste_web.py` e `teste_sessoes.py` e reproduzir manualmente cada problema corrigido. Separar bugs obrigatórios de ideias extras.
