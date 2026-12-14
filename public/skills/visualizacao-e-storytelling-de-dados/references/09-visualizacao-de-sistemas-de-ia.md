# Visualização de sistemas de IA

**Pergunta que esta referência responde:** este gráfico mostra o que o sistema faz de fato, com que incerteza, e ajuda a decidir?

## 1. Princípio

Redes neurais operam em espaços de alta dimensão e não têm uma tradução visual única e exata. O risco principal é a explicação visual elegante que parece mais certa do que é, levando à dependência excessiva (*overreliance*), inclusive entre especialistas.

## 2. Avaliação comparativa

- **Média única esconde falhas em fatias.** Mostre desempenho por categoria, segmento ou tipo de tarefa.
- **Juiz automático (LLM-as-judge) tem vieses.** Mostre a rubrica, exemplos de concordância e de discordância, e uma amostra revisada por humanos.
- **Compare modelos com as mesmas entradas.** Mostre a diferença com intervalo, não só a ordem.
- **Avaliação por trecho detecta mais erros que uma nota única.** Relatos recentes indicam isso (não verificados; ver `10-estado-2026-e-verificacao.md`).

## 3. Calibração

- **Diagrama de confiabilidade** (*reliability diagram*): probabilidade prevista no eixo x, frequência observada no eixo y. Um modelo calibrado segue a diagonal. Guo et al. (2017) mostram que redes profundas modernas tendem a superconfiança mesmo com alta acurácia.
- **Pareie com histograma de contagens por faixa.** Uma faixa com dois exemplos não pode ter o mesmo peso visual que uma com mil.
- **Reporte o erro de calibração esperado (ECE) e o erro máximo (MCE)**, com a definição do método de binning.
- **Confirme o tamanho do conjunto de teste** para cada faixa. Faixas pequenas produzem estimativas instáveis.

## 4. Incerteza em saídas textuais

- Marcar o grau de confiança numa afirmação só ajuda se o leitor puder verificar a fonte. Um sinal visual sem verificação não basta.
- Separe afirmações verificáveis (com fonte ou dado) de estimativas do modelo.
- Mostre a incerteza no mesmo lugar onde a afirmação aparece.

## 5. Interpretabilidade

- **Mapas de saliência** podem destacar bordas da imagem independentemente do que o modelo aprendeu. Adebayo et al. (2018) mostram que alguns métodos produzem mapas convincentes mesmo com pesos aleatorizados. Faça testes de sanidade antes de usar um método.
- **Pesos de atenção não são explicação automática.** Jain e Wallace (2019) e Wiegreffe e Pinter (2019) discordam sobre a validade. Declare a premissa do método.
- **Grafos de atribuição** da interpretabilidade mecanicista são diagnósticos parciais. São aproximações do modelo, deixam de fora influências inibitórias, dependem de agrupamentos manuais e explicam um prompt por vez. Rotule esses limites no próprio gráfico.
- **Explicações visuais aumentam a confiança mais que a precisão.** Kaur et al. (2020) mostram que cientistas de dados confiavam demais em painéis de explicação. Coloque o limite do método ao lado da visualização.

## 6. Fricção e pré-compromisso

- Em interfaces de alto risco, colete o diagnóstico humano antes de mostrar a recomendação do modelo.
- Mostre contraevidências e dados ausentes ao lado da explicação visual, não escondidos.
- Atenção ao *impact washing*: um painel de interpretabilidade usado para legitimar um modelo sem corrigir o problema que ele causa.

## 7. Painéis de produção

Para sistemas em operação, quatro blocos, cada um com dono por alerta:

1. **Qualidade por critério,** com tendência semanal e linha de base móvel.
2. **Variação (delta) por rota, versão de modelo e cliente ou segmento,** para que a média global não esconda queda localizada.
3. **Agrupamento de erros recorrentes e de disparos de guardrails** de segurança ou privacidade, ordenados por severidade, com responsável e *runbook*.
4. **Custo unitário e latência** em p50, p95 e p99, e taxa de bloqueio.

Os quatro blocos devem estar ligados à mesma árvore de rastreamento (*trace*), para que um alerta leve à causa. Alerta sem ação deve ser aposentado.

## 8. Projeções decorativas

Projeções 2D de embeddings (t-SNE, UMAP) sem teste de preservação de vizinhança criam retórica sem diagnóstico. Distâncias globais nessas projeções não são confiáveis. Se a projeção for usada, mostre o teste de vizinhança e diga o que a figura não permite concluir.

## 9. Riscos e limites

- **Legibilidade executiva versus fidelidade mecanicista.** Um resumo visual simples cria falsa transparência. Um grafo completo é ilegível para quem decide.
- **Racionalização pós-fato não é auditoria.** Explicação escrita depois da decisão não prova que o modelo decidiu por aquela razão.
- **Painéis de interpretabilidade são diagnósticos,** não provas causais.

## 10. Checklist

- [ ] Desempenho mostrado por fatia, não só como média.
- [ ] Calibração com contagem por faixa.
- [ ] Mapas de atenção ou saliência com teste de sanidade e limite declarado.
- [ ] Painel de produção com dono, *runbook* e percentis.
- [ ] Fricção humana antes da recomendação em decisões de alto risco.
- [ ] Projeções decorativas removidas ou acompanhadas de teste de vizinhança.
