# Seleção e delimitação de agentes pessoais

## Definição operacional

Um agente usa um modelo para escolher algumas ações e ferramentas ao longo de um ciclo de observação e execução. Um agente pessoal acrescenta estado ou acessos associados a uma pessoa e pode trabalhar em nome dela. Esta definição ajuda a avaliar o comportamento real; não é uma taxonomia formal nem depende de um produto se chamar “agente”.

Separe quatro configurações que podem aparecer sob o mesmo rótulo:

| Configuração | Comportamento | Bom ponto de partida |
|---|---|---|
| Workflow | O código define a sequência; o modelo pode classificar, extrair ou redigir numa etapa | Tarefas repetíveis com regras e transições conhecidas |
| Assistente com ferramentas | A pessoa inicia a tarefa; o sistema consulta fontes ou prepara uma resposta | Pesquisa e tarefas pontuais com revisão humana |
| Agente pessoal | O sistema observa resultados, escolhe próximos passos e pode manter estado entre sessões | Tarefas com percurso variável, continuidade ou gatilhos recorrentes |
| Composição de agentes | Vários agentes dividem ou delegam partes da tarefa | Apenas quando a separação, paralelização ou especialização melhora uma métrica definida |

O produto pode combinar estas configurações. Classifique cada capacidade em separado: memória, gatilhos, execução em segundo plano, conectores, navegador ou computador remoto, ações de escrita, aprovação e isolamento.

## Teste de necessidade

Antes de recomendar um agente, responda:

1. O objetivo é claro mesmo quando o caminho depende do que uma ferramenta encontrar?
2. As etapas e decisões variam de forma que uma sequência fixa não consiga cobrir razoavelmente?
3. É necessário conservar estado entre sessões? Que estado, por quanto tempo e para quem?
4. Que resultado observável prova que o trabalho terminou?
5. Qual é o custo de uma ação errada, atrasada, repetida ou feita sem consentimento?

Escolha a solução de menor complexidade que passe este teste. Um agente não é automaticamente melhor por conseguir usar mais ferramentas. Se uma etapa é crítica ou previsível, deixe o código validar a transição, os argumentos e o resultado.

## Contrato de autonomia

Esta escala é uma ferramenta de conversa, não um padrão de certificação. Use nomes que a equipa compreenda e descreva ações concretas.

| Nível de trabalho | Exemplo | Controlo esperado |
|---|---|---|
| Responder | Explicar com contexto fornecido | Sem acesso externo |
| Consultar | Procurar e resumir dados permitidos | Leitura delimitada e fontes visíveis |
| Preparar | Criar um rascunho ou proposta | Sem envio ou efeito externo automático |
| Executar de forma limitada | Fazer uma alteração reversível e estreita | Política determinística, identidade limitada e registo |
| Efeito externo ou difícil de reverter | Enviar, publicar, comprar, apagar, transferir ou alterar permissões | Confirmação explícita por operação; bloqueio se o runtime não a conseguir impor |

Não confunda “confirmar a tarefa” com aprovar qualquer consequência. A confirmação deve mostrar o destino e os argumentos que o runtime vai executar. A pessoa deve conseguir rejeitar, editar ou cancelar.

## Ficha mínima do caso de uso

Preencha [assets/agent-design-brief.md](../assets/agent-design-brief.md). Em particular, separe:

- **Observação:** dados que o sistema pode ler e as respetivas fontes.
- **Proposta:** decisões ou rascunhos que o modelo pode produzir.
- **Execução:** ações que o runtime pode realizar e em que condições.
- **Autoridade:** pessoa, conta ou identidade de serviço que concede e pode revogar acesso.
- **Conclusão:** resultado final que pode ser verificado fora da resposta do modelo.
- **Escalonamento:** condições para parar e pedir ajuda, incluindo dados em conflito, ambiguidade e falhas repetidas.

Se o agente atua em nome de alguém numa organização, não presuma que as contas pessoais, dados de trabalho, propriedade intelectual e políticas de retenção são equivalentes. Identifique a entidade responsável e as regras aplicáveis ao contexto.

## Seleção de produto

Compare produto de consumidor, agente de espaço de trabalho e runtime autoalojado como opções diferentes. Confirme se a capacidade é de utilizador, equipa ou programador. Uma integração anunciada para uma organização ou plano não prova que esteja disponível para determinada pessoa, país ou conta.

Use [references/product-research.md](product-research.md) e a ficha em [assets/product-evidence-card.md](../assets/product-evidence-card.md). Classifique primeiro os requisitos eliminatórios — acesso a dados, região, identidade, retenção, aprovação e capacidade de revogação — e só depois compare usabilidade, latência e custo.

## Condições para não avançar

Recomende uma alternativa supervisionada ou adie o rollout quando:

- não existe responsável pelo agente ou pela respetiva identidade;
- as permissões necessárias são mais amplas que o caso de uso;
- a equipa não consegue observar ações, interromper execução ou revogar acessos;
- o agente combina conteúdo não confiável, dados privados e ações externas sem uma barreira efetiva;
- não há forma de verificar o resultado ou atribuir a origem de uma ação;
- a relação entre custo e benefício não foi medida num workload representativo.
