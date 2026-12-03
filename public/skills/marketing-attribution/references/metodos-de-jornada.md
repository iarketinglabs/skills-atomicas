# Como escolher e calcular crédito de jornada

| Pergunta | Método e insumo | Limite relevante |
| --- | --- | --- |
| Qual foi o primeiro ou o último contato observado? | Primeiro ou último toque em sequência ordenada por data. No último não direto, explicite o tratamento de acessos diretos e da jornada só com acesso direto. | O início observado depende da cobertura. O fim costuma favorecer captura de demanda. |
| Quais canais aparecem em consideração e fechamento? | Crédito linear por toque ou por canal único. Regras posicionais U/W/Z ou decaimento temporal requerem pesos, marcos e, para decaimento, meia-vida explícitos. | Os resultados dependem da convenção. Repetir impressões pode alterar o peso de um canal. |
| Como as transições se relacionam à conversão? | Markov com estados de início, conversão e saída, com jornadas convertidas e não convertidas. Defina ordem da cadeia, tratamento de loops e semântica de remover um estado. | O efeito de remoção pertence ao modelo. A remoção real de mídia pode mudar o comportamento e as transições. |
| Como distribuir o valor previsto de combinações? | Shapley com uma função de valor definida. Especifique o valor da coalizão vazia, o tratamento de canais correlacionados e a incerteza de amostragem de permutações. | A contribuição depende da função de valor, da cobertura das coalizões e da hipótese sobre a ordem. |
| Vale adotar atribuição orientada a dados (DDA) ou modelos de sequência? | Documente os eventos usados, interação elegível, cobertura de jornadas sem conversão, mudanças de versão e desempenho temporal frente a uma regra simples. | Probabilidades, pesos de atenção e crédito opaco são resultados distintos de efeito incremental. |
| Quem tende a responder a uma intervenção? | Para uplift, defina exposição, unidade, resultado e tratamento alternativo. Prefira contrastes randomizados. Em dados observacionais documente confundidores pré-tratamento, sobreposição e sensibilidade. | Validação preditiva mede previsão. Ajuste estatístico ou aprendizado causal não reparam um desenho sem identificação. |

## Cálculo por pedido

1. Filtre toques anteriores à conversão e dentro da janela. Defina a convenção dos limites e os critérios de desempate. Se a ordem entre dois canais simultâneos for desconhecida e alterar o resultado, exponha as alternativas.
2. Atribua pesos aos toques elegíveis. Para decaimento com meia-vida h positiva, o peso bruto do toque ocorrido d dias antes é 2 elevado a (−d/h). Normalize pela soma dos pesos do pedido. Para o método linear, declare se conta toques ou canais.
3. Multiplique cada peso pela receita líquida do pedido. Some por canal. Mantenha precisão durante a soma e arredonde para exibição. Confira se a soma global dos créditos, inclusive a parcela sem origem, recupera a receita analisada.
4. Compare resultados por regra, por janela e por proporção observável do funil. Uma decisão que se inverte entre regras igualmente plausíveis demanda evidência adicional.

**Exemplo sintético.** Um pedido líquido de 120 segue a sequência vídeo → busca → busca. Primeiro toque aloca 120 a vídeo. Último toque aloca 120 a busca. Linear por toque aloca 40 a vídeo e 80 a busca. Linear por canal distinto aloca 60 a cada um. Todas as regras conservam a receita. Nenhuma estima o que ocorreria ao retirar a busca.

Para um modelo preditivo, faça a divisão temporal antes da criação das variáveis, exclua dados posteriores ao instante de previsão e avalie calibração e erro por coorte. Para repartir crédito, acrescente conservação por pedido e sensibilidade ao modelo. Para mudar orçamento, prossiga ao desenho de [incrementalidade](incrementalidade.md).
