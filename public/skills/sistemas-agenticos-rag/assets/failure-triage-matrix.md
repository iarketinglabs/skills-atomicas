# Triagem de falhas RAG

| Sintoma | Primeira hipótese | Evidência a recolher | Próxima ação |
|---|---|---|---|
| Resposta não encontra um facto presente | parsing, versão, filtro ou recall | fonte/revisão, texto extraído, candidatos e filtros | validar ingestão e acesso; só depois comparar recuperação |
| Código ou nome exato não aparece | pesquisa lexical ou normalização | consulta original, tokens e ranking lexical/denso | testar correspondência lexical e híbrida com o mesmo conjunto |
| Chunks relevantes aparecem tarde | ranking, duplicação ou metadado | pool completa, ranking antes/depois e diversidade | ajustar fusão/reranking; medir recall e ranking separados |
| Resposta ignora evidência correta | seleção, posição, contexto contraditório ou geração | contexto efetivamente enviado e citações | remover ruído, testar ordem/volume, reforçar contrato de suporte |
| Citação não sustenta a frase | atribuição decorativa ou localização errada | afirmação, revisão, passagem e vínculo da citação | validação por afirmação e teste de citação |
| Resposta atual usa versão antiga | índice, cache ou regra temporal | revisão de origem, estado de chunk, cache e timestamps | reconciliar ciclo de vida e invalidar cópias obsoletas |
| Conteúdo aparece a utilizador sem acesso | autorização ou isolamento | identidade, política, filtro, etapa em que foi aplicado, logs | conter exposição, corrigir fronteira e avaliar impacto/cópias |
| Conteúdo recuperado altera instruções | injeção indireta | fonte, chunks, prompt e ações tentadas | tratar contexto como dado não confiável; testar defesa e ferramentas |
| Resposta inventa informação ausente | abstenção ou limiar mal calibrado | candidatos, suporte e decisão do modelo | adicionar caso negativo e calibrar comportamento de abstenção |
| Latência/custo aumentou | candidatos, reranking, contexto, retries ou cache | distribuição por etapa, p95/p99, tokens e versão | localizar componente; comparar qualidade antes de reduzir capacidade |

Preserve evidência necessária sem copiar conteúdo sensível para canais não autorizados. Corrija primeiro a etapa causal provável e volte a executar casos de regressão representativos.
