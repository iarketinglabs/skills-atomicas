# Dashboards e monitoramento

**Pergunta que esta referência responde:** quem usa este painel, para decidir o quê, com que frequência?

## 1. Quando um painel é a forma certa

- Monitoramento recorrente de indicadores com decisões previsíveis (ritmo semanal ou mensal).
- Controles diretos (período, filtro, segmento) são mais rápidos e previsíveis do que repetir a mesma pergunta em linguagem natural a cada vez.
- Exploração pontual ou resposta única pedem relatório, frase ou tabela, não painel.

Painéis estáveis continuam úteis para monitoramento recorrente. Ferramentas de consulta conversacional complementam, mas não substituem, a visão compartilhada. [E4, relatos de 2026 a conferir em `10-estado-2026-e-verificacao.md`]

## 2. Estrutura

- **Um painel por decisão.** O título diz a decisão ("Acompanhar a conversão do funil para decidir investimento em [canal]").
- **Topo:** os indicadores principais, com valor atual, meta, variação e período.
- **Abaixo:** tendência e comparação com linha de base (período anterior, meta, média histórica).
- **Detalhamento sob demanda:** a partir do resumo, não o contrário. O leitor parte do geral e desce ao segmento.
- **Filtros visíveis,** com o recorte aplicado sempre à vista.
- **Tela única para o essencial,** sem rolagem. Few (2006) trata isso como princípio de painel de informação.
- **Sem megapáginas.** Cada elemento tem dono e propósito. Widget sem dono sai.

## 3. Codificação e decoração

- Mesma escala para comparar elementos do mesmo tipo.
- Cinza para contexto; uma cor para o estado que exige ação.
- Números com unidade e referência (meta, período). Número solto não informa.
- Sem 3D, gradientes decorativos ou ícones sem função.

## 4. Camada semântica governada

Um painel e um agente de IA que consultam a mesma base precisam mostrar o mesmo número para a mesma métrica. Isso exige uma camada semântica governada:

- métricas definidas fora da interface e do prompt, em código versionado (por exemplo, YAML ou DDL);
- painéis e agentes escolhem objetos certificados pelo nome; SQL livre fica restrito ou auditado;
- permissões por linha, coluna e papel aplicadas em cada consulta;
- evidência rastreável: definição da métrica, filtros, versão do modelo e identificador da consulta;
- avaliações de resposta conhecida (*known-answer evals*) com perguntas ambíguas, resultados vazios e acessos negados.

Há diversas ferramentas com essa função (camadas semânticas de plataformas de dados e de BI). Escolha pela sua pilha; esta skill não ranqueia fornecedores.

Sem camada semântica, a mesma pergunta pode ser reinterpretada a cada consulta (junções, filtros, granularidade e definição de receita podem mudar). O resultado são gráficos contraditórios para o mesmo indicador.

## 5. Monitoramento de sistemas de IA

Para sistemas generativos e agentes em operação, o painel útil tem quatro blocos, cada um com dono e *runbook*. O detalhamento está em `09-visualizacao-de-sistemas-de-ia.md`:

1. qualidade por critério, com tendência e linha de base móvel;
2. variação por segmento (rota, versão, cliente), para que média global não esconda queda localizada;
3. agrupamento de erros e disparos de guardrails, ordenados por severidade;
4. custo unitário e latência em p50, p95 e p99.

Revise os alertas a cada trimestre. Alerta que ninguém age deve ser aposentado.

## 6. Testes antes de liberar um painel

1. Cada filtro, seleção e tooltip atualiza os gráficos vinculados, sem erro de estado.
2. Uma amostra de valores (pelo menos três, de segmentos diferentes) bate com a fonte certificada ou com a tabela de origem.
3. O painel renderiza bem em desktop e em tela estreita, sem corte de rótulos.
4. Contraste e navegação por teclado conferidos (`05-cor-e-acessibilidade.md`).
5. Proveniência visível: fonte, data de atualização, versão da definição.
6. Dono, decisão e frequência de revisão registrados.

Falhas silenciosas de cálculo, em que o painel renderiza sem erro mas com número errado, são mais perigosas que erros de execução. O teste de cálculo precisa ser separado do teste de renderização.

## 7. Erros frequentes

- Média global escondendo queda em um segmento.
- Nomes iguais para métricas com contas diferentes em áreas diferentes.
- Alertas sem dono e sem ação definida.
- Filtro que altera um gráfico e não os vinculados.
- Painel sem data de atualização: o leitor não sabe se está vendo o dia de ontem ou de meses atrás.

## 8. Checklist

- [ ] A decisão apoiada pelo painel está no título.
- [ ] Indicadores principais com meta e tendência.
- [ ] Métricas com definição versionada.
- [ ] Testes de renderização, de cálculo e de interação executados.
- [ ] Proveniência e data de atualização visíveis.
- [ ] Dono e frequência de revisão registrados.
