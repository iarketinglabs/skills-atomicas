# Composição e legibilidade

Projete para a experiência de visualização prevista e inspecione uma prévia móvel a 360 px quando esse tamanho for útil. Título, descrição, rótulos, URLs e mini-cards podem ter legibilidade diferente; confira título e detalhe essencial separadamente. Os limites de escala abaixo são padrões de produção, não medidas de desempenho. A prévia não é teste de compreensão com usuários.

## 1. Canvas e margens

- Formatos: **1080x1350 (4:5)**, padrão; **1080x1080 (1:1)**, alternativa. Formatos horizontais (16:9) ficam menores na prévia; a lint avisa e a legibilidade precisa ser avaliada no tamanho real de exibição.
- Margem segura: 65 px (6% de 1080) em todos os lados. Nada importante fica fora dela. A auditoria de render bloqueia elementos que invadem a margem.
- Respiro entre blocos: pelo menos 24 px. Dentro de cards, 30 px de padding.

## 2. Escala tipográfica mínima

Para o arquivo de 1080 px, a regra é: **o que é essencial precisa ter pelo menos 36 px**, o que é secundário pelo menos 30 px. Em 360 px, cada 3 px vira 1 px.

| Elemento | Padrão (px) | Mínimo no arquivo (px) | Equivalente em 360 px |
|---|---|---|---|
| Capa (`cover`) | 124 | 56 | 19 |
| Título | 96 | 56 | 19 |
| Frase de efeito (`statement`) | 88 | 56 | 19 |
| Subtítulo | 46 | 36 | 12 |
| Rótulo de item | 48 | 36 | 12 |
| Texto de apoio | 38 | 36 | 12 |
| Nota, handle, legenda de imagem | 30 | 30 | 10 |
| Número de destaque (`stat`) | 240 | 36 | 12 |

Não use nenhum texto abaixo de 30 px. Se o conteúdo não cabe nesses tamanhos, o problema é o conteúdo, não o tamanho.

## 3. Hierarquia

Ordem de leitura: **título → subtítulo → itens/corpo → rodapé**. O leitor precisa entender a peça ao ler só o título e olhar a primeira cena.

- Um único ponto focal por cena. Se há dois elementos que disputam atenção, escolha um.
- Número, ícone e cor de acento guiam o olhar para o que importa. Não use cor sozinha para diferenciar categorias: acrescente rótulo ou ícone (requisito de acessibilidade).
- Caixa alta só no kicker e em rótulos curtos. Texto corrido em caixa alta é lido mais devagar.

## 4. Título e subtítulo

- Título: 2 a 10 palavras (padrão de referência: 3 a 8). Em cenas com itens, prefira até 6: títulos longos ocupam 3 linhas e roubam espaço dos itens. Promessa com verbo, número com tema, contraste ou pergunta.
- Se o título tem um número, ele tem que bater com a quantidade de itens. A lint bloqueia a divergência.
- Subtítulo: 1 linha, no máximo 12 palavras. Não repete o título. Serve para delimitar escopo, declarar método ou quantificar.
- Não use reticências no título para criar suspense. Use uma pergunta ou uma promessa.

## 5. Densidade e orçamento de texto

O orçamento é por cena, conforme o papel (ver `roles-and-layouts.md`). Regras de densidade:

- **Rótulo** de 2 a 6 palavras (máximo 10). É o que o leitor lê na varredura.
- **Texto de apoio** de 4 a 12 palavras (aviso acima de 16).
- Parágrafo corrido não cabe em GIF. Se o conteúdo precisa de parágrafo, ele vai na legenda.
- Se a cena passa do orçamento, divida em duas cenas em vez de reduzir o tamanho.

Em uma prévia de 360 px, título, número grande, rótulo curto e CTA tendem a ser mais fáceis de perceber do que descrições, links, rodapés e tabelas. Não assuma que um detalhe essencial ficou legível só porque o título está claro: confira o menor texto necessário para entender a promessa. Mova para a legenda detalhes que não sejam necessários para interpretar o visual.

## 6. Grade, itens e espaço negativo

- Até 6 cards em 2 colunas (padrão), com textos curtos. Em 1 coluna, até 3. Mais que isso: divida em duas cenas. Quem decide se a altura cabe é a auditoria do render, não o lint.
- Até 4 etapas em uma coluna, ou até 6 em duas colunas (`columns: 2`). Esses limites foram medidos no render com texto de apoio em cada etapa.
- Espaço negativo separa níveis e reduz competição entre elementos; não é uma meta de área vazia. Confira se cada bloco tem respiro e se o foco continua evidente em 360 px.
- Não encha o rodapé com informação. Ele tem handle e CTA, nada mais.

## 7. Ícones, logos e imagens

