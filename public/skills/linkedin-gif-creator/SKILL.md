---
name: linkedin-gif-creator
description: "Cria GIFs animados para posts de LinkedIn (1080x1350 ou 1080x1080) a partir de um roteiro JSON com capa, etapas em destaque, cards, comparação, número de destaque ou frase de efeito, CTA, legenda e alt text. Use quando o usuário pedir GIF, post animado, infográfico em movimento ou animação para LinkedIn, ou quiser transformar um processo, lista, comparação ou resultado em GIF; também para revisar uma peça existente junto da legenda, incluindo legibilidade em celular, consistência de números, promessa, escopo e CTA. Triggers: linkedin gif, gif para linkedin, post animado linkedin, animated gif linkedin post, linkedin animation, make a gif for linkedin. Não use para vídeo MP4, carrossel PDF estático, imagem única sem animação, texto de post sem visual ou calendário editorial."
---

# GIFs para posts de LinkedIn

Cria GIF de post com composição legível em celular, movimento com função e mensagem coerente entre legenda e arte. A skill não tem marca embutida: a identidade vem do roteiro e dos tokens de tema.

Os estudos de outras plataformas e as práticas de produção servem para formular escolhas e hipóteses, não para prometer atenção, compreensão ou desempenho. Antes de finalizar, confira a fidelidade factual do par fonte-legenda-GIF e examine separadamente título e detalhes indispensáveis na prévia móvel.

Quando explicar uma escolha com base em evidência, leia `references/evidence-base.md` e rotule com clareza estudo adjacente, prática de produção e hipótese. Uma métrica de engajamento, como reações por seguidor, não é medida de atenção, retenção ou legibilidade.

Execute os comandos a partir da pasta raiz desta skill (`linkedin-gif-creator/`). Antes de qualquer decisão de layout, leia as referências da etapa correspondente.

## Quando usar

- Pedido de GIF, post animado ou infográfico em movimento para LinkedIn.
- Transformar processo, lista, comparação, número ou frase em peça animada.
- Revisar um GIF existente: legibilidade a 360 px, CTA, densidade, loop.

Não use para vídeo, carrossel estático em PDF, imagem única sem animação ou escrita de texto de post sem visual (para isso, use uma skill de escrita).

## 1. Diagnosticar o ambiente

Descubra o tier antes de prometer entrega:

```text
python --version
python scripts/render_gif.py --check
```

- `--check` com saída `navegador: ok`: **tier A**, render completo.
- Python presente, mas sem Pillow ou navegador: **tier B**, só lint e roteiro. Entregue o JSON validado e as instruções de render.
- Sem Python: **tier C**, storyboard e checklist manual.

Se o tier não permite render, diga isso na primeira resposta. Não diga que o GIF foi gerado. Detalhes em `references/runtime-and-limits.md`.

## 2. Intake

Use `assets/templates/brief-template.md`. Pergunte só o que muda a arquitetura da peça:

- promessa e ação esperada do leitor;
- conteúdo-fonte (texto, lista, dados, processo);
- papel (framework, lista, demo ou declaração), se não estiver claro pelo pedido;
- tipo de CTA e palavra-chave, se houver;
- identidade: cores, fontes e handle, se existirem;
- legenda já escrita, se existir.

Não pergunte o que tem padrão: formato 4:5, duração de 6 a 15 s, tema neutro `ink`, sem logos. Declare cada suposição na entrega.

## 3. Escolher papel e layout

Leia `references/roles-and-layouts.md`. Escolha o papel pela promessa do título:

- "Como fazer X em N passos" → `framework` (cena `steps`).
- "N erros, recursos ou formas" → `lista` (cena `cards`, até 6 itens).
- "X mudou de Y para Z" ou um número que importa → `demo` (`compare` ou `stat`).
- Opinião ou frase de efeito → `declaracao` (`statement`).

Decida também se é **leitura rápida** ou **referência** (`meta.reference`). Referência é para conteúdo que a pessoa vai salvar.

## 4. Promessa e título

Leia `references/composition-and-legibility.md`, seções 3 a 5.

- Título com 2 a 10 palavras, promessa com verbo ou número.
- Se o título tem número, ele é igual à quantidade de itens. A lint bloqueia a divergência.
- Subtítulo opcional, até 12 palavras, sem repetir o título.
- Se a legenda cita contagens, nomes, períodos ou escopo, compare com a fonte e com o roteiro; a lint não faz essa reconciliação completa.

