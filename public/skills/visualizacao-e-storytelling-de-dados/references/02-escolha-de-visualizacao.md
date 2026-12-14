# Escolha da visualização

**Pergunta que esta referência responde:** esta informação deve ser frase, número, tabela, gráfico ou nenhuma visualização? E, se for gráfico, qual forma serve a tarefa do leitor?

## 1. Quatro formas e quando cada uma vence

| Forma | Vence quando | Perde quando | Evidência |
|---|---|---|---|
| Frase ou número isolado | O público precisa de um ou dois valores, um marco ou uma meta, sem tendência nem relação entre variáveis | Há séries, comparações entre muitos itens ou distribuições | E3/E4 (Few, 2004) |
| Tabela | O leitor precisa consultar valores exatos, comparar unidades diferentes ou raciocinar sobre razões com calma | O padrão global, a tendência ou a exceção são a mensagem | E3 (Xiong et al., 2022, a conferir) |
| Gráfico | Há padrões, tendências, distribuições, correlações, exceções ou muitos pontos | Os dados são poucos e exatos, ou a base não sustenta a representação | E1/E3 |
| Nenhuma visualização | Os dados têm problema de qualidade, cobertura muito enviesada, risco de reidentificação ou falta de consentimento | Sempre que houver alternativa sem esses problemas | E4/E5 (ver `07-etica-e-quando-nao-visualizar.md`) |

**Regra de decisão.** Se um número basta para a decisão, escreva o número com a referência (meta, período, comparação). Se a decisão depende de um padrão, use gráfico. Se o leitor vai consultar valores exatos, use tabela, e talvez um gráfico-resumo.

## 2. Da tarefa do leitor à forma

| Tarefa do leitor | Forma recomendada | Evite |
|---|---|---|
| Comparar valores entre categorias | Barras horizontais ordenadas, base zero | Pizza com muitas fatias; barras 3D |
| Acompanhar evolução no tempo | Linha com eixo temporal contínuo e intervalos regulares | Linhas conectando categorias sem ordem natural |
| Mostrar parte do todo | Barras ordenadas ou barras empilhadas; pizza só com poucas fatias muito diferentes | Donut com muitas fatias pequenas |
| Ver distribuição | Histograma, gráfico de pontos (dot plot), boxplot, quantile dotplot | Barra cheia com "±" para representar a distribuição |
| Ver relação entre duas variáveis | Dispersão, com n visível | Linha ligando pontos que não têm ordem |
| Comparar muitos grupos ao longo do tempo | Pequenos múltiplos com a mesma escala | Linhas coloridas em número alto (mais de cinco ou sete) |
| Localizar no território | Mapa coroplético com taxa (por mil, per capita); mapa de símbolos proporcionais se a área distorce | Mapa coroplético com contagem absoluta |
| Ver progresso até uma meta | Indicador com meta e faixas de referência (gráfico de bala) | Velocímetro (gauge) |

## 3. Gramática de especificação

Gramáticas de gráficos separam o que os dados são do que o gráfico mostra. Wilkinson (2005) definiu os componentes (dados, transformações, escalas, geometrias, coordenadas, estéticas e guias). Wickham (2010) os organizou em camadas, no ggplot2. Satyanarayan et al. (2017) fizeram a versão declarativa para a web, o Vega-Lite. [E3]

Na prática, uma especificação declara:

1. os dados;
2. a marca (barra, linha, ponto, área);
3. o mapeamento de campos para canais (`encoding`);
4. as escalas (com base zero para barras).

Escalas, eixos e legendas são geradas a partir dessas declarações. Uma especificação versionada é reproduzível e auditável. Um exemplo sintético está em `assets/exemplo-barras-ordenadas.vl.json`.

**Escolha da ferramenta.**

- Gramática declarativa (Vega-Lite, Altair, ggplot2): preferível quando o gráfico será reproduzido, auditado ou gerado por agente.
- Biblioteca imperativa (Matplotlib, Plotly, D3): quando o layout exige controle fino. Guarde o código junto com os dados.
- Em ambos os casos, mantenha a versão dos dados e o código de renderização junto à entrega.

## 4. Anti-padrões

- Gráficos 3D, que distorcem a comparação.
- Pizza ou donut com mais de cinco fatias. Acima disso, use barras.
- Eixo y duplo (ver `04-integridade-e-incerteza.md`).
- Área ou volume para comparar valores precisos (ver `01-fundamentos-perceptuais.md`).
- Cor sem significado, ou escala arco-íris (ver `05-cor-e-acessibilidade.md`).
- Barra cheia para representar média.
- Muitas séries com cores categóricas. Acima de cinco a sete, agrupe, destaque uma série ou use pequenos múltiplos.

## 5. Tabela ou gráfico

Uma tabela bem estruturada costuma ser mais útil que um gráfico quando:

- o leitor precisa de valores individuais exatos;
- as unidades são diferentes entre as linhas;
- o público tem fortes crenças prévias e precisa raciocinar de forma deliberada. Xiong et al. (2022) relatam que tabelas reduziram o viés de confirmação em tarefas de razão, em comparação com barras (a conferir antes de citar).

Um gráfico vence quando o padrão global, a tendência ou a exceção são o que importa.

Quando possível, entregue as duas coisas: um gráfico para a mensagem e uma tabela para a consulta.

## 6. Checklist de decisão

1. Qual decisão esta informação sustenta?
2. A tarefa do leitor é consultar, comparar, ver tendência, ver distribuição ou ver relação?
3. Quantos valores e quantas dimensões existem?
4. A base tem cobertura, qualidade e n suficientes para esta forma?
5. O leitor entende a conclusão em poucos segundos? Se não, simplifique ou escreva a frase de conclusão antes do gráfico.

## 7. Frase em vez de gráfico

Quando a informação é um marco único, uma frase com número e referência costuma bastar:

> Atingimos [valor] de [meta] em [período], [comparação com o período anterior].

Use esse formato com placeholders até ter os dados verificados. Não preencha os colchetes com valores que não estejam na fonte.
