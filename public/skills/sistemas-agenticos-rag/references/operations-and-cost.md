# Operação, desempenho, custo e recuperação

## Objetivos de serviço

Defina SLOs a partir da experiência e do risco, não de defaults de fornecedor. Meça qualidade e disponibilidade junto com latência de cauda, frescura e custo. Separe tempos de autenticação, recuperação, reranking, geração e pós-validação.

Registe p50/p95/p99, timeout, erros, consultas sem resultado, atraso de ingestão, estado de índice, tokens, custo estimado e falhas por etapa. Faça agregação por versão e estrato sem publicar dados que identifiquem utilizadores.

## Custo por pedido e por ciclo de vida

Conte custos de conectores, parsing/OCR, embeddings, indexação, armazenamento, pesquisa, reranking, chamadas de geração, avaliação, logs e reindexação. Meça sobre a mesma carga consultas de desenvolvimento e produção. Otimizar custo por resposta sem medir cobertura, suporte e frescura pode trocar qualidade por preço sem tornar isso visível.

Escolha uma ordem de otimização guiada pela falha:

1. eliminar documentos ou candidatos irrelevantes;
2. corrigir parsing, filtros e recall;
3. limitar reranking e contexto ao benefício observado;
4. reduzir chamadas repetidas e usar cache apenas quando política e frescura permitirem;
5. selecionar capacidade/modelo por tarefa e nível de risco.

## Cache

Identifique a chave completa necessária para separar utilizador/tenant, política, consulta normalizada, versão do índice, versão do modelo e versão do prompt. Uma chave incompleta pode reutilizar resposta entre utilizadores ou revisões. Defina expiração e invalidação após alteração, exclusão, revogação ou atualização de fontes. Nunca use cache para contornar autorização.

## Falhas e degradação

Defina comportamento para fonte indisponível, índice degradado, timeout de reranker, limite de geração, erro de parsing e serviço de identidade indisponível. O fallback deve manter a fronteira de acesso e não inventar evidência. Uma pesquisa direta, resposta curta com aviso, tentativa posterior ou escalonamento podem ser opções; selecione por risco e teste.

Limite retries e chamadas agênticas, faça retries idempotentes e inclua timeout/circuit breaker apropriados à stack. Não repita uma ação externa que possa ter sido executada sem verificar o resultado.

## Reindexação e rollback

Versione corpus, esquema, parser, chunking, embedding e configuração de pesquisa. Reprocesse em ambiente ou índice isolado quando possível, compare casos e métricas, publique com troca controlada e mantenha caminho de rollback. Registe custo e tempo de reconstrução, estado de exclusões e diferenças de contagem.

## Controlo operacional

- monitorizar freshness lag, filas, falhas e estado do índice;
- amostrar queries e respostas com acesso controlado e retenção limitada;
- alertar regressões relevantes por classe de consulta e versão;
- testar restore, reindexação, revogação e eliminação;
- rever alterações de fornecedor, limites, modelos e licenças;
- manter runbook, owner, critérios de rollback e comunicação de incidentes.
