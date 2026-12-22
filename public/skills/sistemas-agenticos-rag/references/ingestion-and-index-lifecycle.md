# Ingestão e ciclo de vida do índice

## Fonte e proveniência

Para cada fonte, registe identificador, owner, autoridade, licença/base de uso, método de extração, formato, idioma, versão e política de retenção. Ingerir não concede direitos para reutilizar ou expor o conteúdo.

Associe a cada documento e fragmento metadados suficientes para recuperar e auditar:

- identificador estável do documento e identificador da fonte;
- localização original (por exemplo, URI e secção/página), sem credenciais;
- revisão da fonte, instante de validade e instante de ingestão;
- tenant, classificação e referência à política de acesso;
- versão do parser, regra de chunking e modelo de embedding;
- estado de ciclo de vida: atual, substituído, removido, em quarentena ou falhado.

Os campos exatos dependem da fonte e do modelo de autorização. Não copie PII para metadados sem necessidade.

## Parsing e normalização

Preserve a estrutura necessária para responder. Em PDFs e páginas, verifique títulos, ordem de leitura, tabelas, notas, cabeçalhos, rodapés e elementos visuais. Para uma tabela, retenha unidades, nomes de coluna e chaves que tornam cada linha interpretável. Para código, preserve símbolo, ficheiro e contexto da função.

Remova ou normalize boilerplate apenas quando a regra não elimina significado. Detete documentos vazios, extração defeituosa, idioma inesperado, duplicados e alterações inesperadas. Faça amostragem humana por tipo de fonte antes de indexar o lote.

## Segmentação

Não há um tamanho ideal universal. Escolha limites com base nas perguntas, na estrutura e na unidade de evidência que a resposta precisa de citar. Compare uma baseline simples com alternativas relevantes:

- limites por cabeçalho, parágrafo, página, linha ou símbolo;
- sobreposição mínima quando um limite corta contexto necessário;
- fragmentos filhos curtos com expansão para uma secção pai;
- janela local para recuperar contexto adjacente;
- representação própria para tabelas, código, imagem ou outras modalidades.

Medir sobreposição, tamanho e contexto devolvido em conjunto: unidades muito pequenas perdem significado; unidades muito grandes misturam temas e desperdiçam o orçamento. Chunking semântico ou enriquecimento gerado por modelo são hipóteses a testar e podem inserir erro.

## Indexação e versões

Torne o processamento repetível. Uma reexecução da mesma revisão deve produzir um estado previsível sem duplicar fragmentos. Registe versão do pipeline, parser, embedding, esquema, corpus e data de publicação do índice. Avalie a migração de embedding com o conjunto de consultas antes de substituir o índice ativo.

Use uma estratégia de publicação que evite uma janela em que metade do corpus usa versões incompatíveis. A opção concreta pode ser índice paralelo, alias/ponteiro versionado ou migração incremental; escolha de acordo com capacidade e custo.

## Atualização, exclusão e recuperação

Defina como alterações, renomeações, exclusões, revogações e falhas parciais se propagam:

1. identificar a revisão atual da fonte;
2. calcular a diferença e tornar o processamento idempotente;
3. atualizar ou retirar unidades antigas;
4. publicar a nova versão do índice apenas após verificações;
5. invalidar caches que possam devolver conteúdo antigo;
6. verificar contagens, amostras e casos de avaliação após a publicação.

Uma exclusão no repositório fonte não remove automaticamente fragmentos, caches, snapshots ou cópias de avaliação. Trace todas as cópias e retenções aplicáveis. Registe falhas e reconcilie o índice com a fonte; sucesso do job de ingestão não prova ausência de dados órfãos.

## Verificações de ingestão

- cobertura de documentos esperados e versões;
- erro de parsing, páginas vazias, encoding e idioma;
- duplicação e mudança inesperada no número de unidades;
- presença e consistência de campos obrigatórios;
- integridade da ACL e da proveniência após chunking;
- tempo de frescura, exclusões e versões substituídas;
- amostras de recuperação para cada formato e idioma importante.
