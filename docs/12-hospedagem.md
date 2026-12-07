# Hospedagem — Versão 1.0

Publicado em 07/12/2026: [Ecos do Vazio](https://ecos-do-vazio-rpg.onrender.com).

## Configuração do Render

Web Service, GitHub, branch main, runtime Python 3, Virginia (US East), plano Free. Root Directory vazio para acessar src e web.

**Build Command:**

```bash
pip install -r web/requirements.txt && gcc -std=c11 -Wall -Wextra -Wpedantic -fPIC -shared src/inventario.c src/historico.c src/jogo.c -o web/libecos.so
```

**Start Command:**

```bash
gunicorn --chdir web --workers 1 --bind 0.0.0.0:$PORT app:app
```

Variáveis de ambiente: SECRET_KEY (valor aleatório secreto gerado no painel) e ECOS_HTTPS=1. Não versionar segredos. Um worker é necessário porque as partidas vivem na memória do processo.

## Validação e manutenção

O primeiro deploy do commit 1d93e61 foi concluído com sucesso; Gunicorn 23.0.0 iniciou e o serviço respondeu HTTP 200. Após mudanças no código, executar os testes locais e acompanhar os logs do novo deploy. Alterações documentais também podem disparar implantação se o auto-deploy estiver ativo.

## Limitações

O plano gratuito pode entrar em repouso após inatividade (15 minutos), com demora no primeiro acesso. A partida não sobrevive a desligamento, reinício ou deploy. Cada navegador/perfil mantém uma sessão; abas do mesmo perfil compartilham progresso. Limite de 100 partidas em memória e expiração por seis horas de inatividade, com limpeza no próximo acesso. Não há banco de dados, conta ou salvamento permanente. Os endpoints de integração não transmitem dados a destinatários reais.

## Referências

- [Deploy Flask](https://render.com/docs/deploy-flask)
- [Web Services](https://render.com/docs/web-services)
- [Serviços gratuitos](https://render.com/docs/free)

[README](../README.md) | [Interface web](../web/README.md)
