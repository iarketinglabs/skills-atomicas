# Recuperação, ordenação e composição do contexto

## Diagnostique antes de afinar

Para uma consulta falhada, verifique nesta ordem:

1. A evidência correta existe e está atual no corpus?
2. Foi extraída corretamente e ligada a metadados e permissões?
3. A consulta e os filtros permitem encontrar a evidência?
4. A evidência aparece entre os candidatos?
5. A ordenação põe evidência suficiente acima de distractores?
6. A composição do contexto preserva o necessário sem exceder limites?
7. A geração usa corretamente o contexto recebido?

Não tente corrigir uma fonte ausente com um modelo maior, nem use reranking para resolver falta de candidatos.

## Tipos de recuperação

- **Lexical/esparsa:** útil para termos, códigos, nomes, frases e correspondência explícita.
- **Densa/semântica:** útil quando consulta e evidência expressam conceitos com vocabulário diferente.
- **Estruturada:** filtros, campos e consultas tipadas para atributos com semântica formal.
- **Híbrida:** combinação de candidatos lexicais e densos quando a tarefa precisa de ambas as propriedades.
- **Grafo, navegação hierárquica ou pesquisa multimodal:** só quando relações, estrutura ou modalidade mudam de forma demonstrável a tarefa.

Uma combinação híbrida é uma candidata frequente, não uma regra. Compare-a com a baseline lexical e densa usando as mesmas consultas, permissões e corpus. Se fundir scores, normalize-os ou use fusão de rankings apropriada; escalas incompatíveis podem dominar o resultado.

## Consulta e recuperação

Normalize o necessário sem alterar entidades, datas, códigos, idioma ou intenção. Reescrita, expansão, decomposição, consulta hipotética e classificação podem ajudar certos casos, mas também podem remover restrições ou introduzir factos. Registe a consulta original e a transformação; desligue a etapa se não acrescentar valor observado.

Construa um conjunto de candidatos amplo o bastante para conter a resposta com frequência útil. Depois considere:

- filtros de acesso e estado temporal aplicados antes de conteúdo ser exposto;
- pesquisa em campos e fontes autorizadas;
- fusão de rankings;
- reranking numa pool que já tenha recall adequado;
- deduplicação e diversidade de fontes;
- expansão controlada para uma secção pai ou vizinhança;
- compressão que preserve a evidência e a localização original.

O reranker não recupera um documento que não entrou na pool. Um reranker LLM não é uma fronteira de segurança.

## Filtros e segurança

Derive o escopo do utilizador de identidade autenticada e política confiável. Não aceite tenant, grupo, classificação ou permissão fornecidos livremente na pergunta. Evite uma busca global seguida de pós-filtragem no cliente: resultados, contagens, scores e latência podem expor informação, e a filtragem pode deixar a resposta visível num log ou passo intermédio.

Teste acesso autorizado e negado, mudança de grupo, revogação, colisão de IDs, documentos sem ACL e caches partilhados. Confirme se a implementação do índice aplica o filtro durante a pesquisa ou usa uma arquitetura de isolamento adequada.

## Orçamento de contexto

Escolha top-k e tamanho a partir da avaliação, limite de contexto, latência e risco. Inclua somente evidência útil e diversidade necessária; preserve texto, localização, revisão e ACL. Remova duplicados, mas não elimine exceções ou caveats que mudam a resposta.

Não assuma que um modelo usa todo o contexto igualmente. Teste se a posição, a ordem, o tamanho e os distractores alteram a qualidade. Contexto longo pode ajudar cobertura e, ao mesmo tempo, piorar custo, distração e localização da evidência.

## Métricas úteis

- recall@k ou cobertura de evidência: a informação necessária chegou aos candidatos?
- MRR/nDCG ou ranking por relevância: a evidência importante foi ordenada cedo?
- taxa de resultado irrelevante/vazio, por classe de consulta;
- desempenho sob filtros de tenant e atributos seletivos;
- tokens de contexto, duplicação, latência e custo por consulta.

Métricas automáticas de relevância são aproximações. Inspecione exemplos, estratifique por tipo de consulta e compare com anotação humana quando o risco justificar.
