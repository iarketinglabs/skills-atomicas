# Ética e quando não visualizar

**Pergunta que esta referência responde:** visualizar aqui melhora a decisão, ou dá aparência de autoridade a dados frágeis?

## 1. Princípio

Toda visualização decide o que aparece, o que some e quanta autoridade o dado aparenta ter. Clareza não é neutra: ela pode comprimir incerteza, apagar contexto e criar estabilidade que os dados não têm (Correll, 2019). O profissional que visualiza tem responsabilidade pelo efeito do desenho, não só pela exatidão dos números.

## 2. Práticas enganosas

Duas camadas, com exemplos:

**Geométricas (a forma distorce):**
- área ou volume que crescem mais rápido que o dado;
- escala invertida ou eixo truncado sem aviso;
- seleção oportunista de período.

**Epistemológicas (o conteúdo engana):**
- esconder a dispersão atrás de uma média, o que pode reforçar estereótipos ao comparar grupos;
- omitir dados ausentes ou exclusões;
- usar acabamento estético para proteger dados frágeis contra questionamento.

A aparência polida de um gráfico pode aumentar a confiança sem aumentar a exatidão. Isso aumenta o risco quando a base é duvidosa.

## 3. Quando não visualizar

- **Dados coletados sem base legal ou consentimento adequado.** Não os transforme em gráfico publicável.
- **Subgrupos pequenos que permitem reidentificar pessoas.** Agregue ou suprima células abaixo de um limite definido pela política de privacidade da sua organização.
- **Viés de coleta que um gráfico legitimaria como fato.** O gráfico transforma uma amostra enviesada em "a realidade".
- **Qualidade insuficiente:** cobertura muito enviesada, dados corrompidos, definição de métrica inconsistente.

**Limite importante.** "Não visualizar" não pode virar desculpa para esconder resultados desfavoráveis nem para atrasar transparência legítima. A decisão de não publicar um gráfico precisa de justificativa escrita e de um responsável.

## 4. Incerteza comunicável e dado inválido

- **Incerteza comunicável** (amostra pequena, variação natural, previsão) deve ser visualizada com honestidade. Ver `04-integridade-e-incerteza.md`.
- **Dado inválido, invasivo ou danoso** não deve ser visualizado como fato. O gráfico cria legitimidade que o dado não tem.

Separe as duas coisas antes de decidir.

## 5. Julgamento situado

Checklists binários pegam a fraude intencional. Não pegam as tensões reais de um projeto: persuasão versus imparcialidade, pedido do cliente versus o que os dados sustentam, interesse da organização versus interesse do grupo afetado. Em projetos de alto impacto (saúde, justiça, crédito, emprego, políticas públicas, decisões sobre pessoas), discuta explicitamente:

- quem pode ser prejudicado pela agregação escolhida;
- quais grupos estão sub-representados na amostra;
- se a estética amplia artificialmente a confiança no resultado;
- qual é a diferença entre o que o cliente pede e o que os dados sustentam.

Registre a decisão e quem a tomou.

## 6. Proveniência e transparência

Todo gráfico publicado tem, no rodapé ou em nota vinculada: origem dos dados, data de extração, critérios de filtro, exclusões, n, definições de métricas e versão. Use `assets/nota-de-proveniencia.template.md`.

Quando a IA participou da produção, a nota também registra quais etapas foram automatizadas e quem revisou o resultado. Ver `08-ia-na-producao-visual.md`.

## 7. Pesquisa com pessoas

Quando a visualização reporta um estudo com participantes, relate a aprovação ética, o consentimento e a forma de anonimização. Auditorias recentes de publicações na área encontraram relato ético incompleto em parte dos estudos. Esses números ainda não estão verificados (ver `10-estado-2026-e-verificacao.md`). Não os cite.

## 8. Checklist

- [ ] Visualizar melhora a decisão, ou escolhi frase, tabela ou nenhuma visualização.
- [ ] Os grupos que podem ser prejudicados foram identificados.
- [ ] Subgrupos pequenos estão agregados ou suprimidos.
- [ ] Incerteza e exclusões aparecem no gráfico ou na nota.
- [ ] A nota de proveniência está entregue junto.
- [ ] Há um responsável humano nomeado para a publicação.
