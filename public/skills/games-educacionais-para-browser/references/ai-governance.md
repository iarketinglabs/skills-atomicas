# IA na produção e no jogo

Use esta referência ao escolher tarefas de IA, gerar ou transformar conteúdo e ativos, introduzir inferência em runtime ou avaliar custo e qualidade. Trate o modelo como dependência sujeita a erro, mudança de termos, falha e indisponibilidade.

## Separe os modos

### IA durante a produção

A IA pode apoiar rascunhos de código, diálogos, explicações, perguntas, imagens, modelos 3D, áudio, documentação ou casos de teste. Para cada tarefa, especifique o que a saída precisa cumprir e inclua revisão adequada ao risco:

- correção do conteúdo e alinhamento ao objetivo;
- integridade de código, segurança, funcionamento no browser e regressões;
- coerência visual, formato, peso, acessibilidade e legibilidade;
- origem, termos do modelo, licença do código ou ativo, dependências, atribuição e direitos de distribuição.

Registe ferramenta/modelo e versão, entrada relevante, data, saída escolhida, alterações humanas, licenças consultadas, avaliador e aprovação. A disponibilidade pública de um modelo ou ativo não prova licença comercial nem direitos de redistribuição. Separe os termos de código, pesos, dados, dependências e saídas. Não reutilize marcas, personagens, vozes ou semelhanças sem autorização aplicável.

Meça tempo até primeira saída utilizável, retrabalho, falhas, qualidade, compatibilidade e custo total. Compare a mesma tarefa com e sem IA, sob critérios iguais, antes de atribuir ganho à ferramenta. Produtividade e qualidade final são dimensões diferentes.

### IA durante o jogo

Inclua inferência em runtime apenas quando a resposta gerada for necessária à aprendizagem ou à experiência e as regras determinísticas não satisfizerem o mesmo trabalho. Documente:

- papel da IA, utilizadores e entradas que pode receber;
- latência e qualidade toleráveis, orçamento por sessão e disponibilidade;
- dados enviados, retenção, localização, controlo e política aplicável;
- como validar factualidade, segurança, estilo e conteúdo inadequado;
- fallback sem modelo/rede, timeout, limite de repetição e caminho de saída;
- como manter objetivos, pontuação, física e avaliação consistentes apesar de texto variável.

Não envie identificadores ou dados pessoais ao modelo sem necessidade, autorização, fundamento e controlos definidos para o contexto. Para crianças ou outros públicos vulneráveis, envolva responsáveis pelo produto, privacidade e conteúdo, e confirme as regras aplicáveis com especialistas competentes. Não transforme orientação geral em parecer jurídico.

Se a resposta da IA não for essencial, ofereça um modo sem IA. Para inferência local, teste download, memória, latência, qualidade e compatibilidade no dispositivo-alvo. Para serviço remoto, teste rede, limites, custo, falha e privacidade. Não presuma que execução local é gratuita, privada em todos os sentidos ou rápida.

## Avalie qualquer alegação

Defina uma hipótese e um método antes de medir. Compare baseline e versão assistida na mesma tarefa. Registe custo de inferência, correção, seleção, integração e suporte. Para IA que gera conteúdos de aprendizagem, confira afirmações com fontes de domínio e mantenha revisão editorial.

Não confunda um modelo funcional num protótipo com suporte universal. Não prometa que IA torna o desenvolvimento mais barato, rápido ou melhor sem dados do próprio fluxo.

## Leituras técnicas

- [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/): inferência no browser; consulte providers e requisitos vigentes.
- [Transformers.js](https://huggingface.co/docs/transformers.js/index): modelos no browser; confirme tamanho, tarefa, backend, licença e compatibilidade do modelo concreto.
- Consulte os termos e licenças oficiais do fornecedor, modelo e dependências no momento de uso. A página de uma ferramenta não resolve os direitos de todos os componentes ou saídas.

Veja [primary-sources.md](primary-sources.md) para limites de generalização e [evaluation-accessibility.md](evaluation-accessibility.md) para métricas distintas.
