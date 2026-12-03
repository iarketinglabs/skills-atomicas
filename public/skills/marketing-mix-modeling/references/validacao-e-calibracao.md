# Validação e calibração por experimento

## Três perguntas de auditoria

1. **A estimação é confiável?** Em inferência por amostragem, examine cadeias, divergências, tamanho efetivo e diagnóstico de convergência por parâmetro. Investigue problemas com reparametrização, escala e priors antes de usar os resultados. Em otimização, compare soluções de diferentes inicializações e verifique limites ativos.
2. **O modelo prevê dados novos?** Simule cortes cronológicos que reproduzam o horizonte decisório. Aprenda transformações e parâmetros só no conjunto de treino de cada corte. Compare com uma referência sazonal simples no mesmo período. Examine nível e picos, viés, resíduos por mercado, autocorrelação e cobertura de intervalos. Com valores próximos de zero, use erro absoluto em unidades do KPI ou uma medida escalada com denominador declarado. Uma divisão aleatória mistura informações de datas sucessivas.
3. **A interpretação causal sobrevive?** Justifique o conjunto de ajuste, procure variação independente e compare as conclusões com experimentos ou especificações alternativas. Mude defasagens, controle de tendência, prioris e agrupamento de canais. Registre a amplitude do resultado e se a ordenação dos canais muda. Bom desempenho preditivo permite confiar mais na previsão daquele regime. Uma política de mídia ainda inédita exige hipóteses adicionais.

Faça verificações preditivas com trajetórias completas, incluindo amplitude sazonal e diferenças regionais. Quando um modelo reproduz o total, mas erra em regiões de alta exposição, a recomendação por canal precisa de investigação. Teste se o procedimento recupera um efeito conhecido em dados simulados quando a implementação é nova.

## Traduza o experimento para o contraste do modelo

Registre canal, população, mercado, datas, política de tratamento e de comparação, alteração real de gasto, resultado, erro-padrão ou intervalo e período residual após a mídia. Procure perda de adesão, contaminação e choques simultâneos. Um teste geográfico pareado sem randomização requer explicitar como se construiu o contrafactual.

Reproduza no MMM as duas trajetórias de mídia do teste e calcule a diferença de resultado na mesma janela. Com acréscimo de custo de 20 mil e receita incremental estimada em 50 mil, o iROAS experimental pontual é 2,5. Se o custo for fixo e o intervalo da receita for de 10 a 90 mil, a transformação produz intervalo de 0,5 a 4,5. Com denominador incerto, propague sua incerteza e dependência com o numerador. Preserve a incerteza do estudo, inclusive quando o intervalo cobre zero.

O retorno de um teste de aumento de 10% em uma região refere-se àquela mudança de intensidade. Converter esse resultado em prior para o retorno médio nacional exige uma hipótese de transporte entre regiões, doses e horizontes. Ajuste o escopo, amplie a incerteza justificadamente ou use o teste apenas como evidência qualitativa quando a correspondência for fraca.

Use a medição como observação externa com sua incerteza no ajuste, ou como prior informativa com hipóteses documentadas. A incorporação direta pode usar nível inicial da exposição, mudança de dose, lift e erro-padrão para confrontar a variação da curva com a medição. Confira unidade, adstock e horizonte usados na implementação. Se o lift veio das mesmas vendas já presentes no painel, avalie dependência e dupla contagem. Registre quais testes entraram na calibração.

Um período futuro reservado avalia a previsão sob a política que de fato ocorreu. Para confrontar o efeito causal da mudança de política, use evidência independente com contrafactual identificado, por exemplo, um novo experimento randomizado ou um quase-experimento com grupo de comparação e hipóteses justificadas. Confronte os contrastes no mesmo escopo. Na ausência desse desenho, reporte separadamente o desempenho preditivo e o caráter condicional da estimativa causal.
