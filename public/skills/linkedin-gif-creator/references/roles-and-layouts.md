# Papéis e layouts

Escolha o papel antes de desenhar a cena. O papel define o orçamento de texto (`meta.role` no roteiro) e os tipos de cena que cabem.

## 1. Os quatro papéis

| Papel (`meta.role`) | Quando usar | Orçamento de palavras por cena (aviso acima, erro acima de 1,5x) | Cenas típicas |
|---|---|---|---|
| `framework` | Processo, método, etapas, modelo conceitual | 90 | cover → steps → (opcional) compare |
| `lista` | Lista curada, checklist, erros comuns, recursos | 110 | cover → cards ou steps |
| `demo` | Resultado, indicador, comparação de números | 70 | cover → stat ou compare |
| `declaracao` | Frase de efeito, opinião, humor, convite | 30 | cover → statement |

Quando o conteúdo cabe em mais de um papel, escolha pela **promessa do título**:

- "Como fazer X em N passos" → `framework`.
- "N erros/recursos/formas de X" → `lista`.
- "X mudou de Y para Z" ou "um número que importa" → `demo`.
- "Pare de fazer X" ou uma opinião curta → `declaracao`.

## 2. Layouts por tipo de cena

### `cover` (capa)
- Título grande (padrão 124 px), kicker opcional, subtítulo opcional.
- Primeiro quadro da peça. Precisa dizer a promessa sozinho, sem ler a legenda.
- Ocupa o centro vertical; o rodapé fica fixo.

### `steps` (etapas numeradas)
- Uma coluna de 2 a 4 etapas, ou duas colunas de até 6 (`columns: 2`). Mais que isso estoura a altura: divida em duas cenas.
- Cada etapa: badge com número, rótulo curto e texto de apoio opcional.
- Com `focus: true` (padrão), a etapa ativa ganha borda de destaque e as anteriores escurecem. Use quando o destaque ajuda a acompanhar a sequência; é uma escolha de layout, não uma regra associada a score.
- Use para qualquer sequência com ordem.

### `cards` (cards em grade)
- Grade de 2 colunas (padrão) com até 6 cards. O limite vale para textos curtos: rótulo de até 3 palavras e texto de até 8. Com textos mais longos, use 4 cards ou encurte.
- Em 1 coluna, até 3 cards.
- O lint não mede quebra de linha. A auditoria do render mede. Se ela acusar transbordo, encurte o texto antes de mexer em outra coisa.
- Cada card pode ter um ícone de `assets/icons`.
- Revelação em ordem, sem destaque. Use para itens que não têm sequência, como erros comuns ou recursos.

### `compare` (comparação de duas colunas)
- Duas colunas com título e até 6 linhas cada. A coluna da direita recebe o acento, por convenção de leitura: a versão "depois" ou a recomendada.
- Use para antes/depois, duas opções, "sem método" x "com método".

### `stat` (número de destaque)
- Número grande (padrão 240 px) com rótulo e nota opcional.
- Use quando um único número carrega a mensagem. Não use para números que precisam de contexto: esse contexto vai na legenda ou numa cena anterior.
- A nota serve para marcar dado fictício ou fonte curta. Não invente dados.

### `statement` (frase de efeito)
- Uma frase, em 88 px, centralizada no corpo.
- Para humor, opinião ou convite. Sem lista, sem número.

### `image` (imagem fornecida pelo usuário)
- Mostra uma imagem local (PNG, JPG, SVG ou WebP que o navegador abra), ajustada ao corpo.
- Use para diagrama, captura recortada ou gráfico já pronto. O texto da imagem precisa ser legível a 360 px: se não for, refaça o original com texto maior.
- Não use captura de tela inteira de desktop. Recorte o elemento que importa.

## 3. Modo referência

Quando o conteúdo tem mais itens do que cabe em leitura rápida (ex.: 10 ferramentas), divida em duas ou três cenas de até 6 itens, com o título indicando a parte ("Ferramentas 1 de 2"). Declare `meta.reference: true`.

- O `reference` não aumenta o limite de itens por cena: o canvas comporta 4 etapas em uma coluna ou 6 em duas. Esse limite foi medido no render.
- A peça vira **referência**: o usuário salva e consulta. A legenda deve dizer isso ("salve para consultar").
- O título continua legível e com o número igual à contagem da cena.
- Detalhes podem ter hierarquia secundária, mas a informação necessária para compreender ou consultar a peça precisa continuar legível na experiência prevista. Se exigir zoom, simplifique ou complemente na legenda; nenhum texto pode ter menos de 30 px no arquivo final.

Não declare modo referência para esconder texto que deveria ser legível.

## 4. Sequência típica de uma peça

1. Capa com a promessa (1 a 2 s).
2. Cena de conteúdo com revelação (5 a 10 s).
3. Cena final com o conteúdo completo e o CTA (2,5 s ou mais), que vira o quadro de reinício.

Peças de 2 cenas são um ponto de partida compacto. Mais de 4 cenas aumentam o trabalho de leitura e merecem revisão; a lint avisa acima de 7. Esse limite é operacional, não uma conclusão de retenção do benchmark.

## 5. Erros de layout a evitar

- Título com mais de 10 palavras. Encurte a promessa; o detalhe vai no subtítulo.
- Número no título que não bate com a contagem de itens. É erro de lint: corrija o título ou os itens.
- Mais de um papel no mesmo GIF (ex.: lista e número de destaque juntos). Separe em peças diferentes.
- Cena de comparação com linhas longas: cada linha deve caber em 1 ou 2 linhas.

## Escolha da forma visual

Pergunte o que a pessoa precisa ver ou compreender. Escolha uma estrutura que mostre essa relação: sequência, comparação, lista, diagrama, gráfico, interface, declaração, humor ou metáfora. O papel da cena organiza a informação; não é necessário inventar um framework visual diferente para cada bloco.

- Reutilize a mesma estrutura quando ela tornar itens semelhantes mais fáceis de comparar ou acompanhar.
- Introduza uma forma nova quando o tipo de informação mudar e a nova forma ajudar a compreendê-la.
- Escolha rótulos e números com base no conteúdo e na fonte; evite métricas decorativas sem significado.
- Os padrões desta referência são convenções de produção. Valide o resultado no render e na prévia móvel; não os apresente como causa comprovada de atenção ou desempenho.
