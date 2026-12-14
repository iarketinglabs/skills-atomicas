---
name: visualizacao-e-storytelling-de-dados
description: "Escolhe, desenha, revisa e narra gráficos, dashboards e infográficos a partir de dados, com integridade, incerteza, acessibilidade e controle de saídas de IA. Use quando o usuário pedir para decidir se um dado vira frase, tabela ou gráfico; criar ou revisar um gráfico, painel ou infográfico; transformar resultados numéricos em narrativa visual; auditar eixos, cor, rótulos, incerteza ou acessibilidade de uma visualização; ou revisar antes de publicar um gráfico, legenda ou texto alternativo gerado por IA. Triggers: gráfico, dashboard, painel de indicadores, visualização de dados, storytelling com dados, data storytelling, qual gráfico usar, eixo truncado, paleta acessível, texto alternativo de gráfico, alucinação em gráfico. Não use para identidade visual sem dados, extração de tabelas de PDF, cálculo estatístico sem entrega visual, nem apresentações sem gráficos de dados."
---

# Visualização e storytelling de dados

Esta skill conduz uma visualização de dados do pedido à entrega auditada. Ela decide a forma (frase, número, tabela, gráfico ou nenhuma visualização), especifica a codificação, escreve a narrativa e verifica integridade, incerteza, acessibilidade e proveniência. Quando a IA participa da produção, aplica controles adicionais.

## Entradas e saídas

Entradas mínimas: a decisão ou pergunta que o público precisa responder, a audiência, os dados (ou a descrição deles: fonte, período, unidade, tamanho da amostra, exclusões) e o formato de entrega.

Se faltar a decisão, pergunte uma vez. Não invente dados, períodos, fontes nem valores para preencher rótulos.

Saídas: a forma recomendada com a justificativa; a especificação (dados, tipo de marca e codificações, ou código de renderização); o título de conclusão e as anotações; o texto alternativo em duas partes; a nota de proveniência; e a auditoria com pendências e limites.

## Fluxo de trabalho

1. **Briefing.** Preencha `assets/briefing-visualizacao.template.md` com o que faltar e confirme a decisão que a visualização sustenta.
2. **Forma.** Escolha entre frase, número, tabela, gráfico ou nenhuma visualização com `references/02-escolha-de-visualizacao.md`. Se a resposta for "nenhuma", pare e explique o motivo.
3. **Conclusão.** Escreva a frase de conclusão antes de escolher cores e marcas. Se não houver conclusão clara, a peça é exploração; diga isso ao usuário.
4. **Codificação.** Coloque a grandeza principal num canal de posição e use agrupamentos para dizer ao leitor o que comparar. Base: `references/01-fundamentos-perceptuais.md`.
5. **Integridade e incerteza.** Aplique `references/04-integridade-e-incerteza.md`: barras partem de zero, normalização por taxa quando os grupos têm tamanhos diferentes, n e intervalos visíveis, sem eixo y duplo, exclusões declaradas.
6. **Cor e acessibilidade.** Aplique `references/05-cor-e-acessibilidade.md` e rode `scripts/contrast_check.py` nas cores usadas.
7. **Narrativa e anotação.** Aplique `references/03-storytelling-e-anotacao.md`: título de conclusão, rótulos diretos, um destaque por gráfico.
8. **Painéis.** Se a entrega for um painel recorrente, aplique `references/06-dashboards-e-monitoramento.md`.
9. **IA.** Se a IA gerou ou resumiu o gráfico, a legenda ou o texto, aplique os sete portões de `references/08-ia-na-producao-visual.md` e rode `scripts/check_numeric_claims.py` contra a tabela de dados.
10. **Ética.** Aplique `references/07-etica-e-quando-nao-visualizar.md` quando os dados envolvem pessoas, grupos pequenos, decisões sensíveis ou publicação externa.
11. **Auditoria final.** Preencha `assets/checklist-entrega.md`, entregue o resultado com as pendências e declare os limites da verificação.

## Regras que não cedem