## 5. Roteiro cena a cena

1. Monte o storyboard com `assets/templates/storyboard-template.md`: uma linha por cena, com função e palavras visíveis.
2. Escreva o JSON conforme `references/spec-schema.md`. Parta do exemplo mais próximo em `assets/examples/` (`steps`, `cards`, `compare`, `stat`, `statement`, `image-demo`) e edite. Remova `_note`.
3. Primeira cena = capa com a promessa. Última cena = conteúdo completo e CTA.

Mantenha o orçamento de palavras por cena (framework 90, lista 110, demo 70, declaração 30). Se passar, divida a cena em duas.

## 6. Marca

Leia `references/design-tokens.md`.

- Se o usuário forneceu cores, fontes ou manual de marca: use `brand.tokens` e `brand.fonts`. Confirme o contraste pelo lint.
- Se não forneceu: use um tema pronto (`ink`, `paper`, `signal`, `editorial`, `contrast`, `mono`) e diga que é neutro.
- Nunca invente cor de marca. Se a cor da marca não tem contraste suficiente, proponha uma variação e explique.

## 7. Movimento e tempo

Leia `references/motion-and-timing.md`.

- Cada animação tem uma função: revelar em ordem, destacar, comparar, quantificar ou demonstrar. Animação ornamental sai.
- Duração total entre 6 e 15 s. A última cena fica parada pelo menos 2,5 s.
- Use `focus: true` em `steps` quando a sequência precisa de destaque.

## 8. CTA e legenda

Leia `references/cta-and-caption-pairing.md`.

- Uma ação principal por GIF, por padrão: `keyword` (comente X), `follow`, `save`, `link` ou `none`.
- Ação, destino e recompensa devem ser coerentes na legenda e no GIF. Se o CTA é `keyword`, a mesma palavra e o mesmo verbo aparecem na legenda.
- Escreva a legenda em `legenda.txt` quando ela já existir ou quando o usuário pedir.
- O GIF resume e mostra; a legenda explica e dá contexto. Não repita o texto inteiro nos dois.

## 9. Lint

```text
python scripts/lint_spec.py roteiro.json --caption legenda.txt
```

Corrija todo erro. Leia cada aviso e decida. Avisos não são aprovação. O lint não vê o layout: a checagem visual vem no passo 11.

## 10. Render

```text
python scripts/render_gif.py roteiro.json --out <pasta-de-saida>
```

Saídas: `<nome>.gif`, `report.json`, `alt-text.txt`.

- Código 2: erro de lint. Corrija.
- Código 3: ambiente sem navegador ou Pillow. Volte ao passo 1.
- Código 4: auditoria de layout (fonte pequena, transbordo, margem). Corrija o roteiro e renderize de novo. Não entregue.
- Código 5: GIF acima de 5 MB ou quadros demais. Aumente `frame_ms` para 150 ou 200, encurte esperas ou reduza cenas.

## 11. QA visual

```text
python scripts/qa_gif.py <pasta-de-saida>/<nome>.gif
```

Abra `qa/preview-360.png` e `qa/contact-sheet.png` com a ferramenta de leitura de imagem. Aplique a rubrica de `references/qa-rubric.md` e a auditoria entre legenda e GIF de `references/composition-and-legibility.md`. Verifique título e informação indispensável separadamente: título legível não basta quando os detalhes são necessários para entender a ideia.

- Critérios 1, 5, 9, 10 e 11 reprovados bloqueiam a entrega. Divergência factual sem fonte que a reconcilie também bloqueia; peça confirmação ou corrija a peça antes de renderizar.
- Ajuste e renderize de novo. No máximo três ciclos de correção; se ainda falhar, entregue o que está bom e liste o que bloqueia.

Para publicação, o último passo é um teste de upload em rascunho do LinkedIn, para confirmar o comportamento do GIF no dispositivo.

## 12. Entrega

Responda ao usuário com:

- caminho do GIF, duração, número de quadros e tamanho;
- alt text revisado;
- legenda sugerida, se pedida, com a palavra-chave do CTA;
- CTA escolhido e onde aparece;
- suposições declaradas (tema, tamanho, papel);
- o que **não** foi verificado: autoplay e loop em posts orgânicos do LinkedIn, e fontes da marca no render, se não estiverem instaladas;
- próximo passo: testar o upload em rascunho.

