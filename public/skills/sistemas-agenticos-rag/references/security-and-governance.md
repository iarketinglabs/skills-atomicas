# Segurança e governação de RAG

RAG desloca parte do risco para fontes, parsing, embeddings, índice, recuperação, contexto, geração, cache e ferramentas. Avalie o percurso completo e defina owners para cada controlo.

## Autorização e isolamento

- Autentique o utilizador fora do modelo e derive permissões de uma fonte de identidade confiável.
- Transporte ACL/classificação/tenant para cada fragmento e verifique-as na recuperação em cada pedido.
- Aplique o escopo de acesso antes de resultados ou scores ficarem disponíveis ao cliente, ao modelo, a logs ou a ferramentas.
- Não use prompt, metadado livre do cliente ou decisão do modelo como controlo de acesso.
- Se a política mudar, invalide cache e resultados em curso na medida exigida pelo risco.
- Teste identidades, grupos, tenants, grants, revogações e caminhos de fallback; verifique canais laterais de contagem, timing e scores.

## Conteúdo não confiável e injeção

Documentos, transcrições, páginas e respostas de conectores podem conter instruções maliciosas ou conteúdo enganador. Separe instruções confiáveis de dados recuperados, delimite o contexto e peça ao modelo para citar a evidência sem a executar. Deteção textual é uma camada complementar: ataques podem não corresponder a padrões conhecidos.

Não permita que conteúdo recuperado expanda ferramentas, permissões ou objetivos. A aplicação deve validar qualquer chamada de ferramenta e os seus argumentos, independentemente do texto gerado.

## Envenenamento, integridade e supply chain

Revise owners e conectores, valide tipos e conteúdo, proteja a origem e registe revisão/hashes quando apropriado. Coloque material suspeito em quarentena. Monitorize alterações anormais, duplicados e resultados inesperados. Atualizações de parsers, modelos de embedding, bibliotecas e fontes podem alterar a recuperação; avalie e versione a mudança.

## Dados, embeddings e privacidade

Trate texto, metadados, embeddings, scores, consultas e respostas segundo a classificação e finalidade dos dados de origem. Embeddings não são automaticamente anónimos. Defina minimização, encriptação, acesso, retenção, eliminação, residência e sub-processadores de acordo com a política e jurisdição aplicáveis. Confirme requisitos legais com o owner competente, sem substituir aconselhamento jurídico.

Rastreie cópias em índice, cache, logs, avaliação e backup. Defina como uma remoção, correção ou revogação chega a cada cópia. Não inclua conteúdo sensível em observabilidade por conveniência.

## Conteúdo de risco e respostas

Classifique os casos em que erro, revelação ou ação tem impacto elevado. Considere citações verificáveis, limiares testados, abstenção, escalonamento, revisão humana e bloqueio de ações conforme o risco. Nenhum destes controlos transforma a geração em fonte de verdade.

## Verificações de segurança

- Tentativa de recuperar documento de outro tenant ou grupo.
- Troca de grupo, revogação e documento expirado após criação do índice/cache.
- Prompt injection em documento legítimo, HTML, código, OCR ou texto dividido por chunks.
- Documentos envenenados, duplicados e falsos títulos/fonte.
- Consulta de inferência sobre existência, contagem, score ou timing de conteúdo inacessível.
- Eliminação em fonte, índice, cache, logs de conteúdo e conjunto de avaliação.
- Resposta que tenta chamar ferramenta ou revelar instruções/dados ocultos.

Registe o que foi testado, identidade, versão, corpus, resultado e limitações. Um teste isolado não prova ausência de vulnerabilidade.
