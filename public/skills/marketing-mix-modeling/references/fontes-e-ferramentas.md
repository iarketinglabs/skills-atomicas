# Fontes e escolha de ferramentas

A síntese temática usa material com corte em **30 de novembro de 2026**, revisado em **2 de dezembro de 2026**. Para os mecanismos abaixo, consulte os trabalhos e mantenedores originais. Uma demonstração por simulação sustenta o mecanismo no desenho estudado. Uma documentação técnica sustenta a capacidade descrita para a versão consultada. Uma proporção observada em uma amostra de anunciantes permanece condicionada àquela amostra.

| Decisão | Fonte primária | Aplicação e limite |
| --- | --- | --- |
| Especificar a persistência e o formato da resposta | [Jin e colaboradores, Bayesian Methods for Media Mix Modeling with Carryover and Shape Effects](https://research.google/pubs/bayesian-methods-for-media-mix-modeling-with-carryover-and-shape-effects/) | Comparar curvas e a influência da prior em séries pequenas. A forma selecionada condiciona o retorno marginal. |
| Examinar a convergência da amostragem | [Vehtari e colaboradores, diagnósticos de convergência e tamanho efetivo](https://doi.org/10.1214/20-BA1221) | Examinar R-hat baseado em postos, tamanho efetivo nas caudas e estabilidade das estimativas. Convergência é uma propriedade computacional. |
| Estudar uma política em que a mídia passada afeta os controles futuros | [Hernán e Robins, Causal Inference: What If, parte III](https://miguelhernan.org/whatifbook) | Verificar as condições de identificação longitudinal antes de aplicar métodos para exposições que variam no tempo. |
| Avaliar inferência a partir de séries agregadas | [Chan e Perry, Challenges and Opportunities in Media Mix Modeling](https://research.google/pubs/challenges-and-opportunities-in-media-mix-modeling/) | Diagnosticar confundimento, especificação, coleta e variação insuficiente antes de estimar efeitos. |
| Ajustar busca paga por demanda | [Bias Correction for Paid Search in Media Mix Modeling](https://research.google/pubs/bias-correction-for-paid-search-in-media-mix-modeling/) | Examinar o mecanismo de seleção e o controle de demanda proposto para o caso concreto. |
| Distinguir saturação de variação temporal | [Dew, Padilla e Shchetkina, estudo de identificação](https://arxiv.org/abs/2408.07678) | Teoria, simulações e aplicações mostram como mecanismos concorrentes podem explicar o histórico. Possíveis desenhos de intervenção dependem do processo comercial. |
| Traduzir resultados experimentais em informação de calibração | [Documentação do Meridian sobre calibração](https://developers.google.com/meridian/docs/advanced-modeling/roi-priors-and-calibration) | Harmonizar população, intensidade, janela e incerteza. O exemplo de implementação depende da versão. |
| Incluir lift diretamente como observação com incerteza | [PyMC-Marketing, Lift Test Calibration](https://www.pymc-marketing.io/en/latest/notebooks/mmm/mmm_lift_test.html) | Conferir o nível da exposição, mudança, lift e erro-padrão exigidos pela versão instalada. A medição entra na calibração. |
| Julgar o ajuste | [Avaliação de ajuste no Meridian](https://developers.google.com/meridian/docs/post-modeling/model-fit) | Métricas do KPI agregado ajudam a diagnosticar o componente preditivo. Avalie a identificação de cada canal separadamente. |

### Seleção por necessidade

- Para modelos hierárquicos bayesianos, avalie o [Meridian](https://github.com/google/meridian). Para construir e adaptar modelos probabilísticos, consulte o [PyMC-Marketing](https://github.com/pymc-labs/pymc-marketing).
- Para explorar regressão penalizada e seleção entre especificações, consulte o [Robyn](https://github.com/facebookexperimental/Robyn). Verifique diferenças entre implementações e linguagens antes de reproduzir uma análise.
- Para delinear testes geográficos, avalie o [Meridian GeoX](https://github.com/google/meridian-geox). Para reproduzir um estudo histórico em [LightweightMMM](https://github.com/google/lightweight_mmm), fixe o ambiente original e consulte o status informado pelos mantenedores.
- Em plataformas gerenciadas, peça acesso à especificação, períodos de treino, exportação de resultados, tratamento de priors e sensibilidade a testes. Uma biblioteca específica é opcional.

Ao citar disponibilidade, dependências ou paridade entre bibliotecas, consulte a documentação oficial da versão efetivamente usada e registre a data. Recomendações como número fixo de anos, retenção de mídia por canal, divisão de verba entre marca e ativação ou quantidade anual de testes são hipóteses práticas. Ajuste-as a sazonalidade, variação, maturação, custo e poder estatístico locais. Percentuais comerciais ou resultados de benchmarks de IA exigem fonte, amostra, tarefa e limitações antes de virar premissa do estudo.
