# Ecos do Vazio — RPG textual

**Versão 1.0 | Publicado em 07/12/2026**

RPG textual de investigação, enigmas, ficção científica e horror cósmico. Desperte a bordo da N.E. Orpheus, explore os setores da nave e descubra o que aconteceu com a expedição, acompanhado por Ishaan.

**[Jogar Ecos do Vazio](https://ecos-do-vazio-rpg.onrender.com)** — acesso gratuito pelo navegador, sem instalação ou cadastro.

## Identificação acadêmica

- Aluno: Pedro Freitas.
- Disciplina: Estrutura de Dados Aplicada.
- Professor: Jean Nunes.
- Avaliação: Prova Prática 02.
- GitHub: `pedrowf007-gif`.

## Estruturas de dados e arquitetura

O motor em C11 utiliza alocação dinâmica e ponteiros. A lista encadeada implementa o inventário de quatro espaços; a pilha dinâmica implementa os Ecos, que restauram decisões em ordem LIFO. Ambas as estruturas são utilizadas na aplicação, com autorização do professor.

Python/Flask e ctypes integram o motor C à interface HTML/CSS e Jinja, sem JavaScript. Cada sessão possui uma instância independente do motor. A modalidade de apresentação é a demonstração web.

| Funcionalidade | Quantidade |
|---|---:|
| Localidades exploráveis | 9 |
| Objetos | 7 |
| Espaços no inventário | 4 |
| Puzzles | 6 |
| Documentos | 21 |
| Eventos de horror | 6 |
| Destinatários de comunicações | 7 |
| Finais | 4 |

## Executar localmente

Requisitos: Linux, WSL ou Codespaces, GCC, Python 3, venv e Git. O repositório privado requer acesso autorizado. No Codespaces, pule a clonagem e comece na raiz do projeto.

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

Abra http://localhost:5000 ou a porta 5000 privada no Codespaces. Ctrl+C encerra o servidor. Para testar o servidor de produção localmente, na pasta web e com a biblioteca compilada:

```bash
gunicorn --workers 1 --bind 0.0.0.0:5000 app:app
```

## Testes

Na raiz:

```bash
mkdir -p bin
gcc -std=c11 -Wall -Wextra -Wpedantic -g -fsanitize=address,undefined src/main.c src/inventario.c src/historico.c src/jogo.c src/testes_puzzles.c -o bin/testes_ecos
ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1 ./bin/testes_ecos
```

Após compilar a biblioteca e instalar as dependências:

```bash
cd web
source .venv/bin/activate
python -m py_compile app.py motor.py narrativa.py teste_integracao.py teste_web.py teste_sessoes.py
python teste_integracao.py
python teste_web.py
python teste_sessoes.py
```

O main.c é um executável de testes, não uma interface CLI jogável. As baterias de integração, web e sessões passaram no Codespace em 07/12/2026; os testes em C e o playtest interno foram aprovados pelo desenvolvedor na etapa anterior. O primeiro deploy do Render foi concluído com sucesso e respondeu HTTP 200.

## Hospedagem e sessões

Gunicorn com um worker no plano gratuito do Render. Partidas individuais em memória, identificadas por cookie assinado. Abas do mesmo navegador compartilham a sessão; navegadores ou perfis distintos possuem partidas independentes. O reinício afeta apenas a sessão atual. Limite de 100 partidas, expiração após seis horas de inatividade, limpeza no próximo acesso.

Não há salvamento persistente: reinicializações, novos deploys e repouso da instância gratuita podem apagar o progresso. O primeiro acesso após inatividade pode demorar. As transmissões são fictícias, sem envio externo.

Veja a [configuração da hospedagem](docs/12-hospedagem.md).

## Organização e documentação

- [Motor C](src/README.md)
- [Interface web](web/README.md)
- [Documentação interna — contém spoilers](docs/README.md)
- [Histórico de versões](CHANGELOG.md)
- [Playtest e validação](docs/11-playtest.md)

## Situação da entrega

Motor, interface, narrativa, quatro finais, sessões individuais, testes automatizados e hospedagem concluídos. A versão 1.0 foi disponibilizada para playtest externo; resultados dos jogadores e apresentação acadêmica ainda não registrados.
