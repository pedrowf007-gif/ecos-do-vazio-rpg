# Ambientes e roteiro — Versão 1.0

## Mapa funcional

```text
Criogenia (1)
    |
Corredor central (2) --- Alojamentos (3)
    |              +---- Engenharia (4)
Corredor inferior (5)
    |
Centro de comando (6) -- Laboratório (7)
    |              +---- Cápsula de fuga (8)
    +------------------- Contenção (9)
```

Conexões reais bidirecionais: 1–2, 2–3, 2–4, 2–5, 5–6, 6–7, 6–8, 6–9. P1 abre 1–2; P2 libera 2–5, 5–6 e 6–8; a credencial abre 6–7; P4 e D13 permitem autorizar 6–9.

## Localidades

Descrições iniciais de DESCRICOES em `web/narrativa.py`. Ações, pontos de interesse e revisitas podem modificar o texto.

### 1. Criogenia

O frio chega antes da consciência.

Uma película de gelo se parte sobre o vidro. Você inspira profundamente, mas o ar parece ferir seus pulmões.

As outras câmaras estão apagadas. O ambiente cheira a plástico queimado e desinfetante.

Você tenta recordar como chegou até ali.

Tenta recordar seu próprio nome.

Nada.

**Pontos de interesse e progressão:** Câmara criogênica (plaqueta C-01), armário de manutenção (I1), câmaras desativadas, porta (P1), Ishaan (D01 e perguntas). P1 abre a saída; a plaqueta é necessária para P6.

### 2. Corredor central

O metal das paredes adquiriu uma tonalidade amarelada. Faixas vermelhas atravessam o piso, indicando diferentes setores.

Uma caneca abandonada repousa junto à parede.

Além da janela, as estrelas permanecem imóveis.

Você espera ouvir algum som que não venha da ventilação.

**Pontos de interesse e progressão:** Placa da Orpheus, janela e caneca. Conecta criogenia, alojamentos, engenharia e corredor inferior. H01 após P2.

### 3. Alojamentos

A primeira coisa que chama sua atenção é a mesa.

Os pratos ainda estão dispostos sobre ela. Uma cadeira permanece afastada, como se alguém tivesse se levantado há poucos instantes.

Ao redor, pequenos compartimentos guardam os pertences de pessoas que você não consegue recordar.

Este lugar deveria estar cheio de vozes.

**Pontos de interesse e progressão:** Mesa (D02), armário de Samir (I2, D03–05), pertences de Jadir (D06), Branco (I3, D07) e Naomi (D08). Registros pessoais liberam contatos. H03 após P3.

### 4. Engenharia

Uma onda de calor abafado recebe você.

Cabos pendem do teto. Um relé estala em intervalos irregulares.

Sobre uma bancada, ferramentas repousam ao lado de componentes eletrônicos parcialmente desmontados.

Quem trabalhava aqui aparentemente não teve tempo de terminar o serviço.

**Pontos de interesse e progressão:** Quadro de manutenção (D09, P2), bancada (I4 e I6), ventilação. Instalar I2 e resolver P2. H02 após P2.

### 5. Corredor inferior

A iluminação é fraca.

Marcas atravessam as junções metálicas das paredes. O próprio metal parece ter sido dobrado enquanto ainda estava sólido.

**Pontos de interesse e progressão:** Marcas nas paredes e sinalização. Passagem entre corredor central e comando, após P2.

### 6. Centro de comando

Uma cadeira vazia está voltada para a janela panorâmica.

Os terminais exibem informações incompletas. Nenhuma rota está traçada.

**Pontos de interesse e progressão:** Cadeira, janela panorâmica (H06), acesso ao laboratório (I3), caixa-preta (I5, D14–15, P4), equipamentos (I7 após P4), manifesto (P6, D16–17), comunicações (D18), acesso à contenção. Autorizar contenção após P4 e D13.

### 7. Laboratório

Uma divisória de vidro separa a área de pesquisa de uma pequena câmara de observação.

Uma película escura cobre parte da superfície interna.

ISOLAMENTO BIOLÓGICO.

**Pontos de interesse e progressão:** Estação de pesquisa (D10–11), estação médica (D12), observação, quarentena (I5, P3, D13). Cumprir protocolo e copiar dados usando I4. H04 após P3.

### 8. Cápsula de fuga

A cápsula possui apenas um assento.

Correias de segurança pendem sobre ele. Uma pequena janela permite observar o espaço além do casco.

**Pontos de interesse e progressão:** Assento, janela, painel (I1, I6, I7), computador de navegação (D19, P5). Acessível após P2. Preparação opcional; lançamento ocorre na narrativa da Fuga ou mediante confirmação do Abandono na própria cápsula.

### 9. Contenção

O som da ventilação desaparece assim que você atravessa a porta.

Uma estrutura circular ocupa o centro da sala, cercada por cabos, mecanismos de emergência e pequenos indicadores luminosos.

No interior de uma câmara de vidro rachado, alguma coisa se move lentamente.

Por um instante, você acredita reconhecer a silhueta de um corpo humano.

Então percebe que está olhando para algo inteiramente diferente.

Seu reflexo no vidro parece pequeno demais.

Você não consegue determinar a origem dessa impressão.

Os selos auxiliares continuam operacionais.

Até onde consegue perceber, aquilo ainda está preso.

**Pontos de interesse e progressão:** Câmara de vidro, selos auxiliares, estrutura de contenção e aproximação do Coro. É possível sair antes de escolher Escutar o Coro. Após iniciar, cinco etapas de diálogo bloqueiam exploração e registram D20 e D21 automaticamente. Na etapa 6, o terminal remoto permite revisar comunicações e Ecos; a confirmação encerra a partida.

Consulte [06 — Puzzles](06-puzzles.md), [07 — Registros](07-documentos.md) e [10 — Eventos](10-eventos-de-terror.md).
