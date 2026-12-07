# Interface web — Versão 1.0

Python 3, Flask, Jinja, HTML e CSS. ctypes carrega a biblioteca compartilhada C. Gunicorn executa a aplicação na hospedagem.

| Arquivo | Responsabilidade |
|---|---|
| app.py | Rotas, formulários, validação e gerenciamento das sessões |
| motor.py | Tipos ctypes, carregamento da biblioteca e consulta de estado |
| narrativa.py | Textos, puzzles, documentos, correspondências e finais |
| templates/ | Interface HTML/Jinja, confronto e resumo das transmissões |
| static/css/estilo.css | Aparência |
| requirements.txt | Flask e Gunicorn |
| teste_integracao.py | Testes Python/C |
| teste_web.py | Testes da interface e dos quatro finais |
| teste_sessoes.py | Isolamento, reinício e expiração de partidas |

## Sessões

O motor C é a fonte do estado. O Flask guarda um identificador aleatório em cookie assinado e o associa a um ponteiro C em um dicionário no servidor. A trava protege as operações do motor; cada requisição utiliza g.jogo. O reinício libera apenas a partida atual. Partidas inativas por seis horas são liberadas na próxima requisição de jogo; limite de 100 partidas.

Não há autenticação nem persistência em disco. O servidor hospedado deve usar apenas um worker, sem reciclagem programada de processos. O segredo da assinatura vem da variável SECRET_KEY; ECOS_HTTPS=1 ativa o cookie Secure na hospedagem. Não publicar valores secretos.

## Rotas

| Método | Rota | Finalidade |
|---|---|---|
| GET | / | Menu |
| GET | /jogar | Interface e retomada |
| POST | /nova-partida | Reinício individual |
| POST | /interagir | Ações dos formulários |
| POST | /comunicacoes | Registro unificado das decisões |
| GET | /estado | Consulta JSON |
| POST | /acao | Ações JSON |
| POST | /reiniciar | Reinício JSON |

A biblioteca e o ambiente virtual não são versionados. Recompile a biblioteca se alterar C. Consulte o [README principal](../README.md) para instalação.

## Testes

Com a biblioteca compilada e ambiente virtual ativo:

```bash
python teste_integracao.py
python teste_web.py
python teste_sessoes.py
```

O cliente de testes Flask executa as rotas sem abrir navegador. A experiência visual e narrativa é avaliada em playtest separado.

## Publicação

[Jogar online](https://ecos-do-vazio-rpg.onrender.com) | [Configuração do Render](../docs/12-hospedagem.md).
