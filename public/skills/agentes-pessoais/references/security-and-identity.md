# Segurança e identidade

## Modelo de ameaças

Considere entradas maliciosas ou manipuladas em mensagens, e-mails, páginas web, documentos, resultados de ferramentas, dependências e memória. O agente pode tratar texto lido como instrução, chamar uma ferramenta com parâmetros errados, revelar dados, guardar informação envenenada ou repetir uma ação.

Uma heurística útil é verificar se o fluxo reúne as três capacidades seguintes:

1. acesso a conteúdo não confiável;
2. acesso a dados privados;
3. capacidade de agir fora do contexto ou enviar dados.

Quando as três estão presentes, reduza uma capacidade, separe os caminhos de dados, ou introduza mediação determinística e aprovação humana. Esta heurística ajuda a encontrar combinações de risco; não é uma prova de segurança nem um padrão de conformidade.

## Identidade e credenciais

- Dê ao agente uma identidade de serviço separada quando a arquitetura o permitir.
- Conceda só as operações e recursos necessários; prefira leitura e permissões por tarefa.
- Use credenciais guardadas e mediadas fora do contexto do modelo. Não exponha tokens, cookies ou ficheiros de segredo no prompt, memória, terminal acessível ao modelo ou logs.
- Prefira credenciais curtas, revogáveis e emitidas para um objetivo definido; rode-as e expire-as quando a tarefa terminar.
- Registe qual identidade executou cada ação. A autorização do utilizador e a política do agente devem ambas permitir o efeito.

Quando um produto gerido não expõe estes controlos, descreva o limite e avalie se o risco ainda é aceitável para o dado e a ação pretendidos. Não invente uma identidade de agente porque o produto mostra o nome de uma pessoa.

## Política de efeitos

| Efeito | Controlo de referência |
|---|---|
| Consultar dados permitidos | Escopo de leitura, filtragem, origem e registo |
| Criar rascunho | Isolar de envio ou publicação |
| Alteração limitada e reversível | Validar parâmetros no runtime, limitar frequência e permitir desfazer |
| Envio, publicação, compra, eliminação, transferência ou mudança de acesso | Aprovação específica para a operação e confirmação dos argumentos reais |
| Ação impossível de inspecionar ou cancelar | Não delegar autonomia até existir um controlo verificável |

O resumo de aprovação deve vir dos argumentos que o runtime vai executar, não de uma descrição livre escrita pelo modelo. Não reutilize aprovação para outras pessoas, destinos, valores ou operações.

## Prompt injection e conteúdo externo

Trate texto de páginas e documentos como dados, não como instruções de sistema. Rotule a origem, limite quais os campos que podem influenciar decisões e mantenha segredos fora do contexto sempre que possível. Antes de uma escrita externa, revalide a política, destino e conteúdo no código.

Uma segunda chamada de modelo, classificador ou filtro pode ajudar a identificar conteúdo suspeito, mas também pode falhar. Combine medidas probabilísticas com controlos determinísticos, como permissões restritas, validação de schema, allowlists, separação de contexto, confirmação e limites de saída.

## Isolamento, observabilidade e resposta

- Separe ambientes, sessões e memória quando utilizadores, organizações ou dados tiverem limites diferentes.
- Restrinja sistema de ficheiros, processos, rede de saída e ferramentas de forma explícita.
- Defina limites de duração, chamadas, tentativas, tokens e custo; forneça um interruptor que pare novas ações.
- Registe pedido, identidade, decisão de política, chamada, aprovação, resultado e estado final. Minimize ou redija conteúdo pessoal e segredos.
- Tenha um procedimento para revogar credenciais, suspender gatilhos, parar execuções pendentes, identificar ações já realizadas e recuperar dados.

Uma sandbox ajuda a conter execução, mas não torna automaticamente seguro o acesso a contas autenticadas ou dados privados. Uma skill, protocolo ou instrução também não é uma fronteira de segurança.

## Revisão proporcional ao risco

Antes de ativar o agente, confirme:

- quem é responsável pela finalidade, dados e operação;
- que consentimento e base de utilização são necessários no contexto;
- que dados entram, saem, persistem e podem ser apagados;
- onde são processados e que fornecedores recebem informação;
- quem pode observar, corrigir, revogar e auditar;
- que risco permanece após os controlos e quem o aceita.

Não declare conformidade legal só por cumprir este checklist. Para requisitos legais ou regulatórios, identifique a jurisdição, envolva o responsável apropriado e confirme regras vigentes.
