# Diagnóstico e comparação de rascunhos

Use esta referência quando o pedido é revisar, diagnosticar ou comparar textos já escritos.

## Protocolo em cinco passos

1. **Função.** O que o post deve fazer? Informar, ensinar, convidar a responder, apresentar um recurso ou vender com transparência?
2. **Promessa.** O que a primeira linha e a primeira dobra prometem?
3. **Cumprimento.** Onde o corpo cumpre a promessa? Quantos blocos o leitor precisa atravessar até lá?
4. **Ação.** A CTA é uma só, ligada à recompensa e proporcional ao conteúdo?
5. **Integridade.** Há fatos sem fonte, promessa de alcance, número sem unidade, história não autorizada ou relação comercial não declarada?

## Catálogo de problemas

| Problema | Sinal | Correção |
|---|---|---|
| Hook genérico | Primeira linha sem ator, objeto ou número | Reescreva com um dos nove mecanismos |
| Promessa não cumprida | O hook fala de X; o corpo fala de Y | Ajuste o hook ou o corpo |
| Prosa densa | Bloco acima de 350 caracteres sem marcador | Separe por função |
| Lista sem diferença | Itens são sinônimos | Funda os itens ou transforme em argumento |
| CTA empilhada | Três ou mais pedidos | Mantenha um, ligado à recompensa |
| CTA sem recompensa | "Comente X" sem entrega | Entregue o recurso ou troque a CTA |
| Número sem contexto | Falta unidade, período ou fonte | Complete, ou marque como hipótese |
| Promessa de alcance | "Vai viralizar", "algoritmo favorece" | Remova; troque por critério de utilidade |
| Isca ou escassez | "Comente SIM", "últimas vagas" | Remova |
| Texto repete o visual | Legenda descreve os slides ou a imagem | Corte a repetição e complemente |
| Oferta sem utilidade prévia | Venda logo no início | Insira uma parte útil antes |
| Jargão sem definição | Sigla ou termo técnico na primeira menção | Defina na primeira vez |
| Clichê de abertura | "No mundo de hoje…" | Comece pela situação concreta |

## Usando o script de lint

Quando houver execução de Python 3, rode `scripts/lint_post.py` sobre o rascunho. O script devolve métricas (caracteres, parágrafos, listas, CTAs, perguntas, dobra estimada) e alertas. Ele é consultivo: os alertas orientam a revisão, não a substituem.

- Leia os alertas como perguntas. "Primeira frase acima de 140 caracteres" pede que você confira se a promessa aparece antes da dobra.
- Não otimize o texto para zerar alertas. Um texto pode ter uma lista longa e ser o formato certo.
- O script não lê intenção, verdade ou tom. Esses critérios continuam sendo sua leitura.

Sem execução de código, use [assets/review-scorecard.md](../assets/review-scorecard.md) como checklist manual.

## Comparar rascunhos

1. Use o mesmo brief para todos os rascunhos.
2. Pontue cada um com o scorecard (0 a 2 em dez critérios).
3. Escolha a base pelo critério de maior peso: promessa cumprida, depois especificidade, depois ação, depois formato.
4. Não escolha pelo tamanho, nem por "o que costuma funcionar" sem fonte.
5. Explique a escolha em duas ou três frases e diga o que precisa ser reescrito na base escolhida.

## Formato da devolutiva

1. **Diagnóstico** em três a cinco pontos, com o problema principal primeiro.
2. **Reescrita completa**, não apenas sugestões soltas.
3. **Mudanças e motivos**, em três a cinco itens.
4. **Notas de integridade** se houver fatos a confirmar ou placeholders.

Se o rascunho já está bom, diga isso e aponte um ou dois ajustes finos. Não reescreva por reflexo.
