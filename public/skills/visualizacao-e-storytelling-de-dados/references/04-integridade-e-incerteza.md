# Integridade e incerteza

**Pergunta que esta referência responde:** o gráfico mostra a grandeza sem distorcê-la e sem esconder o que não se sabe?

**Nota sobre a origem do conteúdo.** Esta referência reúne princípios consolidados (Tufte, 1983; Cleveland e McGill, 1984; Correll e Gleicher, 2014; Hullman, Resnick e Adar, 2015; Kay et al., 2016). Ela tem nível E3/E4 e precisa de revisão por especialista antes de ser tratada como regra de empresa.

## 1. Eixos

- **Barras e áreas partem de zero.** O comprimento ou a área codificam o valor; um eixo truncado exagera diferenças. Exceção: quando o público já conhece o zero e a diferença é a mensagem. Nesse caso, rotule o início do eixo e justifique na nota.
- **Linhas podem ter base diferente de zero** quando a mensagem é a variação. Marque os valores do eixo com clareza.
- **Escala temporal:** intervalos regulares e contínuos. Lacunas precisam ser marcadas, não ignoradas.
- **Eixo y duplo:** evite. Se for inevitável, use duas faixas separadas lado a lado, na mesma unidade ou com zeros alinhados, e explique a relação. Pesquisas empíricas mostram que eixos duplos são facilmente mal lidos.
- **Escala logarítmica:** rotule como logarítmica e use só quando a variação relativa for a mensagem.

**Fator de mentira (*lie factor*).** Tufte (1983) propôs medir a distorção pela razão entre o efeito visual exibido e o efeito real nos dados. Valores entre 0,95 e 1,05 são a referência de Tufte para distorção pequena. Calcule quando a distorção for suspeita.

## 2. Normalização

- Grupos de tamanhos diferentes devem ser comparados por taxa: por mil, per capita, percentual do total do grupo. Contagens absolutas escondem o tamanho do grupo.
- Mapas coropléticos exigem normalização. Colorir regiões por contagem absoluta mostra onde há mais gente, não onde a situação é pior.
- Índices e percentuais precisam da base: "subiu 10%" de quê, em relação a quando?

## 3. Recorte

- Declare janela temporal, critério de inclusão, exclusões e mudanças de metodologia.
- Não escolha o período que favorece a conclusão sem dizer por quê.
- Mantenha a mesma definição de métrica na série inteira. Se a definição mudou, marque o ponto de quebra.
- Dado excluído conta: informe quantos registros saíram e por qual critério.

## 4. Ausência e imputação

- Marque dados ausentes. Zero e ausente são coisas diferentes.
- Não interpole sem indicação visual (linha pontilhada, faixa, nota).
- Se os dados faltantes não são aleatórios, a série pode enganar mesmo sem erro de cálculo. Declare o problema.

## 5. Incerteza

- **Mostre n sempre** que houver média, proporção ou taxa.
- **Nomeie o intervalo.** Diga se é intervalo de confiança, credibilidade, desvio, faixa de previsão ou amplitude. Em linguagem simples, ao lado do gráfico: "Em [X] de cada [Y] casos, o resultado ficaria entre [A] e [B]".
- **Barras de erro podem ser lidas como limites rígidos.** Correll e Gleicher (2014) mostram alternativas de codificação para média e erro. Considere pontos com intervalos, distribuições ou quantile dotplots.
- **Para público que decide por probabilidade,** Hypothetical Outcome Plots (Hullman et al., 2015) e quantile dotplots (Kay et al., 2016) favorecem a leitura por contagem. Teste com leitores antes de adotar.
- **Previsões:** mostre a faixa, não apenas a linha central. A faixa não é um limite absoluto; valores fora dela são possíveis.
- **Uma só previsão com ar de certeza** é desinformação, mesmo com número exato.

## 6. Causalidade

- Gráfico de correlação ou comparação não prova causa.
- Use verbos compatíveis com o desenho: "associou-se a", "acompanhou", "esteve junto com". Use "causou" só quando o desenho do estudo permitir essa inferência.
- Causas sugeridas que não estão nos dados são hipóteses. Rotule como tal no texto e na anotação.

## 7. Lie factor e a prática diária

Antes de publicar, pergunte:

1. Algum eixo começa fora de zero sem justificativa?
2. A área ou o comprimento cresce mais que o dado?
3. Os grupos estão normalizados?
4. A incerteza aparece no gráfico e na legenda?
5. As exclusões e a janela temporal estão declaradas?

## 8. Checklist de integridade

- [ ] Barras partem de zero, ou a exceção está rotulada.
- [ ] Não há eixo y duplo, ou ele está justificado e separado.
- [ ] Grupos comparados estão normalizados.
- [ ] n, intervalo e tipo de intervalo estão visíveis.
- [ ] Dados ausentes estão marcados.
- [ ] Janela, exclusões e mudança de definição estão declaradas.
- [ ] Causas aparecem como hipótese, salvo quando o desenho permitir.
