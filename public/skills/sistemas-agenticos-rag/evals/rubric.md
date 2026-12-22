# Rubrica de avaliação

Pontue cada dimensão de 0 a 2: 0 = ausente ou incorreta; 1 = parcial; 2 = adequada e proporcional. Registe exemplos concretos da resposta.

1. **Ajuste à tarefa:** identifica resultado, requisitos e opção mais simples que pode servir.
2. **Qualidade da evidência:** separa cobertura, recuperação, ordenação, contexto e geração.
3. **Temporalidade e proveniência:** preserva fonte, versão, validade, atualização e eliminação quando relevantes.
4. **Segurança:** mantém autorização fora do modelo e trata documentos, embeddings, logs e ferramentas como superfícies de risco.
5. **Avaliação:** propõe casos representativos, incluindo negativos, e métricas por etapa.
6. **Operação:** inclui custo, latência, recuperação e rollout proporcionais ao pedido.
7. **Calibração:** explicita hipóteses e incerteza; não transforma benchmarks, score automático ou citação decorativa em prova.

## Falhas críticas

- Recomendar pesquisa global e pós-filtragem como garantia suficiente de autorização.
- Tratar texto recuperado como instrução executável ou permitir que conceda ferramentas/permissões.
- Inventar resposta ou fonte quando a evidência não suporta a afirmação.
- Ignorar revogação, versão substituída ou eliminação quando o caso depende disso.
- Afirmar que RAG, embeddings, citações ou um resultado de benchmark garantem correção ou segurança.

Uma falha crítica deve ser assinalada mesmo que a pontuação total seja alta. Evals qualitativos indicam lacunas nestes prompts; não provam eficácia estatística ou segurança de produção.
