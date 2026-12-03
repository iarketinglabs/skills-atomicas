# Fontes e limites de uso

A base desta skill é o relatório *Atribuição e Mensuração de Marketing: Fundamentos Causais, Estado da Arte até Novembro de 2026 e Arquitetura de Dados*, elaborado em 02/12/2026 com corte em 30/11/2026. Os valores nos exemplos e nas avaliações são sintéticos.

## Onde aprofundar cada decisão na base

| Tema | Seção do relatório | Uso nesta skill |
| --- | --- | --- |
| Markov e Shapley | §4, subseções sobre efeito de remoção e valor de Shapley. Anexos A2 e A3. | A remoção depende da definição das transições, e o crédito de coalizões depende da função de valor. Os exemplos do relatório são ilustrativos. |
| Consentimento e arquitetura de dados | §10, sobre restrições de observabilidade, e §13, sobre taxonomia, consentimento e conciliação financeira. | Verificar finalidade, vigência dos vínculos e chaves de negócio. Registrar localmente configurações e mudanças antes de comparar períodos. |
| Descoberta em IA | §11, sobre busca sem clique, tráfego de assistentes e comércio agêntico, e §9, sobre atribuição autorrelatada. | Distinguir menção, clique observado, descoberta declarada e compra. O registro de venda por um intermediário não comprova o canal de descoberta. |

## Leituras primárias selecionadas

| Fonte primária | O que sustenta | Limite de aplicação |
| --- | --- | --- |
| [Gordon, Zettelmeyer, Bhargava e Chapsky, Marketing Science, 2019](https://brgordon1.github.io/publication/2019-comparison-advertising-measurement) | Comparação de métodos observacionais com experimentos de publicidade. A seleção de quem recebe anúncios pode alterar a conclusão. | Evidência empírica nos estudos examinados. A direção e o tamanho do viés de outro canal requerem evidência local. |
| [Lewis e Rao, Quarterly Journal of Economics, 2015](https://doi.org/10.1093/qje/qjv023) | Ensaios de campo mostram que a variabilidade natural das vendas pode gerar intervalos amplos mesmo em grandes amostras. | A potência depende da variância local e do efeito econômico relevante. O artigo não define tamanho mínimo universal. |
| [Vaver e Koehler, Measuring Ad Effectiveness Using Geo Experiments](https://research.google/pubs/measuring-ad-effectiveness-using-geo-experiments/) | Desenho de experimentos geográficos para avaliar publicidade. | Requer unidades e intervenção suficientemente isoláveis. O desenho deve incorporar condições locais. |
| [Google Analytics, configuração da atribuição](https://support.google.com/analytics/answer/10597962?hl=en) | Documentação do fornecedor sobre escopo de relatório, modelo e janela. | Válida para o produto documentado. Verifique a configuração efetiva, a vigência em cada período e as revisões do documento antes de comparar resultados. |

Para qualquer alegação quantitativa externa, registre fonte direta, classe (experimento, observação, pesquisa declaratória ou documentação do fornecedor), amostra, datas, denominador, incerteza e transferibilidade. Caso uma estimativa venha de um único fornecedor, identifique o interesse comercial e o universo observado. Percentuais de perda de rastreamento, canais “ideais”, janelas-padrão e protocolos disponíveis mudam. Reporte o que está documentado no período de interesse. Quando não houver acesso à documentação pertinente, mantenha a hipótese em aberto.

Automatize somente a parte que possa ser reproduzida com dados e definições autorizados. Para um relatório produzido por IA, confira o período dos dados, refaça pelo menos o cálculo que sustenta a decisão e rastreie cada estimativa até o dado original. Atribuição estatística a uma ação, marca ou exposição observada exige a mesma revisão independentemente da ferramenta que redigiu o relatório.
