# Resposta da mídia e estimação

## Separe as peças do modelo

Uma especificação aditiva inicia com uma base por mercado e período, acrescenta controles e soma as respostas dos canais. Deixe explícita a escala do preditor e do KPI. Com ligação logarítmica, derive contrafactuais na escala original com o tratamento apropriado da incerteza. Interações e respostas não lineares podem tornar a soma de contribuições isoladas diferente do efeito conjunto. Declare a convenção de decomposição.

Para exposição semanal x e retenção α entre zero e um, uma média ponderada de x da semana atual e das L anteriores, com pesos proporcionais a α elevado ao número de semanas de atraso, representa um adstock geométrico normalizado. Uma queda de 50% na memória leva log(0,5)/log(α) semanas quando 0 < α < 1. Especifique a janela L, o histórico de aquecimento e a condição inicial. Para demanda com pico posterior, teste pesos defasados ou uma curva Weibull, registrando se os pesos representam densidade, sobrevivência ou outra parametrização.

Uma curva de Hill pode transformar a exposição acumulada a pela expressão a^s / (k^s + a^s), com k e s positivos. A resposta atinge metade da assíntota em k. Um expoente maior que um permite uma região inicial convexa. Aplicar saturação antes do carregamento representa uma hipótese temporal diferente de saturar o estoque já acumulado. Compare alternativas no alcance observado e mostre quanta informação existe perto da meia saturação. Uma campanha quase constante oferece pouca evidência sobre a cauda da curva.

## Escolha a complexidade que os dados comportam

| Situação | Escolha justificável | Diagnóstico decisivo |
| --- | --- | --- |
| Série nacional, poucos canais e hipótese simples | Regressão com referência sazonal, resíduos temporais e resposta parcimoniosa. Ridge pode estabilizar coeficientes correlacionados. | Reavalie estimativas e ordenação dos canais sob penalizações e transformações plausíveis. |
| Vários mercados com exposição heterogênea | Modelo hierárquico com compartilhamento parcial de informação. | Compare heterogeneidade, escalas regionais, ajuste por mercado e estabilidade ao retirar regiões influentes. |
| Evidência externa comparável ou forte incerteza sobre curvas | Modelo bayesiano com prioris sobre parâmetros ou retorno, informadas em unidades verificáveis. | Simule trajetórias antes do ajuste. Compare prior e posterior, e registre quais decisões dependem principalmente da prior. |
| Suspeita de alteração na eficácia | Compare modelos com quebras justificadas, resposta variável no tempo e saturação estática. | Ajustes semelhantes podem sustentar políticas opostas. Identifique intervenção ou variação planejada que diferencie mecanismos. |

Se há alcance único e frequência, verifique se são medidos no mesmo público e período. Ao simular gasto, explicite como se transforma em alcance e repetição. Limite alcance à população elegível. Ao modelar KPIs intermediários e vendas em estágios, descreva o caminho causal e evite contabilizar a mesma venda em dois estágios.

Registre os motivos para sinais ou limites impostos aos coeficientes. Em séries curtas, uma prior restritiva pode produzir um intervalo estreito apesar de haver pouca informação. Compare o resultado com uma especificação mais flexível e registre a consequência para a política de verba.
