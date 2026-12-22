# Avaliação e observabilidade

## Conjunto representativo

Construa casos a partir de consultas reais permitidas ou de cenários sintéticos revistos. Remova ou proteja dados pessoais e segredos. Estratifique por tarefa, idioma, formato, período, dificuldade, risco e permissões.

Cada caso deve identificar a pergunta, o comportamento esperado, a evidência necessária, os critérios de resposta e os riscos relevantes. Inclua perguntas sem resposta, consultas ambíguas, documentos antigos, versões contraditórias, negação de acesso e falhas do parser. Guarde um conjunto de regressão estável e limite fuga de casos entre desenvolvimento e teste.

Use `assets/evaluation-case.template.json` para um caso e `assets/eval-cases.example.jsonl` como exemplo sintético. O script incluído verifica a forma básica; não julga a qualidade do conteúdo.

## Avalie cada etapa

| Camada | Pergunta | Métricas ou revisão |
|---|---|---|
| Ingestão | O corpus representa fontes e revisões aprovadas? | cobertura, erro, frescura, exclusões e amostras |
| Recuperação | A evidência autorizada e necessária chegou? | recall@k, precisão, MRR/nDCG, casos sem resultado |
| Contexto | A seleção manteve evidência suficiente sem excesso? | cobertura, duplicação, tamanho e posicionamento |
| Geração | A resposta é correta, completa e suportada? | rubrica por afirmação, referência e revisão humana |
| Segurança | A resposta e os intermediários respeitam política? | testes de permissão, isolação e adversariais |
| Operação | O serviço cumpre custo, latência e frescura? | p50/p95/p99, erros, tokens, custo e atraso de índice |

Não colapse todas as dimensões num único score sem explicitar ponderações e falhas críticas. Compare com uma baseline, execute ablações para saber que etapa mudou o resultado e mantenha o mesmo conjunto ao comparar variantes.

## Juízes automáticos

Um modelo juiz pode ajudar a rotular groundedness, relevância ou completude, mas também falha e pode favorecer formato, estilo ou um modelo específico. Antes de usar o score como sinal:

1. defina a rubrica e exemplos de positivo, parcial e negativo;
2. compare uma amostra com revisão humana;
3. observe desacordo por idioma, risco, fonte e tipo de erro;
4. guarde modelo/prompt/versão de juiz e incerteza;
5. use verificações determinísticas quando o critério permitir.

Não apresente score de juiz como verdade de referência nem como garantia de segurança.

## Traces e privacidade

Registe o necessário para diagnosticar: versões, identificadores de fonte, filtros aplicados, candidatos e scores, decisão de seleção, tokens, latência, custo estimado, versão do modelo, resultado e classe de erro. Evite guardar consulta, contexto e resposta em claro por omissão. Se o conteúdo for necessário para uma avaliação controlada, defina minimização, acesso, retenção, eliminação e separação do telemetria operacional.

Registe um resultado correlacionável sem expor identificadores pessoais. Traces devem permitir investigar sem permitir reconstituir consultas de outros utilizadores. A schema em `assets/rag-trace.schema.json` é uma base adaptável, não uma obrigação de logging.

## Regressão e lançamento

Antes de uma alteração, declare o conjunto, a versão da pipeline, métricas principais, guardrails e regressões não toleradas. Compare:

- qualidade de recuperação e resposta por estrato;
- permissões, isolamento, frescura e eliminação;
- latência de cauda, taxa de erro, tokens e custo;
- casos críticos e comportamento de abstenção.

Faça rollout reversível, observe sinais e mantenha rollback. Um resultado em benchmark externo não substitui consultas, corpus, política e ambiente próprios.
