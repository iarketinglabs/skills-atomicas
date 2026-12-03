# Do crédito atribuído ao efeito incremental

## Defina o contraste antes de escolher o teste

Escreva a política vigente, a alternativa, a mudança de gasto, população elegível, unidade de randomização, resultado financeiro e horizonte que inclui atrasos. Compare o efeito mínimo economicamente relevante com o efeito mínimo detectável a partir da variância e do tamanho das unidades independentes. Em desenhos geográficos, simule alocações e placebos no pré-período. Mais pedidos dentro dos mesmos mercados não criam o mesmo número de unidades independentes.

| Situação | Desenho | O que documentar |
| --- | --- | --- |
| É possível controlar a entrega por usuário ou conta | Sortear elegíveis para oferta de mídia e holdout. Em B2B, sortear por conta se os contatos se influenciarem. | Registrar alocação, perdas, adesão e contaminação. Analisar por alocação original, inclusive os que não receberam impressão. |
| Mídia offline ou fronteiras geográficas observáveis | Parear mercados por histórico e sortear a intervenção dentro dos pares quando viável. | Comparabilidade prévia, portfólio concorrente, migração entre regiões, precisão com poucos mercados e inferência alinhada à unidade sorteada. |
| Tratamento alterna ao longo do tempo | Switchback com blocos e ordem randomizada, intervalos coerentes com efeito residual e ajuste para ciclos. | Dia da semana, mudanças de preço, feriados, interferência entre blocos e atraso de resposta. |
| Só há condições observacionais | Controle sintético, diferenças em diferenças ou séries estruturais, conforme o contrafactual defensável. | Para diferenças em diferenças, sustentar tendências paralelas. Para controle sintético, inspecionar ajuste prévio, doadores não afetados, placebos e choques próprios do tratado. Classificar a estimativa como condicional às hipóteses. |

Experimentos nativos de mídia podem oferecer grupos elegíveis de controle e tratamento. Peça documentação sobre sorteio, população, resultado observado, cobertura fora da plataforma e incerteza. Um controle persistente ajuda a investigar efeitos acumulados, desde que permaneça comparável. Em leilões, comparar quem recebeu anúncio com quem perdeu a disputa pode reintroduzir seleção. Exija clareza sobre a regra que definiu o controle.

## Calcule e interprete

Em um ensaio individual simples, sejam pT e pC as taxas de conversão por pessoa **sorteada** aos grupos. A diferença absoluta é pT − pC, em pontos percentuais quando expressa em porcentagem. O lift relativo é (pT − pC)/pC, indefinido se pC for zero. Sob comparabilidade e ausência de interferência, o número de compradores incrementais no grupo tratado é estimado por (pT − pC) × nT quando o desfecho é comprador único. Para múltiplas compras, use a diferença entre médias de compras por unidade.

Para receita, use a diferença entre receitas líquidas médias por unidade, ajustando o tamanho dos grupos para o mesmo universo. iROAS = variação incremental de receita / variação de gasto compatível. Registre a impossibilidade de calcular se o denominador for zero. Calcule contribuição incremental após mídia com margem de contribuição pré-mídia e os custos variáveis adequados, evitando contar despesas duas vezes. Um teste sobre a verba atual identifica o contraste efetivamente testado. Uma ampliação pede resposta marginal na faixa de gasto proposta.

**Exemplo sintético.** Em grupos randomizados de 2.000 pessoas cada, 100 tratadas e 80 controles compraram. As taxas são 5% e 4%, com diferença de 1 ponto percentual e lift relativo de 25%. A estimativa é de 20 compradores incrementais entre os tratados. Sob observações Bernoulli independentes, um intervalo normal aproximado de 95% para a diferença vai de −0,28 a 2,28 pontos percentuais. Reporte a imprecisão e a compatibilidade com efeito zero. Em um desenho por conta ou mercado, calcule o intervalo segundo o sorteio por agrupamentos.

Pré-especifique métrica principal, perda aceitável, período de exposição, período de observação posterior, regra de parada e análise por subgrupo. Observe exposição diferencial ao tratamento, mudanças de preço e falhas no rastreamento. Se o desenho mudar, registre a mudança e seu efeito na leitura.
