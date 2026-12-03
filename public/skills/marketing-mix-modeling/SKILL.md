---
name: marketing-mix-modeling
description: Planeje, ajuste ou revise modelos de mix de marketing (MMM) com séries agregadas de vendas, mídia e contexto. Use para avaliar viabilidade, calibrar curvas com testes de incrementalidade ou simular decisões de verba com incerteza. Para repartir crédito entre pontos de contato de uma jornada individual, use atribuição de marketing.
---

# Modelagem de mix de marketing

Comece pela decisão. “O que muda nas vendas líquidas se deslocarmos parte da verba de vídeo para rádio no próximo trimestre?” define dois cenários comparáveis. “Qual canal é melhor?” ainda requer o resultado, o horizonte e as restrições de execução.

## Conduza o trabalho

1. **Defina o contraste.** Identifique mercado, unidade de tempo, KPI e unidade monetária ou física. Especifique qual política de mídia mudaria e qual permaneceria como referência. Registre o efeito pretendido (total ou direto), o calendário de veiculação e por quanto tempo observar os resultados. Para uma questão de jornada individual, encaminhe para análise de atribuição. Para uma intervenção isolada que admite randomização, considere um experimento direto.
2. **Julgue a viabilidade.** Reúna séries de resultado, custo, exposição e contexto na mesma granularidade. Examine cobertura de ciclos, lacunas, variação independente e disponibilidade histórica dos dados. Quando os canais se movem juntos, explicite quais efeitos comportam apenas uma estimativa conjunta. Use a [ficha de estudo](assets/ficha-de-estudo.md) e o [guia de dados e identificação](references/dados-e-identificacao.md).
3. **Especifique e estime.** Descreva o nível de base, controles, dinâmica da mídia e função de resposta. Escolha um modelo compatível com a quantidade de informação. Use simulação preditiva para avaliar restrições e priors. Guarde a especificação e as alternativas que podem mudar a decisão. Consulte [curvas e estimação](references/curvas-e-estimacao.md).
4. **Examine três resultados separadamente.** Avalie se a estimação é numericamente confiável, se a série é prevista fora da amostra e que evidência sustenta uma interpretação causal. Quando houver teste de lift, faça a ponte entre o contraste experimental e o do modelo. Registre o que serviu para calibrar e o que permaneceu independente para avaliar. Siga o [roteiro de validação](references/validacao-e-calibracao.md).
5. **Compare políticas executáveis.** Calcule a mudança prevista no resultado e na margem frente ao cenário vigente, incluindo o efeito após a veiculação. Entregue intervalos, riscos, limites históricos e hipóteses que invertem a decisão. Use o [guia de decisão](references/decisao-e-governanca.md) e o [quadro de cenários](assets/quadro-de-cenarios.md).

## Entregue conforme a evidência disponível

- **Solicitação de desenho ou dados insuficientes.** Entregue diagnóstico de viabilidade, especificação mínima, dados faltantes e a decisão que se torna possível com cada correção.
- **Ajuste executado.** Informe corte e versão dos dados, unidade, especificação, ambiente, diagnósticos e sensibilidade. Diferencie o resultado observado, a contribuição estimada e o ganho projetado.
- **Revisão de estimativa pronta.** Identifique quais conclusões permanecem ao trocar premissas plausíveis. Classifique a decisão como sustentada no intervalo estudado, dependente de premissa ou dependente de teste adicional. Explique por quê.
- **Ambiente sem dados ou execução.** Forneça a ficha e cálculos exemplificativos rotulados como simulação. Só relate estimativas ajustadas, versões e diagnósticos que puder verificar.

Escolha a ferramenta conforme o problema e a infraestrutura disponível. Para selecionar bibliotecas ou citar uma prática recente, consulte as [fontes e critérios de escolha](references/fontes-e-ferramentas.md).
