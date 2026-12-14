# Storytelling e anotação

**Pergunta que esta referência responde:** o leitor entende a conclusão sem ler o corpo do texto?

**Nota sobre a origem do conteúdo.** Esta referência reúne práticas consolidadas de comunicação com dados (Few, 2009; Knaflic, 2015; Franconeri et al., 2021; Stokes et al., 2023). Ela tem nível E4/E5 até revisão por especialista em comunicação de dados.

## 1. Uma mensagem por gráfico

Escreva a frase de conclusão antes de escolher cores e marcas. Ela tem sujeito, mudança, magnitude e período:

> O canal [A] passou de [valor inicial] para [valor final] entre [período inicial] e [período final].

Se a frase não pode ser escrita com os dados disponíveis, o gráfico ainda é exploração. Diga isso ao usuário e não publique como conclusão.

## 2. Estrutura de uma sequência

Uma sequência de slides ou seções segue esta lógica:

1. **Contexto.** O que o público já sabe, em uma ou duas frases.
2. **Pergunta ou tensão.** O que mudou, o que preocupa ou o que precisa ser decidido.
3. **Evidência.** O gráfico ou a tabela que responde à pergunta.
4. **Implicação.** O que a evidência significa para a decisão, com o limite declarado.
5. **Ação.** O que se propõe, quem decide e até quando.

Um gráfico por passo. A conclusão do gráfico vai no título.

## 3. Título, subtítulo e anotação

- **Título de conclusão** (*takeaway title*). Enuncia a conclusão verificável. Não é apenas o nome da variável. Em vez de "Receita por mês", escreva "A receita caiu no segundo trimestre e voltou ao patamar anterior em [mês]", desde que os dados sustentem a frase.
- **Subtítulo.** Métrica, unidade, período e recorte. Exemplo: "Receita líquida, em moeda corrente, por mês, de [mês] a [mês], clientes ativos".
- **Rodapé.** Fonte, data de extração, n e exclusões, ou link para a nota de proveniência.
- **Anotação direta.** Rótulo no ponto, na barra ou no fim da linha, em vez de legenda separada. O leitor não precisa ir e voltar. [E3, Franconeri et al., 2021]

Use legenda só quando rótulos diretos forem impossíveis, por exemplo em muitas séries.

## 4. Ênfase

- Cinza para contexto. Uma cor saturada para o foco.
- Um destaque por gráfico. Dois destaques disputam a atenção.
- Use o mesmo critério de cor em todos os gráficos de uma sequência. Se a categoria "Canal A" é azul num gráfico, é azul nos outros.
- Remova o que não ajuda a decisão: linhas de grade redundantes, sombras, 3D, ícones decorativos, texto repetido. A tinta do gráfico deve representar dados (razão dados-tinta, Tufte, 1983).

## 5. Sequência em slides ou relatório

- Um gráfico por slide, com a conclusão no título.
- Mesma escala e mesmo intervalo em gráficos que se comparam.
- Transição explica o que mudou no dado: "Com o recorte por região, a queda aparece só em [região]".
- Não empilhe três gráficos com conclusões parecidas sem dizer o que os diferencia.

## 6. Erros de narrativa

- **Conclusão que o gráfico não sustenta.** Compare cada frase com a tabela. Se a frase diz "cresceu" e a série cai, corrija.
- **Ordem que sugere ranking inexistente.** Ordenar categorias sem critério cria leitura de ordem.
- **Adjetivo sem medida.** "Crescimento expressivo" não diz quanto. Use o valor e a referência.
- **Narrativa escrita antes dos dados.** O gráfico passa a confirmar a tese, não a testá-la. Escreva a hipótese, depois procure o que a contradiz.
- **Causa sugerida pelo layout.** Gráfico com duas séries lado a lado não prova que uma causa a outra. Rotule como hipótese.

## 7. Texto gerado por IA

Narrativas geradas por IA tendem a afirmar mais do que o gráfico mostra, e a usar causas plausíveis que não estão nos dados. Antes de publicar:

1. Separe, frase por frase, o que é observação dos dados e o que é interpretação.
2. Confira cada número contra a tabela (`scripts/check_numeric_claims.py`).
3. Marque as interpretações como hipóteses ou remova-as.

Ver `08-ia-na-producao-visual.md`.

## 8. Checklist de narrativa

- [ ] O título enuncia uma conclusão verificável nos dados.
- [ ] O subtítulo traz métrica, unidade, período e recorte.
- [ ] Os rótulos são diretos; a legenda só aparece quando inevitável.
- [ ] Há um destaque; o contexto está em cinza.
- [ ] A fonte e o n aparecem no rodapé ou em nota vinculada.
- [ ] Cada afirmação do texto está nos dados ou marcada como hipótese.
