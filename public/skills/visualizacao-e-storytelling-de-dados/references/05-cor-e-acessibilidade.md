# Cor e acessibilidade

**Pergunta que esta referência responde:** todo leitor, incluindo quem tem daltonismo, baixa visão ou usa leitor de tela, consegue ler o gráfico?

**Nota sobre a origem do conteúdo.** As práticas de cor são consolidadas (Harrower e Brewer, 2003; Okabe e Ito, 2008; Crameri, Shephard e Heron, 2020). A parte de acessibilidade segue WCAG 2.2, o modelo de quatro níveis semânticos (Lundgard e Satyanarayan, 2022) e o arcabouço Chartability (Elavsky et al., 2022).

## 1. Contraste (WCAG 2.2)

| Elemento | Mínimo | Critério |
|---|---|---|
| Texto normal | 4,5:1 | 1.4.3 |
| Texto grande (18 pt, ou 14 pt em negrito) | 3:1 | 1.4.3 |
| Elementos gráficos necessários para entender o conteúdo (barras, linhas, fatias, marcadores de estado) | 3:1 | 1.4.11 |
| Indicador de foco em controles de painel | 3:1 em relação ao fundo adjacente | 2.4.7 e 1.4.11 |

Além do contraste, a cor não pode ser o único meio de transmitir informação (1.4.1). Confira os pares de cor com `scripts/contrast_check.py`.

## 2. Tipos de paleta

- **Categórica.** Para categorias sem ordem. Use poucas cores (regra prática: até cinco a sete), distinguíveis em luminância e matiz. Reserve cor para as categorias que o leitor precisa comparar; o resto fica em cinza.
- **Sequencial.** Para magnitude ordenada. Use escalas de luminância monotônica e perceptualmente uniforme, como Viridis, Cividis ou Batlow (Crameri et al., 2020).
- **Divergente.** Para valores em torno de um ponto médio com significado (acima ou abaixo da meta, positivo ou negativo). O ponto médio deve ser neutro e claro.
- **Arco-íris (*rainbow*).** Evite. A ordem percebida é irregular e cria falsos contornos (Borland e Taylor, 2007; Crameri et al., 2020).

## 3. Daltonismo e redundância

- Teste a paleta com uma paleta segura para daltonismo (Okabe e Ito, 2008) e simule as deficiências na revisão.
- Use redundância: rótulo direto, forma do marcador, padrão de preenchimento ou posição.
- Vermelho e verde para "bom" e "ruim" só funcionam com redundância textual ou ícone. Escreva "abaixo da meta" além da cor.
- Não use cor como única indicação de alerta.

## 4. Destaque e cores de marca

- Cinza para contexto; uma cor saturada para o foco.
- Cores de marca são aceitas quando passam no contraste de uso (texto e elementos gráficos). Se a cor da marca falha no contraste, use a versão escura ou clara aprovada, ou um neutro com contorno.
- Não empregue cor de destaque em mais de um elemento sem necessidade.

## 5. Texto alternativo e tabela

Lundgard e Satyanarayan (2022) propõem quatro níveis de conteúdo semântico:

- **L1, codificação e estrutura:** tipo de gráfico, eixos, unidades, escalas, categorias.
- **L2, estatísticas:** extremos, valores de referência, médias e intervalos quando existirem.
- **L3, padrões:** tendências, agrupamentos, exceções.
- **L4, contexto externo:** causas e informações que não estão nos dados. Deve ser separado e marcado como interpretação.

Pesquisas com leitores de tela indicam preferência por descrições completas em L1 a L3, com L4 claramente separado dos dados (Lundgard e Satyanarayan, 2022).

**Entrega mínima:**

1. Alt curto, em uma frase: o que é e a conclusão.
2. Descrição estruturada em L1 a L3.
3. L4, se houver, marcado como interpretação.
4. Tabela acessível com os dados agregados, ou link para eles.

Modelo em `assets/alt-text-e-tabela.template.md`.

## 6. Interatividade

- Tudo que o mouse faz (passar o cursor, tooltip, filtro, seleção) precisa de equivalente por teclado.
- Não dependa só de hover para revelar informação.
- Respeite preferências do sistema: alto contraste, zoom, redução de movimento.
- Animação não pode ser o único sinal de mudança. Ofereça controle de pausa.
- Sonificação e árvores de navegação são complementos úteis em alguns casos. Avalie caso a caso; não as trate como substitutos de tabela e texto.

## 7. Auditoria

O Chartability (Elavsky et al., 2022) organiza heurísticas de acessibilidade para visualizações sobre os princípios WCAG (perceptível, operável, compreensível, robusto) e três princípios próprios para dados: *compromising* (alternativas redundantes), *assistive* (reduzir o esforço cognitivo e funcional) e *flexible* (respeitar preferências do usuário). Há uma lista rápida de testes críticos, indicada para revisão de cerca de 20 a 40 minutos. Confira a versão atual do material antes de citar números.

## 8. Limites

- Validadores automáticos detectam contraste e atributos ausentes. Não julgam se o texto alternativo omite a conclusão ou se a ordem de leitura faz sentido.
- A acessibilidade cognitiva tem menos diretrizes testadas que a acessibilidade visual. Quando o público for amplo, teste com pessoas.
- Testes automáticos não substituem leitura com um leitor de tela.

## 9. Checklist

- [ ] Texto tem contraste de 4,5:1; elementos gráficos, 3:1.
- [ ] A paleta funciona para deficiências de visão de cores, e a cor tem redundância.
- [ ] Não há escala arco-íris.
- [ ] Destaque único, contexto em cinza.
- [ ] Texto alternativo em L1 a L3, com L4 separado.
- [ ] Tabela acessível disponível.
- [ ] Toda informação do hover também está acessível por teclado.
