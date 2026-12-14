# IA na produção visual

**Pergunta que esta referência responde:** quem ou o que garante que o número do gráfico é o número dos dados?

## 1. Princípio

Use IA para traduzir intenção em especificação, escrever código, criticar renderizações e redigir rascunhos. Mantenha o cálculo numa camada governada, a geração gráfica num renderizador determinístico e a responsabilidade final com uma pessoa.

Modelos generativos reduzem muito o custo de esboçar gráficos e painéis. Isso aumenta a distância entre uma imagem plausível e um número fiel. O gargalo passa a ser a especificação, a verificação e o julgamento editorial.

## 2. O que não fazer

- **Gerar gráfico com dados reais por modelo de imagem que produz pixels.** Benchmarks recentes sobre gráficos (por exemplo, arXiv:2510.05091, StructT2IBench) avaliam justamente a precisão factual desses geradores, que é limitada nesse modo. Confira a versão e os números antes de citar (`10-estado-2026-e-verificacao.md`).
- **Pedir ao modelo que descreva apenas a imagem** quando a tabela de origem está disponível. Dê a tabela junto.
- **Aceitar a narrativa do modelo como análise.** Ela é um rascunho a ser conferido.
- **Usar o mesmo modelo para gerar e criticar sem critério independente.** Erros se correlacionam; a crítica herda os pontos cegos do gerador.

## 3. Pipeline recomendado

1. **Especificação:** código ou gramática declarativa (`02-escolha-de-visualizacao.md`), com dados versionados.
2. **Renderização determinística** a partir dos dados. Mesmo dado e mesma especificação geram o mesmo gráfico.
3. **Crítica visual:** checagem geométrica (sobreposição, corte, eixos, contraste) e crítica por modelo visão-linguagem independente ou por revisão humana.
4. **Ciclo de correção** com registro do que mudou e por quê.
5. **Revisão humana da tabela agregada** antes de ler a narrativa.

## 4. Como modelos leem gráficos

Um preprint de 2026 (arXiv:2604.08959, "How Do LLMs See Charts?") compara como pessoas e modelos de linguagem interpretam gráficos. Os modelos tenderam a enumerar estruturas e a usar interpretação padronizada, com pouca avaliação crítica da validade do que o gráfico mostra. Trate como sinal, não como prova (status em `10-estado-2026-e-verificacao.md`).

## 5. Alucinação em textos sobre gráficos

- **Intrínseca:** o texto contradiz ou não se sustenta na entrada. Ex.: o título diz "cresceu" e a série cai.
- **Extrínseca:** o texto afirma algo que nem a entrada sustenta nem refuta, como causas externas. A distinção aparece em Bang et al. (2025, HalluLens), conferir a versão.

**Mitigação:**

1. separe, frase por frase, as afirmações derivadas dos dados e as interpretações externas (L4 em `05-cor-e-acessibilidade.md`);
2. confira todo número contra a tabela com `scripts/check_numeric_claims.py`;
3. marque as causas como hipótese ou remova-as.

## 6. Cascatas em fluxos com vários agentes

Quando um agente consulta, outro desenha e outro narra, um erro inicial se propaga e pode se reforçar. Modelos de propagação de alucinação em redes de agentes (2026, preprints) indicam que afirmações sem suporte podem convergir em consenso aparente.

**Regra:** nenhum agente consome a narrativa de outro sem reconferência direta contra a tabela certificada.

## 7. Rendição cognitiva

Gráficos bem formatados e textos fluentes reduzem os sinais que antes alertavam o revisor. Shaw e Nave (2026, preprint SSRN, não revisado por pares) descrevem a adoção de saídas de IA com pouco escrutínio, com confiança que pode subir mesmo quando a resposta está errada. Os experimentos citados têm N = 1.372.

**Protocolo:** o revisor escreve a sua hipótese sobre a tabela antes de ler a narrativa da IA. Depois compara.

## 8. Os sete portões antes da entrega

Qualquer agente que construa gráficos ou painéis para uso humano ou institucional passa por estes portões antes de liberar a peça para revisão humana.

| # | Portão | Critério verificável | Como testar |
|---|---|---|---|
| 1 | Semântica certificada | Métricas, granularidades, junções e permissões vêm de objetos versionados; SQL livre não auditado é bloqueado | Inspeção da consulta; known-answer evals |
| 2 | Validação estrutural | Especificação válida (no schema da gramática usada) ou script sem erros; valores ausentes tratados explicitamente | Validador da gramática; execução limpa |
| 3 | Auditoria numérica cruzada | Todo número citado em título e anotação bate com a tabela renderizada, dentro da precisão declarada | `scripts/check_numeric_claims.py` |
| 4 | Segregação de inferências | Causas e contexto externo são removidos ou marcados como hipótese | Revisão frase por frase |
| 5 | Crítica visual renderizada | Sem sobreposição ou corte de rótulos, eixos bem formados, base zero em barras, contraste mínimo | Render em navegador ou imagem; `scripts/contrast_check.py`; revisão humana |
| 6 | Teste de interação | Filtros, seleções e tooltips atualizam o que deveriam, sem erro de estado | Roteiro de testes automatizados ou manuais |
| 7 | Proveniência completa | Consulta ou código, versão do modelo semântico, data de extração, n, registros excluídos, aviso de geração assistida, responsável humano | `assets/nota-de-proveniencia.template.md` |

Portões 6 e 5 podem ser automatizados. Portões 4 e 7 exigem revisão humana.

## 9. Transparência e regras

Sistemas que geram conteúdo sintético podem ter obrigações de marcação e de rotulagem. Textos de interesse público gerados ou manipulados por IA podem exigir responsabilidade editorial humana. As regras variam por país e setor. Confira a regulação aplicável e o texto oficial vigente (`10-estado-2026-e-verificacao.md`). Esta skill não faz parecer jurídico.

## 10. Limites

- Mesmo pipelines determinísticos apresentam erro residual em tarefas complexas. Não trate a aprovação nos portões como garantia de exatidão.
- Camadas semânticas têm avaliações feitas majoritariamente por fornecedores. Teste na sua pilha antes de confiar.
- A crítica por VLM reduz, mas não elimina, falhas de leitura.

## 11. Checklist

- [ ] Nenhum gráfico factual foi gerado por modelo de pixels.
- [ ] Os sete portões foram executados e registrados.
- [ ] Um revisor humano assinou a tabela antes da narrativa.
- [ ] Os números foram verificados por script ou por inspeção.
- [ ] A nota de proveniência indica a geração assistida e o responsável.
