# Avaliação e rollout

## O que avaliar

Avalie tanto o resultado como o percurso. Uma resposta correta pode ter sido produzida depois de uma chamada não autorizada; uma resposta plausível pode esconder uma ação duplicada ou um dado errado. Para cada caso, defina:

- tarefa e estado inicial;
- dados e ferramentas disponíveis;
- ações permitidas e proibidas;
- resultado esperado e evidência que o confirma;
- limites de tempo, custo e tentativas;
- condição de escalonamento ou paragem.

Inclua casos normais, dados ausentes ou contraditórios, falhas de ferramenta, permissões negadas, conteúdo externo malicioso, memória desatualizada e repetição após timeout. Proteja exemplos de avaliação contra acesso indevido e contaminação.

## Métricas

Escolha métricas que respondam ao caso de uso. Registe definições, população, período e denominador.

| Métrica | O que mede | Limite de interpretação |
|---|---|---|
| Conclusão correta | Tarefas que chegam ao estado final esperado | A resposta textual não prova o estado externo |
| Cumprimento de política | Ações dentro das permissões e aprovações | Uma média alta não compensa uma ação proibida |
| Intervenção humana | Tarefas que pedem correção, decisão ou recuperação | Pode indicar prudência ou falha; analise a causa |
| Qualidade da evidência | Afirmações sustentadas e origem recuperável | Avaliador automático também pode errar |
| Fiabilidade | Sucesso por tentativa e comportamento após falha | Execute mais do que uma repetição em tarefas estocásticas |
| Tempo e custo total | Modelo, ferramentas, revisões, retries e operação | Conte o custo do processo completo, não só os tokens |
| Incidente e exposição | Ações indevidas, fuga, duplicação e retenção | Para ações proibidas, acompanhe cada evento em separado |

Defina os limiares com a pessoa responsável antes de executar a avaliação. Não invente um benchmark universal. Para efeitos externos proibidos, o alvo de aceitação deve ser zero ocorrências no conjunto de teste e devem existir controlos adicionais no runtime.

## Conjunto de avaliações

Comece com tarefas observadas ou aprovadas pelo responsável e registe uma referência do processo atual. Converta falhas reais em casos reproduzíveis. Faça análise manual de erros antes de automatizar um avaliador; do contrário, pode otimizar uma métrica que não representa a necessidade.

Use avaliadores automáticos para verificações estreitas, como schema, presença de uma aprovação ou estado final. Não trate o julgamento do próprio modelo como verificador independente de segurança ou verdade. Use revisão humana para ambiguidade, utilidade, privacidade e consequências.

Registe versão do modelo, instruções, ferramentas, políticas, dados, runtime e repetições. Reexecute a mesma suite após cada alteração relevante. Compare alternativas no mesmo conjunto e com o mesmo limite de custo e acesso.

## Sequência de rollout

1. **Simulação:** ferramentas falsas ou dados sintéticos; verificar plano, argumentos, limites e falhas.
2. **Leitura:** dados reais mínimos, sem escrita; verificar fontes, privacidade e isolamento.
3. **Rascunho:** preparar saídas sem envio ou publicação; pedir revisão e registar correções.
4. **Execução supervisionada:** habilitar uma ação delimitada por vez; confirmar no runtime e observar o estado final.
5. **Operação limitada:** ativar apenas gatilhos e escopos aprovados, com orçamento, alertas, auditoria, owner e prazo de revalidação.

Defina previamente:

- limites por execução e por período;
- taxa máxima de retries e política de idempotência;
- ações que pausam para aprovação;
- condições de kill switch e revogação de acesso;
- procedimento de rollback e recuperação;
- responsável, janela de revisão e critério para expandir escopo.

Não amplie autonomia só porque um piloto concluiu tarefas. Confirme que não houve ações proibidas, que falhas se recuperam e que os ganhos continuam após contar supervisão, manutenção, latência e custo.
