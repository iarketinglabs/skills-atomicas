# Conteúdo, valor e didática

Um GIF que parece bom e não ensina nada gera curiosidade e pouca utilidade. Esta referência trata do que a peça entrega: valor, progressão, prova e fidelidade.

## 1. Tipo de valor: referência ou leitura rápida

Declare, no briefing, qual dos dois a peça é:

- **Leitura rápida**: a pessoa entende a ideia em 5 a 10 s. Ex.: uma frase de efeito, um número, um processo de 3 a 5 etapas.
- **Referência**: a pessoa salva e consulta depois. Ex.: lista de recursos, checklist, tabela de critérios. Declare `meta.reference: true` e diga na legenda que é para salvar.

Não misture: uma peça de referência com 12 itens não vira leitura rápida só porque tem título bonito.

## 2. Uma ideia por GIF

- Cada peça ensina **uma** coisa: um processo, um critério, um erro, um número.
- Se o conteúdo tem duas ideias, são duas peças. Uma série de 3 GIFs funciona melhor do que um GIF com 3 ideias.
- O título diz qual é a ideia. Se não dá para escrever o título sem "e", provavelmente são duas ideias.

## 3. Progressão

- Ordene do que o leitor já sabe para o que ele precisa aprender. Uma etapa não pode depender de uma que ainda não apareceu.
- Em processos, cada etapa tem um verbo de ação no rótulo ("Defina", "Confira", "Teste").
- Em listas, ordene por importância ou por ordem de uso, e diga o critério no título se necessário ("por ordem de impacto").

## 4. Prova e exemplo concreto

Um exemplo concreto pode tornar uma explicação mais verificável; não há medida pública que mostre se isso aumenta atenção ou engajamento. Formas de dar prova sem inventar dados:

- um exemplo real e identificado (um caso de uso, um texto que foi reescrito);
- um antes e depois (`compare`);
- um cálculo simples com números que o usuário forneceu.

Se não há dado real, use o exemplo como ilustração e marque na nota: "Exemplo ilustrativo". **Nunca invente número, resultado ou depoimento.**

## 5. Fidelidade entre GIF e legenda

Divergências factuais entre legenda e arte são um dos erros mais frequentes. Faça esta reconciliação antes do render:

- contagem e escopo: se a legenda diz 7 itens, o GIF e a fonte confirmam os mesmos 7 e o mesmo universo de itens;
- números e atualidade: percentuais, períodos e totais coincidem em todas as telas e estão sustentados pela fonte;
- nomes e ordem: ferramentas, autores e marcas aparecem com grafia e sequência coerentes;
- logos: cada logo corresponde ao item representado e há direito de uso;
- promessa e prova: se a legenda promete "um modelo pronto", o GIF mostra esse modelo ou demonstra claramente o que será entregue;
- CTA: ação, destino e recompensa não se contradizem entre legenda e arte.

Se uma diferença tiver duas explicações plausíveis (por exemplo, universos ou datas distintos), esclareça o escopo em ambas as superfícies. Se não houver fonte que resolva a diferença, peça confirmação; não escolha um valor por inferência.

## 6. Integridade e direitos

- **Números**: só os que o usuário pode sustentar. Fonte curta na nota ou na legenda.
- **Dados fictícios**: se a peça usa um número de exemplo, a nota diz que é fictício. Os exemplos da skill seguem essa regra.
- **Logos e marcas de terceiros**: use apenas se o usuário tem permissão. Sem permissão, use o nome em texto simples ou não mencione.
- **Pessoas**: foto só com autorização de quem aparece.
- **Citações**: se o texto é de outra pessoa, cite a fonte na legenda.

## 7. Didática: o que ajuda a entender

- Exemplo antes da definição, quando o termo é novo.
- Rótulos de uma a três palavras, com verbo ou substantivo claro.
- Setas ou numeração para indicar ordem. Em fluxos, a seta vai do que vem antes para o que vem depois.
- Um glossário mínimo: se usa uma sigla, escreva por extenso na primeira vez (no título, no subtítulo ou no rótulo).
- Não use jargão que o público não tem. A skill não define o público: pergunte no briefing.

## 8. Humor e opinião

- Humor precisa ser sobre o tema da peça, não piada genérica. A frase tem que caber em 30 palavras (orçamento do papel `declaracao`).
- Opinião precisa de posição clara e, na legenda, de um porquê. Uma frase de efeito sem razão vira ruído.
- Não use humor sobre grupos, pessoas identificáveis ou temas sensíveis sem contexto.

## 9. Checklist de conteúdo antes do render

1. Qual é a ideia? Cabe em uma frase?
2. Tipo de valor declarado (leitura rápida ou referência)?
3. Há um exemplo ou prova que não é inventado?
4. Contagens, números, nomes, ordem e escopo batem entre fonte, legenda e quadros?
5. CTA, destino e recompensa são coerentes? Cada número, logo e citação tem fonte ou permissão?
6. A peça ensina algo que o leitor não sabia em 10 segundos?

## Texto que serve a qualquer leitor (v1.2.0)

- **Agnóstico**: o conteúdo dos blocos precisa funcionar para qualquer pessoa que monte um GIF. A marca de quem publica fica no título, no rodapé e no CTA, não nas regras. Evite citar a identidade visual de uma marca como exemplo de regra.
- **Uma ação por linha, com um critério**: "escreva em até 10 palavras" é acionável; "pense na promessa" não é. Cada linha diz o que fazer e como saber se fez bem.
- **Linguagem simples**: frases curtas, sem sigla sem explicação, sem jargão quando há palavra comum. "Campos fixos" em vez de "schema"; "formato" em vez de "papel", que é abstrato.
- **Tamanho**: na peça de referência, linhas de até cerca de 60 caracteres, com rótulo, ocupam duas linhas em um card de duas colunas. Acima disso, o bloco costuma passar do espaço.
- **Teste de compreensão**: leia cada bloco sem a legenda. Se a pessoa não sabe o que fazer ao chegar ao fim da linha, reescreva.


## Relação entre texto editorial e texto da interface

Em demonstrações de produto, separe a mensagem criada para o post do texto que pertence à interface: nomes de campos, menus, notificações, controles e botões. Um botão da interface não é automaticamente uma CTA do post. Identifique o valor para o público pela informação ou ação que a peça realmente demonstra; não use rótulos visuais como substituto de uma relação que está ausente.