- Dados reais entram em gráficos por especificação declarativa ou código que renderiza a partir dos dados. Geradores de imagem que produzem pixels não fazem gráficos factuais.
- Causas, previsões e interpretações externas aos dados são rotuladas como hipóteses.
- Número, n, período, exclusões e fonte aparecem na entrega ou em nota vinculada.
- Não preencha um rótulo com número que não esteja nos dados ou numa fonte citada. Use `[valor a confirmar]`.
- Barras partem de zero. Desvio disso é exceção rotulada e justificada.
- Cor nunca é o único canal de informação.
- Métrica sem definição, versão de dados e data de atualização não é apresentada como verdade.

## Mapa dos arquivos

| Arquivo | Pergunta que responde |
|---|---|
| `references/01-fundamentos-perceptuais.md` | Qual propriedade visual o leitor decodifica com mais precisão? |
| `references/02-escolha-de-visualizacao.md` | Frase, tabela, gráfico ou nenhuma visualização? Qual forma para qual tarefa? |
| `references/03-storytelling-e-anotacao.md` | O leitor entende a conclusão sem ler o corpo do texto? |
| `references/04-integridade-e-incerteza.md` | O gráfico distorce a grandeza ou esconde o que não se sabe? |
| `references/05-cor-e-acessibilidade.md` | Todo leitor consegue ler a cor, o contraste e o texto alternativo? |
| `references/06-dashboards-e-monitoramento.md` | Quem usa o painel, para decidir o quê, com que frequência? |
| `references/07-etica-e-quando-nao-visualizar.md` | Visualizar aqui melhora a decisão ou dá autoridade a dados frágeis? |
| `references/08-ia-na-producao-visual.md` | Quem garante que o número do gráfico é o número dos dados? |
| `references/09-visualizacao-de-sistemas-de-ia.md` | Como mostrar desempenho, calibração e limites de um sistema de IA? |
| `references/10-estado-2026-e-verificacao.md` | Quais afirmações atuais estão confirmadas e quais precisam de checagem? |
| `references/11-glossario.md` | O que significa este termo? |
| `references/12-fontes.md` | Onde estão as referências bibliográficas? |
| `assets/` | Briefing, checklist de entrega, texto alternativo, nota de proveniência e especificação de exemplo. |
| `scripts/` | Validadores determinísticos: contraste WCAG e conferência de números. |

## Scripts

Os scripts usam apenas a biblioteca padrão do Python 3.9 ou superior. Rode a partir da raiz da skill.

- `python scripts/contrast_check.py 1F4E79:FFFFFF 767676:FFFFFF --uso texto` confere pares frente:fundo em hexadecimal. Usos: `texto` (4,5:1), `texto-grande` (3:1) e `grafico` (3:1). Código de saída 1 se algum par falhar.
- `python scripts/check_numeric_claims.py dados.csv texto.txt` lista números do texto que não aparecem na tabela. Variações, somas e médias aparecem como "não encontrado": confirme o cálculo e registre-o na nota de proveniência. Código de saída 1 se houver pendências.
- `python scripts/selftest.py` roda os testes dos dois scripts.

## Limitações do runtime

- Os scripts exigem um runtime com shell e Python. Sem shell, faça as mesmas verificações manualmente com `assets/checklist-entrega.md`.
- A skill não renderiza gráficos sozinha. Ela especifica, critica e valida. A renderização depende do runtime (biblioteca de gráficos, ferramenta de BI ou navegador sem interface).
- A skill não acessa suas bases de dados. Trabalhe com a tabela exportada ou com a consulta fornecida pelo usuário.

## Formato de entrega

Entregue nesta ordem:

1. Forma recomendada e motivo, em duas a quatro frases.
2. Especificação ou código, com os dados ou a consulta de origem.
3. Título de conclusão, subtítulo e anotações.
4. Texto alternativo em duas partes e tabela acessível (`assets/alt-text-e-tabela.template.md`).
5. Nota de proveniência (`assets/nota-de-proveniencia.template.md`).
6. Auditoria: itens atendidos, pendências com o responsável e limites declarados.

## Idioma e termos

Escreva em português do Brasil. Na primeira ocorrência, dê o termo original entre parênteses (por exemplo, *data storytelling*). Evite jargão sem definição; o glossário está em `references/11-glossario.md`.

## Limites

- Não é parecer jurídico nem avaliação de conformidade regulatória (ver `references/10-estado-2026-e-verificacao.md`).
- Não substitui teste com leitores reais, sobretudo leitores com deficiência.
- Parte das referências de 2026 não foi verificada. Não cite esses itens como fatos sem checagem.
