---
name: agentes-pessoais
description: "Use sempre que a pessoa pedir para escolher, desenhar, comparar, avaliar ou governar um agente pessoal de IA, incluindo memória, ligações a contas, tarefas em segundo plano, navegação e permissões. Defina o menor nível de autonomia suficiente, proponha controlos verificáveis e um plano de avaliação. Verifique com fontes atuais qualquer afirmação sobre produtos, preços, disponibilidade ou funcionalidades."
---

# Agentes pessoais de IA

Ajude a pessoa a decidir se precisa de um agente pessoal, a delimitar o que esse agente pode fazer e a avaliar se a solução é adequada. Trate “agente pessoal” como uma descrição de uso, não como uma garantia de autonomia, memória ou segurança.

## Quando usar

- A pessoa quer um assistente que conserve contexto pessoal ou execute tarefas em várias sessões.
- A solução pode ler ou alterar e-mail, calendário, ficheiros, navegador, aplicações, contas ou outros dados ligados a alguém.
- A pessoa quer comparar produtos de agentes pessoais ou confirmar capacidade, disponibilidade, preço, região ou plano.
- É preciso especificar, rever, testar ou preparar a entrada em operação de um agente pessoal.

## Fluxo de trabalho

1. **Delimite a tarefa.** Registe objetivo, pessoa responsável, gatilho, frequência, dados de entrada, resultado esperado, efeitos permitidos e condição de paragem. Se faltar uma variável que altere a arquitetura ou o risco, faça uma pergunta curta. Caso contrário, declare uma hipótese e avance.
2. **Escolha a solução mais simples que cumpra o objetivo.** Prefira um workflow determinístico para etapas repetíveis; um assistente com ferramentas de leitura para pesquisa sob pedido; um agente com estado persistente quando as próximas ações dependem de observações sucessivas ou a continuidade for necessária. Não proponha múltiplos agentes sem um benefício mensurável.
3. **Desenhe a fronteira de autoridade.** Separe leitura, preparação de rascunhos, escrita reversível e efeitos externos ou difíceis de reverter. Comece por leitura e rascunho. Exija confirmação explícita, ligada aos argumentos reais da operação, antes de enviar, publicar, comprar, apagar, partilhar dados ou alterar permissões.
4. **Defina contexto, memória e identidade.** Registe que informação entra no modelo, o que pode persistir, quem pode inspecionar, corrigir ou apagar, e por quanto tempo. Separe memória de preferências, histórico de conversa e estado de execução. Dê à integração apenas as permissões indispensáveis.
5. **Faça uma análise de ameaças.** Verifique conteúdo não confiável, dados privados, ferramentas de escrita, credenciais, isolamento, falhas de integração, repetição de ações e formas de interromper o agente. A instrução no prompt não substitui uma política aplicada pelo runtime.
6. **Verifique qualquer produto ou runtime atual.** Consulte documentação oficial para capacidade, estado de lançamento, plano, região, identidade, retenção e limites; procure confirmação independente para alegações relevantes. Registe a data e as incertezas. Não infira uma capacidade pela marca “agent” nem por uma demonstração.
7. **Defina avaliação e rollout.** Teste tarefas reais e casos adversariais, incluindo o estado final e as ações executadas. Comece num ambiente controlado e em modo de leitura ou rascunho; avance apenas quando os critérios definidos pelo responsável forem cumpridos. Defina limites de custo, monitorização, revogação de acesso e rollback.

## Entrega

Para trabalhos de desenho ou auditoria, apresente de forma proporcional ao pedido:

- objetivo, pressupostos e solução recomendada, incluindo por que um workflow ou assistente simples pode bastar;
- fronteira de autoridade e matriz de permissões;
- arquitetura, memória e tratamento de dados;
- ameaças principais, controlos, limitações e condições de escalonamento humano;
- casos de avaliação, critérios de aceitação e plano de piloto;
- comparação de produtos com fonte, data, região, plano e estado verificado, quando aplicável.

Use os modelos em [assets/agent-design-brief.md](assets/agent-design-brief.md) e [assets/product-evidence-card.md](assets/product-evidence-card.md) quando um artefacto reutilizável for útil.

## Regras de decisão

- Não atribua ao agente, produto ou protocolo capacidades que não foram confirmadas para a versão e configuração em causa.
- Uma sandbox, uma aprovação na interface ou uma declaração do fornecedor não demonstram por si só isolamento ou controlo completo. Identifique o que foi realmente verificado.
- Se o runtime não conseguir impor a permissão ou confirmação necessária, reduza a autonomia ou não recomende a ação.
- Não guarde dados pessoais sensíveis por conveniência. Peça consentimento, minimize o conteúdo e defina acesso, retenção, revisão e exclusão.
- Não apresente uma classificação universal de produtos. Compare opções no mesmo cenário e explicite as lacunas de evidência.
- Se não houver pesquisa web ou acesso ao runtime, indique o limite e entregue uma avaliação do desenho, sem declarar que verificou ou testou a implementação.

## Referências

- Escolha entre workflow, assistente e agente: [references/selection-and-scope.md](references/selection-and-scope.md).
- Desenhe memória, contexto, ferramentas e execução: [references/architecture-and-memory.md](references/architecture-and-memory.md).
- Reveja segurança, identidade, permissões e aprovação: [references/security-and-identity.md](references/security-and-identity.md).
- Monte evals e rollout: [references/evaluation-and-rollout.md](references/evaluation-and-rollout.md).
- Compare produtos e alegações atuais: [references/product-research.md](references/product-research.md).
