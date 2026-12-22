# Evidência, leituras e limites

## Princípios de evidência

Estudos de RAG cobrem corpora, modelos, tarefas e métricas diferentes. Use a literatura para orientar hipóteses e alternativas; não generalize uma percentagem ou ranking de benchmark sem reproduzir condições e verificar a fonte primária.

As referências abaixo apoiam conceitos ou riscos específicos. Não estabelecem um desenho universal:

- Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks* (2020): formulação original que combina memória paramétrica e não paramétrica. [arXiv:2005.11401](https://arxiv.org/abs/2005.11401)
- Liu et al., *Lost in the Middle: How Language Models Use Long Contexts* (TACL 2024): resultados em tarefas e modelos estudados mostram que posição e comprimento do contexto podem alterar o uso da evidência. Não implica que todos os modelos atuais falhem do mesmo modo. [arXiv:2307.03172](https://arxiv.org/abs/2307.03172)
- OWASP, *RAG Security Cheat Sheet*: controlos práticos para ingestão, embeddings, armazenamento, recuperação, geração, saída e ferramentas. É orientação em evolução; confirme a versão e adapte os controlos ao risco. [RAG Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html)
- OWASP GenAI Security Project, *LLM09:2026 Vector and Embedding Weaknesses*: riscos associados a pesquisa vetorial, incluindo isolamento e inferência sobre índices. Consulte a taxonomia atual e os limites de âmbito. [LLM09:2026](https://genai.owasp.org/llm2026/llm092026-vector-and-embedding-weaknesses/)
- Microsoft Learn, *RAG solution end-to-end evaluation*: exemplo de decomposição de avaliação; é orientação de um fornecedor e não uma prescrição de stack. [Evaluation phase](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-llm-evaluation-phase)

Links consultados em 2026-12-22. Verifique alterações antes de usar afirmações sobre versões, métricas, ferramentas ou ameaças atuais. Para uma decisão importante, procure a publicação primária e registe data, corpus, tarefa, baseline e limites.

## Limites metodológicos

- Correlação entre uma técnica e um score num benchmark não identifica causa nem garante ganho no sistema alvo.
- Benchmarks, versões de modelos e métodos de avaliação podem não ser comparáveis.
- LLM-as-judge é uma medição com erro e deve ser calibrada com revisão humana.
- Recall, groundedness, correção e utilidade medem dimensões diferentes.
- Um sucesso de qualidade não demonstra isolamento, privacidade ou resistência a ataques.
- Logs e traces observam eventos registados; não provam que eventos não registados nunca ocorreram.
