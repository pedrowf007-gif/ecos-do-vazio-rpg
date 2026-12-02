# Ecos do Vazio — RPG textual

Projeto da Prova Prática 02 — Estrutura de Dados Aplicada (professor Jean Nunes).

**Status:** Beta 0.9 — implementação concluída, testes automatizados aprovados no Codespace do desenvolvedor. Playtest manual em andamento; refinamento pendente.

RPG textual de investigação, enigmas e horror cósmico, ambientado na nave Orpheus, com a IA Ishaan.

## Identificação acadêmica

- Aluno: Pedro Freitas.
- Disciplina: Estrutura de Dados Aplicada.
- Professor: Jean Nunes.
- Avaliação: Prova Prática 02.
- GitHub: `pedrowf007-gif`.

## Estruturas e arquitetura

- Lista encadeada dinâmica em C: inventário de quatro espaços, com inserção, consulta, remoção e recuperação de objetos.
- Pilha dinâmica em C: Ecos, restauração de decisões na ordem LIFO.
- C controla as regras e a memória; Python/Flask e ctypes conectam o motor à interface HTML/CSS, sem JavaScript.
- Uso das duas estruturas autorizado pelo professor. Modalidade de demonstração web.

## Funcionalidades

Nove localidades, sete objetos, seis puzzles, 21 documentos, seis eventos de horror, sete destinatários, comunicações, decisões reversíveis e três finais.

## Execução (Linux, Codespaces ou WSL)

Requisitos: GCC, Python 3, venv e Git. O repositório privado exige acesso autorizado. No Codespaces, pule a clonagem e execute os comandos a partir da raiz.

```bash
git clone https://github.com/pedrowf007-gif/ecos-do-vazio-rpg.git
cd ecos-do-vazio-rpg
```

```bash
gcc -std=c11 -Wall -Wextra -Wpedantic -fPIC -shared src/inventario.c src/historico.c src/jogo.c -o web/libecos.so
cd web
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Abra http://localhost:5000 ou a porta 5000 privada no Codespaces. Ctrl+C encerra o servidor. Há uma única partida em memória: voltar ao menu preserva o estado; iniciar nova expedição ou reiniciar o servidor o apaga. Não há multiplayer, salvamento persistente ou transmissões reais.

## Testes

Na raiz:

```bash
mkdir -p bin
gcc -std=c11 -Wall -Wextra -Wpedantic -g -fsanitize=address,undefined src/main.c src/inventario.c src/historico.c src/jogo.c src/testes_puzzles.c -o bin/testes_ecos
ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1 ./bin/testes_ecos
```

Com a biblioteca compilada e ambiente Python ativo:

```bash
cd web
source .venv/bin/activate
python teste_integracao.py
python teste_web.py
```

O main.c executa testes, não uma CLI jogável. A avaliação manual está em andamento e a instalação em ambiente limpo permanece pendente.

## Documentação

- [Motor C](src/README.md)
- [Interface web](web/README.md)
- [Documentação interna — contém spoilers](docs/README.md)
- [Histórico de versões](CHANGELOG.md)
- [Playtest e refinamento](docs/11-playtest.md)

## Próximas etapas

- [x] Motor, estruturas de dados e interface.
- [x] Conteúdo principal e finais.
- [x] Testes automatizados registrados e aprovados no ambiente de desenvolvimento.
- [ ] Playtest manual e registro de ocorrências (em andamento).
- [ ] Correções, melhorias selecionadas e regressão.
- [ ] Validação em ambiente limpo e apresentação.
