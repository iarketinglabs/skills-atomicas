# Âmbito e arquitetura de RAG

## Comece pelo trabalho do utilizador

Descreva a consulta, a resposta esperada, a fonte de verdade e o efeito de um erro. Distingua:

- **conhecimento documental** que muda fora dos parâmetros do modelo;
- **estado estruturado** que requer filtros, joins, cálculo ou consistência transacional;
- **pesquisa e descoberta** em que apresentar resultados é suficiente;
- **raciocínio em vários passos** que pode exigir consultas sucessivas e avaliação de cada chamada;
- **conhecimento estável** que não precisa de uma recuperação externa por pedido.

RAG é uma possibilidade quando a resposta depende de evidência externa selecionável por consulta. Não use RAG para substituir uma API autoritativa, motor de regras ou cálculo determinístico quando esses meios respondem melhor.

## Escolha a fronteira mínima

| Necessidade observada | Caminho inicial a avaliar | Verificação necessária |
|---|---|---|
| Localizar páginas ou documentos | pesquisa lexical ou pesquisa do produto | qualidade de ranking e navegação |
| Responder sobre passagens de texto | recuperação seguida de geração | cobertura, suporte e abstenção |
| Obter valores ou agregações estruturadas | consulta tipada à fonte de dados | autorização, semântica e precisão |
| Responder com um corpus pequeno e estável | contexto selecionado ou resumo curado | custo, limite e atualização |
| Resolver várias perguntas ligadas | recuperação iterativa ou workflow explícito | utilidade de cada passo, custo e limite de chamadas |
| Produzir informação de risco elevado | fonte validada e fluxo com controlo humano | evidência, autoridade e critério de escalonamento |

Uma arquitetura pode combinar pesquisa documental e consultas estruturadas. Torne explícito qual componente é autoritativo para cada afirmação.

## Requisitos para comparar alternativas

Registe uma unidade observável para cada requisito:

- qualidade da resposta e classes de erro toleráveis;
- cobertura das consultas e comportamento quando o corpus não contém resposta;
- frescura máxima e tempo de propagação de alterações ou revogações;
- p50/p95/p99 de latência, concorrência e disponibilidade;
- volume, crescimento, formatos, idiomas e frequência de reindexação;
- filtros de acesso, isolamento entre organizações, residência e retenção;
- custo de ingestão, armazenamento, consulta, reranking, geração e avaliação;
- complexidade operacional, dependências e capacidade da equipa.

Não transforme preferências como “usar embeddings” ou “precisa de RAG” em requisitos antes de validar o problema.

## Desenho de referência

Um percurso comum é:

1. receber consulta e identidade autenticada;
2. validar entrada e determinar escopo/autorizações;
3. aplicar filtros de acesso e procurar candidatos;
4. ordenar, remover duplicados e selecionar evidência dentro de um orçamento;
5. gerar resposta com instruções que marcam o contexto como dados não confiáveis;
6. verificar suporte, referências, formato e ações propostas;
7. devolver resposta, evidência acessível e estado observável.

O percurso de ingestão corre em separado: fonte aprovada → parsing → normalização → unidades recuperáveis com proveniência e ACL → indexação → validação → disponibilização. As alterações do índice e da fonte precisam de uma política explícita para falhas parciais.

## Decisões e reversibilidade

Registe a decisão, alternativas, evidência e pressupostos. Prefira uma fatia representativa e reversível. Antes de indexar um corpus inteiro, confirme:

- que as fontes e respetivos direitos foram aprovados;
- que a política de acesso é transportada para cada unidade recuperável;
- que existe um conjunto de consultas para comparar a baseline;
- que eliminação, reindexação e rollback são praticáveis;
- que o limite de custo e a capacidade operacional são conhecidos.

Uma prova de conceito valida hipóteses num conjunto limitado; não comprova desempenho, segurança ou custo de produção.