Não publique no LinkedIn: a skill não acessa a conta do usuário.

## Regras de composição (resumo)

- Canvas 1080x1350 (4:5) ou 1080x1080. Margem segura de 65 px.
- Texto essencial com pelo menos 36 px no arquivo; secundário com pelo menos 30 px; nada menor.
- Título com 2 a 10 palavras, no topo; número no título = número de itens. Números, nomes, escopo e promessa da legenda também precisam corresponder à fonte e à arte.
- Até 4 etapas em uma coluna (ou 6 em duas); até 6 cards em duas colunas, com textos curtos. Lista maior vira duas cenas.
- O lint não mede quebra de linha; a auditoria do render mede. Transbordo se resolve encurtando texto, não reduzindo fonte.
- Rótulo de 2 a 6 palavras; texto de apoio de 4 a 12 palavras.
- Contraste de texto principal de 7:1 e de texto secundário de 4,5:1, pelos tokens do tema.
- Cores chapadas, sem gradiente, sem textura, sem emoji.
- Um ponto focal por cena; espaço negativo é parte do design.

Detalhes e evidências em `references/evidence-base.md`.

## Guardrails

- Não invente números, resultados, depoimentos, logos, pessoas ou fontes. Dado fictício sempre marcado como tal.
- Não prometa engajamento, alcance ou atenção. Taxas de engajamento por seguidor não medem atenção.
- Não afirme que o GIF se repete ou toca sozinho no LinkedIn sem teste.
- Logos e marcas de terceiros só com permissão do usuário.
- Não coloque tokens, senhas ou dados pessoais no roteiro.
- Não grave saídas dentro da pasta da skill: use `--out` apontando para fora.
- Se a peça não cabe nas regras (texto demais, ideia demais), recomende dividir em duas ou mais peças antes de renderizar.

## Referências

- `references/evidence-base.md`: padrões observados, pesquisa adjacente, hipóteses e limites.
- `references/roles-and-layouts.md`: papéis, layouts por cena, modo referência.
- `references/composition-and-legibility.md`: escala, hierarquia, densidade, ícones, contraste, teste em 360 px.
- `references/motion-and-timing.md`: funções do movimento, tempos padrão, loop, peso do arquivo.
- `references/design-tokens.md`: tokens, temas, derivação de marca, consistência em série.
- `references/cta-and-caption-pairing.md`: tipos de CTA, par GIF e legenda, alt text.
- `references/content-and-didactics.md`: valor, progressão, prova, fidelidade, direitos.
- `references/qa-rubric.md`: lint, render, QA do arquivo, rubrica visual e plano de teste A/B.
- `references/spec-schema.md`: esquema completo do roteiro JSON.
- `references/runtime-and-limits.md`: tiers, instalação, comandos, limites e o que não foi confirmado.
- `assets/templates/`: briefing, storyboard e relatório de QA.
- `assets/examples/`: seis roteiros sintéticos para copiar.
- `evals/evals.json`, `evals/trigger-queries.json`: casos de teste da skill.

## Auditoria antes de responder

- O tier de execução foi declarado.
- O papel e o tipo de valor (leitura rápida ou referência) foram escolhidos.
- O lint passou sem erros e os avisos foram lidos.
- O render passou sem problemas de layout (código 0).
- A prévia de 360 px foi vista e a rubrica foi aplicada.
- A ação principal, o destino e a recompensa do CTA são coerentes entre GIF e legenda (palavra e verbo coincidem quando o CTA é `keyword`).
- Contagens, nomes, escopo, promessa e CTA foram comparados entre fonte, legenda e quadros; diferenças não resolvidas foram encaminhadas antes do render.
- Evidência foi tratada como estudo adjacente, prática de produção, observação própria ou hipótese; engajamento não foi chamado de atenção.
- Suposições e limites não verificados estão na entrega.
- Cada bloco tem um framework diferente, escolhido pela pergunta que o bloco responde (`references/roles-and-layouts.md`).
- Movimento: taxa de 10 quadros por segundo, ciclos que fecham e nenhum salto no reinício (`references/motion-and-timing.md`, critérios M1 a M5 em `references/qa-rubric.md`).
- O texto dos blocos serve a qualquer leitor, sem regras específicas de uma marca (`references/content-and-didactics.md`).
