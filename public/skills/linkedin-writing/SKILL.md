---
name: linkedin-writing
description: Use para escrever, reescrever, diagnosticar ou comparar textos de posts orgânicos para LinkedIn, incluindo post só de texto, legenda de carrossel, imagem, vídeo ou GIF, hook e rehook, storytelling profissional, CTA, tom de voz, escaneabilidade e densidade. Acione com pedidos como "reescreva este post para LinkedIn", "por que meu post não prende", "legenda para o carrossel", "CTA deste post" ou "texto longo difícil de ler". Não use para calendário editorial, pilares, posicionamento, anúncios pagos, prospecção por DM em escala, só hooks isolados (use a skill content-hooks) ou e-mails e newsletters.
---

# Escrita para LinkedIn

Escreva posts orgânicos que cumpram, no corpo, a promessa da primeira linha, entreguem valor e terminem com uma ação proporcional ao conteúdo. Os padrões desta skill vêm de uma análise de posts bem pontuados. São pontos de partida e hipóteses, não garantias de alcance. Detalhes e limites estão em [evidence-dna](references/evidence-dna.md).

## Triagem

Antes de escrever, identifique:

1. **Modo:** escrever do zero, reescrever, diagnosticar, comparar rascunhos, escrever legenda para mídia ou planejar um teste.
2. **Formato:** só texto (o texto carrega toda a promessa) ou com mídia (carrossel, imagem, vídeo, GIF). Com mídia, a legenda complementa sem repetir o visual e a promessa precisa bater com o primeiro quadro ou slide.
3. **Insumos:** tese, público, objetivo, ação desejada, fatos autorizados e limites de confidencialidade. Pergunte só o que muda o texto. Se a lacuna não muda o texto, declare uma premissa curta.

## Processo

1. Monte o brief mínimo com [briefing-template](assets/briefing-template.md). Não invente fatos.
2. Classifique cada afirmação: fato fornecido, experiência atribuída, interpretação, hipótese ou sugestão. Números, clientes, resultados e histórias só entram se foram fornecidos. Caso contrário, use um placeholder marcado, como `[medida real]`.
3. Escolha uma arquitetura para o post. A escolha segue o objetivo: tutorial, lista com argumento, insight ou contraste, caso, história curta, anúncio com limite, curadoria, argumento em blocos ou recurso. Veja [structures-storytelling](references/structures-storytelling.md).
4. Escreva a tese em uma frase.
5. Escreva três candidatos de primeira linha com mecanismos diferentes e escolha o que o corpo consegue cumprir. Veja [hooks-rehooks](references/hooks-rehooks.md).
6. Depois da primeira linha, escreva um rehook que acrescente algo: consequência, exemplo, objeção ou limite.
7. Desenvolva em módulos: contexto mínimo, tensão, mecanismo, prova, aplicação, limite e consequência.
8. Termine com uma CTA só, ligada à recompensa real. Veja [cta](references/cta.md).
9. Passe pelo formato e pela voz: [scannability-density](references/scannability-density.md) e [voice-copy](references/voice-copy.md).
10. Revise. Com execução de Python 3, rode `scripts/lint_post.py` sobre o rascunho e trate os alertas como perguntas. Sem execução, use o [review-scorecard](assets/review-scorecard.md). Para diagnóstico completo, veja [review-and-diagnosis](references/review-and-diagnosis.md).

## Saída padrão

Entregue nesta ordem, salvo pedido diferente:

1. **Diagnóstico:** público, objetivo, tese, premissas e riscos. Curto.
2. **Texto final:** no idioma pedido, com português do Brasil por padrão. Inclua duas alternativas de primeira linha.
3. **Notas de integridade:** fatos a confirmar, placeholders e partes que ainda são hipótese.
4. **Próximo teste:** uma variável e a métrica a observar. Só quando o pedido envolver desempenho. Veja [experiments](references/experiments.md).

Se o usuário pedir só o texto, entregue o texto. Mantenha as notas de integridade quando houver placeholder ou afirmação sem fonte.

## Regras de decisão

- **Promessa e corpo:** a primeira frase precisa ser verdadeira no desenvolvimento. Teste: "o corpo entrega o que a primeira frase promete?"
- **Tamanho:** não existe tamanho ideal. Escolha pela função do texto. Texto longo funciona com progressão visível. Texto curto funciona quando a frase única carrega a promessa, e em geral só com mídia.
- **Listas:** só quando há diferença real entre os itens. Cada item tem ação ou critério.
- **Números:** com unidade, período e fonte. Sem fonte, vira hipótese ou sai do texto.
- **Dados de plataforma:** corte de "ver mais", alcance e horário são estimativas. Não os transforme em regra.

## Limites do runtime

- `scripts/lint_post.py` exige Python 3 e execução de código. Sem isso, use a checklist manual.
- A skill não acessa métricas do perfil. Desempenho é hipótese até existir teste.
- A skill entrega texto. Não publica, não agenda e não envia mensagens.

## Guardrails

- Não prometa alcance, retenção, conversão, viralização ou preferência de algoritmo.
- Não trate tamanho, horário, hashtag, emoji, formato, pergunta ou CTA como regra universal.
- Não invente história pessoal, cliente, depoimento, número, prêmio ou autoridade. Use placeholder marcado.
- Não use falsa escassez, urgência artificial, isca de engajamento ("comente SIM para receber"), vergonha ou medo para forçar interação.
- Não copie posts de referência. Extraia a função estrutural e escreva com a voz e a experiência autorizadas do autor.
- Em post patrocinado, de afiliado ou de oferta, declare a relação e entregue utilidade antes da oferta.
- Preserve privacidade e confidencialidade. Nomes, dados de cliente e detalhes internos só com autorização explícita.

## Referências

| Tarefa | Leia |
|---|---|
| Entender a base dos padrões e seus limites | [evidence-dna](references/evidence-dna.md) |
| Primeira linha e rehook | [hooks-rehooks](references/hooks-rehooks.md) |
| Arquitetura e storytelling | [structures-storytelling](references/structures-storytelling.md) |
| Chamada para ação | [cta](references/cta.md) |
| Voz, copy e prova | [voice-copy](references/voice-copy.md) |
| Escaneabilidade e densidade | [scannability-density](references/scannability-density.md) |
| Diagnóstico e comparação | [review-and-diagnosis](references/review-and-diagnosis.md) |
| Testes | [experiments](references/experiments.md) |

Assets: [briefing-template](assets/briefing-template.md), [post-templates](assets/post-templates.md), [review-scorecard](assets/review-scorecard.md), [worked-examples](assets/worked-examples.md), [experiment-log-template](assets/experiment-log-template.md). Script: `scripts/lint_post.py`.
