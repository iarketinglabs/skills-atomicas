---
name: linkedin-gif-creator
description: "Cria, revisa e analisa visualmente GIFs para LinkedIn. Use para transformar conteúdo em animação, examinar todos os frames, avaliar texto visível por estado, contar caracteres na arte, verificar legibilidade móvel, identidade visual, CTA, didática, escaneabilidade e loop. A identidade é fornecida pelo usuário ou escolhida de forma neutra. Não use para vídeo MP4, carrossel estático ou copy sem peça visual."
---

# GIFs para LinkedIn

Cria e revisa GIFs com estrutura adequada ao conteúdo, legibilidade na experiência de visualização prevista e movimento com função. A skill não tem marca embutida: use os elementos de identidade autorizados pelo usuário ou declare um tema neutro configurável.

As observações visuais de uma amostra descrevem aquelas peças. Elas não provam que um recurso causou atenção, compreensão, retenção ou desempenho. Separe evidência publicada, observação própria, prática de produção e hipótese. Uma taxa de engajamento não é, por si só, uma medida de atenção.

Execute os comandos na raiz desta skill (`linkedin-gif-creator/`). Leia a referência da etapa antes de decidir formato ou composição. O pacote renderiza cenas de texto e imagem dentro do seu esquema; para outros formatos, produza storyboard e indique a ferramenta adequada, sem forçar o conteúdo ao renderizador.

## Quando usar

- Criar ou adaptar um GIF, infográfico em movimento ou post animado para LinkedIn.
- Revisar visualmente um GIF existente, inclusive todos os frames e os estados textuais.
- Avaliar título, subtítulo, organização, densidade, ícones/logos, estrutura visual, animação, CTA, tema, conteúdo, valor, didática, escaneabilidade, legibilidade móvel, identidade e espaço negativo.
- Contar caracteres do texto que aparece dentro do GIF por estado, sem somar cada repetição de um mesmo estado.

Não use para vídeo sem entrega em GIF, carrossel estático, imagem única sem animação ou escrita de legenda sem peça visual.

## 1. Diagnosticar o ambiente

```text
python --version
python scripts/render_gif.py --check
```

- `navegador: ok`: tier A, render completo.
- Python presente, mas sem Pillow ou navegador: tier B, roteiro e lint; não diga que o GIF foi produzido.
- Sem Python: tier C, storyboard e checklist manual.

Declare o tier antes de prometer render. Consulte `references/runtime-and-limits.md`.

## 2. Intake

Use `assets/templates/brief-template.md`. Pergunte apenas o que altera a estrutura, a fidelidade factual ou o uso:

- ideia e público para quem a peça deve fazer sentido;
- fonte dos fatos, nomes, números e exemplos; diferencie dado, observação, interpretação e hipótese;
- função principal: explicar, demonstrar, comparar, orientar, expressar ou entreter;
- identidade visual e ativos que o usuário forneceu ou autorizou, se houver;
- ação esperada, se houver; CTA é opcional;
- legenda existente, apenas quando a revisão inclui a legenda.

Em pedido **visual-only**, exclua a legenda do material analisado e da contagem. Não peça caption como condição para avaliar o GIF.

## 3. Escolher papel e estrutura

Leia `references/roles-and-layouts.md`. Escolha a forma visual de acordo com o conteúdo: sequência, lista, comparação, dado, interface, declaração, humor, metáfora, gráfico ou outra forma que torne a relação mais clara. Registre a pergunta que a composição responde.

A mesma estrutura pode se repetir quando organiza ideias semelhantes. Variedade de framework por si só não é meta de qualidade. O renderer incluído cobre cenas de capa, etapas, cards, comparação, dado, declaração e imagem.

Decida se a peça é leitura rápida ou referência consultável. Use `meta.reference` quando isso ajudar a declarar o papel editorial; não é justificativa para reduzir informação essencial a texto ilegível.