- Ícone precisa ter função: indicar categoria, ferramenta ou estado. Ícone decorativo sem relação com o conteúdo sai.
- A biblioteca `assets/icons` tem ícones genéricos e originais. Para logos de ferramentas ou marcas de terceiros, use arquivo que o usuário tem direito de usar. Não baixe logos da internet sem permissão.
- Emoji dentro do GIF depende da fonte instalada no render. Evite; use ícone do conjunto.
- Foto ou avatar: use como assinatura pequena no rodapé ou como elemento de uma cena de humor. Não use foto grande com texto por cima sem contraste garantido.
- Imagem fornecida pelo usuário precisa ser legível a 360 px no tamanho que aparece. Se o texto da imagem é pequeno, refaça a imagem.

## 8. Contraste

Pares verificados pelo lint, com a razão mínima:

| Par | Mínimo |
|---|---|
| texto principal (`ink`) sobre fundo (`bg`) e superfície (`surface`) | 7:1 |
| texto secundário (`muted`) sobre fundo e superfície | 4,5:1 |
| texto sobre acento (`accent_ink` sobre `accent`) | 4,5:1 |
| acento sobre fundo (elementos gráficos) | 3:1 |

Esses limites são **WCAG AA ou melhores**, aplicados aos tokens do tema. O render não mede o contraste do texto final sobre a imagem; por isso use somente os tokens dos temas ou tokens validados pelo lint.

## 9. Teste obrigatório em 360 px

1. Rode `qa_gif.py` e abra `qa/preview-360.png`.
2. Pergunte: dá para ler o título? Dá para entender a promessa em 3 segundos?
3. Abra `qa/contact-sheet.png` e confira se a sequência se entende sem o áudio (não há áudio, então a sequência precisa ser autoexplicativa).
4. Se algum texto essencial não se lê na prévia, aumente o tamanho ou encurte o texto. Não confie só no lint: ele não vê a composição.

## 10. Auditoria entre legenda e GIF

Leia a primeira linha da legenda junto da capa e depois confira o texto completo junto da sequência. Divergências editoriais de números, escopo e CTA entre legenda e arte são comuns na produção. Faça desta reconciliação um bloqueio antes do render:

- **Promessa:** a capa aborda a mesma pergunta, problema ou resultado da abertura? Se a legenda promete algo específico, a arte mostra ou explica esse benefício?
- **Fatos:** contagens, percentuais, períodos, nomes, ordem, categorias e escopo coincidem entre fonte, legenda, roteiro e quadros? Se há versões diferentes ou uma informação sem fonte, pare e peça confirmação.
- **Progressão:** o rehook da legenda leva ao conteúdo mostrado? A sequência do GIF não adiciona afirmação que a legenda ou a fonte não sustentam?
- **CTA e recompensa:** compare ação, destino e o que a pessoa recebe/faz. A palavra-chave precisa coincidir literalmente; nos demais casos, mantenha o pedido coerente mesmo quando a frase muda.
- **Legibilidade por nível:** marque separadamente se título, informação indispensável, detalhe de apoio e CTA passam na prévia. Se só o título passa e os detalhes são necessários para compreender a mensagem, simplifique ou transfira contexto para a legenda.

A inspeção visual é uma checagem editorial; não é evidência de atenção, compreensão, retenção ou acessibilidade medida com pessoas.

## Regras adicionais de composição (v1.2.0)

- **Título em no máximo duas linhas.** Se ele ocupa três, encurte o texto antes de reduzir a fonte abaixo do mínimo.
- **Destaque de palavra no título**: um só, com fundo na cor de destaque e canto arredondado. Use para o dado ou a palavra central da promessa.
- **CTA centralizado** na horizontal e **equidistante** na vertical entre o conteúdo principal e o rodapé. A distância acima e abaixo do botão deve ser igual.
- **Ilustração sem caixa** (um robô, uma figura recortada) fica direto sobre o fundo. A regra de cantos arredondados vale para caixas, cards, botões e fotos.
- **Tamanho de texto**: se o seu renderizador tem piso de fonte, respeite-o. Como referência de leitura no celular, 30 px ou mais é confortável; abaixo disso, registre a decisão e teste em 360 px.


## 7. Densidade e leitura por estado

Não avalie densidade apenas pelo total de caracteres do GIF. Registre texto visível em cada estado semântico, quantos elementos aparecem juntos e por quanto tempo. Texto que permanece em vários frames conta uma vez naquele estado; se some e volta, registre os dois intervalos. Caracteres descrevem volume, não qualidade, compreensão ou velocidade de leitura.

Se o título funciona a 360 px, isso não demonstra que o menor detalhe necessário também funciona. Teste separadamente as partes que carregam a explicação, as legendas de dados e qualquer texto de interface indispensável. Mova para a legenda apenas detalhes que não sejam necessários para interpretar o conteúdo visual.
