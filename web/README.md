# Interface web

Python 3, Flask, Jinja, HTML e CSS. `ctypes` carrega a biblioteca compartilhada C.

| Arquivo | Responsabilidade |
|---|---|
| `app.py` | Rotas, formulários, validação e gestão da partida |
| `motor.py` | Tipos ctypes, carregamento da biblioteca e consulta de estado |
| `narrativa.py` | Textos, puzzles, documentos e finais |
| `templates/` | Interface HTML/Jinja |
| `static/css/estilo.css` | Aparência |
| `requirements.txt` | Dependência Flask |
| `teste_integracao.py` | Testes Python/C |
| `teste_web.py` | Testes da interface e progressão |

O motor C é a fonte do estado. O servidor usa uma única partida em memória; não é multiusuário, não possui autenticação nem persistência em disco. Mantenha a porta privada.

Rotas: GET `/` (menu), GET `/jogar` (partida), POST `/nova-partida` (reinício), POST `/interagir` (formulários), GET `/estado` (consulta JSON), POST `/acao` (ações JSON), POST `/reiniciar` (reinício JSON). Os endpoints JSON são usados para integração/testes.

A biblioteca e o ambiente virtual não são versionados. Recompile a biblioteca se alterar o C. Consulte o [README principal](../README.md) para instalação e execução.

Com a biblioteca compilada e o ambiente virtual ativado:

```bash
python teste_integracao.py
python teste_web.py
```

O cliente de testes Flask executa as rotas sem abrir navegador. A avaliação visual e narrativa exige playtest separado.