## 4. Promessa, título e conteúdo

Leia `references/composition-and-legibility.md` e `references/content-and-didactics.md`.

- Dê à primeira cena tema e orientação suficientes sem depender da legenda.
- Alinhe título, subtítulo, conteúdo e fechamento.
- Se o título promete uma quantidade, confira-a com a fonte e com os itens mostrados. Peça confirmação quando a fonte não resolver uma divergência.
- Preserve os fatos e o escopo. Não invente métricas, resultados, depoimentos, pessoas, fontes ou marcas.
- Planeje o menor detalhe necessário para entender a ideia. Se ele não couber com legibilidade, simplifique, divida a peça ou use a legenda para contexto que não precisa estar dentro da imagem.

## 5. Roteiro e render

1. Monte um storyboard com `assets/templates/storyboard-template.md`.
2. Escreva o JSON conforme `references/spec-schema.md`, partindo do exemplo aplicável em `assets/examples/`. Remova campos de anotação `_note` antes de entregar.
3. Se a peça não tiver CTA, use `cta.kind: "none"`. Ações ou botões dentro de uma interface demonstrada são conteúdo da UI, não CTA dirigida ao público.
4. Rode lint e render:

```text
python scripts/lint_spec.py roteiro.json [--caption legenda.txt]
python scripts/render_gif.py roteiro.json --out <pasta-de-saida>
```

A legenda só entra no lint se sua coerência com a peça fizer parte do pedido. Use uma pasta de saída fora da skill. Corrija erros do lint e leia cada aviso.

## 6. Identidade visual

Leia `references/design-tokens.md`.

- Quando o usuário fornece tokens, fontes, logo, fotografia, textura ou manual, aplique apenas os itens autorizados e verifique legibilidade e contraste.
- Sem identidade fornecida, declare o tema neutro configurável escolhido. A paleta neutra é um ponto de partida, não uma marca presumida.
- Assinatura, handle, logo, rodapé, textura, ícones e CTA são opcionais. Não crie nomes, logos ou ativos por inferência.
- Em séries, repita elementos quando isso ajudar a reconhecer a série e preservar a hierarquia.

## 7. Movimento, tempo e loop

Leia `references/motion-and-timing.md`.

- Registre o papel do movimento: revelar conteúdo, demonstrar operação, navegar por uma superfície, comparar estados, quantificar ou expressar tom.
- Um realce pode orientar a leitura; por si só, não explica uma relação que a composição não mostra.
- Não use animação ornamental que concorra com informação essencial sem uma razão comunicativa.
- Duração, pausa final, dimensões, limite de arquivo e taxa de quadros do renderer são parâmetros de produção. Trate-os como padrões locais, não como garantias da plataforma ou resultado comprovado.
- Revise a transição de reinício e indique se o loop foi verificado no arquivo ou no LinkedIn.

## 8. CTA e legenda

Leia `references/cta-and-caption-pairing.md`.

- Escolha uma ação principal se o usuário quiser uma CTA; deixe `none` quando não houver ação adequada.
- Diferencie CTA do post de controles, rótulos e botões que pertencem à interface demonstrada.
- Quando a legenda fizer parte do pedido, confira ação, destino, recompensa, números e escopo entre fonte, GIF e legenda.
- Não presuma que uma CTA específica converte melhor nem que todo GIF precisa pedir uma ação.

## 9. QA do arquivo e revisão de todos os frames

```text
python scripts/qa_gif.py <pasta-de-saida>/<nome>.gif
```

Abra a prévia inicial e a final a 360 px e **todas** as folhas de contato paginadas. Cada folha cobre frames consecutivos; confira a cobertura no `qa-report.json`. Percorra a sequência toda em ordem, inclusive transições e reinício. Não substitua a inspeção completa por alguns frames amostrados.

Aplique `references/qa-rubric.md` e registre observação e interpretação separadamente. Inspecione cada aspecto solicitado, incluindo:

- títulos e subtítulos, alinhamento, hierarquia e promessa;
- organização, densidade de texto e caracteres visíveis por estado;
- ícones, logos, framework, informação de valor e didática;
- função e ritmo da animação, CTA versus controles da UI;
- tema, cores, textura, tipografia, identidade, espaço negativo e escaneabilidade;
- título e menor detalhe indispensável separadamente na prévia móvel;
- legibilidade, estado final e ponto de reinício.

### Contagem de caracteres

Leia `references/visual-analysis-and-text-count.md`.

- Em GIF renderizado a partir do spec, `report.json` registra os estados textuais da camada HTML e conta pontos de código Unicode do texto fornecido ao renderer, normalizando espaços repetidos e incluindo espaços e pontuação. Texto com opacidade efetiva acima de 1% entra na contagem durante fades; isso mede presença, não legibilidade.
- O relatório agrupa texto persistente por estado e registra intervalos de tempo. Campos dinâmicos são descritos à parte quando aplicável.
- Texto dentro de screenshot, imagem, vídeo ou desenho incorporado não está no DOM e não entra na contagem automática. Use OCR como estimativa, confira frame por frame e registre confiança.
- Para GIF existente, use OCR como rascunho e confira cada estado. Não conte o mesmo texto em cada frame em que ele permanece visível.
- Separe texto editorial da peça e texto incidental da UI quando for possível; declare o escopo da soma. Não inclua legenda de post em modo visual-only.

## 10. Entrega

Use `assets/templates/qa-report-template.md` e responda com:

- caminho e estado do GIF;
- dimensão, duração, quadros e tamanho medidos;
- estrutura visual e função do movimento;
- tabela de texto por estado: tempo, texto ou resumo, caracteres e método/confiança;
- totais separados para texto editorial e texto incidental da UI, quando possível;
- observações de hierarquia, conteúdo/valor, densidade, didática, CTA, identidade, escaneabilidade, espaço negativo e legibilidade móvel;
- fonte, hipótese e limites que mudem a interpretação;
- o que não foi verificado no feed ou com participantes.

A skill não publica no LinkedIn. Uma prévia móvel é inspeção visual, não teste com usuários. Não diga que uma peça prende atenção, ensina ou converte com base apenas na aparência ou em uma métrica de engajamento.

## Guardrails

- Não invente fatos, resultados, fontes, logos, pessoas ou depoimentos.
- Não trate engajamento como atenção, compreensão ou retenção.
- Não atribua causa ou desempenho a padrões visuais observados numa amostra selecionada.
- Não afirme autoplay, loop ou legibilidade em dispositivo específico sem a verificação correspondente.
- Respeite permissões de uso de marcas, pessoas, imagens e fontes.
- Não inclua credenciais ou dados pessoais no roteiro.
- Não grave saídas dentro da pasta da skill.

## Referências

- `references/roles-and-layouts.md`: papéis e escolha de estruturas sem variedade formal obrigatória.
- `references/composition-and-legibility.md`: hierarquia, densidade e leitura em prévia móvel.
- `references/visual-analysis-and-text-count.md`: inspeção frame a frame e caracteres por estado.
- `references/motion-and-timing.md`: função, ritmo e loop.
- `references/design-tokens.md`: temas e identidade configurável.
- `references/cta-and-caption-pairing.md`: CTA opcional, UI e legenda.
- `references/content-and-didactics.md`: valor, clareza, prova e escopo.
- `references/qa-rubric.md`: lint, render e rubrica visual.
- `references/spec-schema.md`: esquema do roteiro.
- `references/evidence-base.md`: classes de evidência e limites.
- `references/runtime-and-limits.md`: ambiente, limites e comandos.
- `assets/templates/`: briefing, storyboard, rubrica visual e relatório de QA.
- `assets/examples/`: roteiros sintéticos para adaptar.
- `evals/`: casos de teste e consultas de gatilho.
